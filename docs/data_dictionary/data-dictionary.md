
# ShopSmart — Data Dictionary

## 1. Purpose

This document defines the logical data dictionary for the ShopSmart Recommendation Feature Store Platform.

It specifies the attributes, data types, nullability, keys, and validation rules for the initial business entities.

## 2. General Conventions

### 2.1 Data Types

The logical model uses the following Databricks-compatible data types:

| Data Type | Usage |
|---|---|
| STRING | Identifiers, descriptions, names and categorical attributes |
| INT | Integer quantities |
| BIGINT | Large integer counters |
| DOUBLE | Continuous numerical metrics |
| DECIMAL(18,2) | Monetary values |
| BOOLEAN | Boolean indicators |
| DATE | Calendar dates |
| TIMESTAMP | Date and time values |

### 2.2 General Rules

- All timestamps are stored and interpreted in UTC.
- Primary keys must be unique and non-null.
- Foreign keys are logical relationships validated through data quality processes.
- Monetary values use DECIMAL(18,2).
- Identifiers use STRING.
- Raw event records must preserve their original information.
- Source timestamps and ingestion timestamps must remain distinguishable.
- Nullable fields are explicitly identified in each table definition.

## 3. Table Definitions

# 3.1 users

**Description:** Registered ShopSmart customers.

**Granularity:** One record per registered user.

**Primary Key:** user_id

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| user_id | STRING | No | Unique registered user identifier |
| registration_date | DATE | No | User registration date |
| country | STRING | No | User country |
| city | STRING | Yes | User city |
| birth_date | DATE | Yes | User birth date |
| gender | STRING | Yes | User gender |
| created_at | TIMESTAMP | No | Record creation timestamp |
| updated_at | TIMESTAMP | No | Last record update timestamp |

**Constraints:**
- user_id must be unique.
- registration_date cannot be null.
- updated_at must be greater than or equal to created_at.

# 3.2 categories

**Description:** Product category catalog.

**Granularity:** One record per category.

**Primary Key:** category_id

**Logical Foreign Key:** parent_category_id references categories.category_id.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| category_id | STRING | No | Unique category identifier |
| category_name | STRING | No | Category name |
| parent_category_id | STRING | Yes | Parent category identifier |
| category_status | STRING | No | Category status |
| created_at | TIMESTAMP | No | Record creation timestamp |
| updated_at | TIMESTAMP | No | Last record update timestamp |

**Constraints:**
- category_id must be unique.
- category_name cannot be empty.
- parent_category_id must reference an existing category when populated.
- A category cannot be its own parent.
- Category hierarchies must not contain cycles.

**Allowed category_status values:**
- active
- inactive

# 3.3 products

**Description:** ShopSmart product catalog.

**Granularity:** One record per product.

**Primary Key:** product_id

**Logical Foreign Key:** category_id references categories.category_id.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| product_id | STRING | No | Unique product identifier |
| product_name | STRING | No | Product name |
| category_id | STRING | No | Product category |
| brand | STRING | Yes | Product brand |
| price | DECIMAL(18,2) | No | Current product price |
| currency | STRING | No | Currency code |
| average_rating | DOUBLE | Yes | Average customer rating |
| product_status | STRING | No | Product availability status |
| created_at | TIMESTAMP | No | Record creation timestamp |
| updated_at | TIMESTAMP | No | Last record update timestamp |

**Constraints:**
- product_id must be unique.
- category_id must reference an existing category.
- price must be greater than or equal to zero.
- average_rating must be between 0 and 5 when populated.
- currency must contain a valid currency code.

**Allowed product_status values:**
- active
- inactive
- discontinued

**Important:**
The price field represents the current catalog price. Historical transaction prices must be obtained from events and order_items.

# 3.4 sessions

**Description:** Browsing sessions initiated by anonymous or registered visitors.

**Granularity:** One record per browsing session.

**Primary Key:** session_id

**Logical Foreign Keys:**
- user_id references users.user_id when populated.
- anonymous_id identifies the originating browser or device.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| session_id | STRING | No | Unique session identifier |
| anonymous_id | STRING | No | Persistent anonymous browser/device identifier |
| user_id | STRING | Yes | Registered user identifier |
| session_start | TIMESTAMP | No | Session start timestamp |
| last_activity_at | TIMESTAMP | No | Last observed activity |
| session_end | TIMESTAMP | Yes | Session end timestamp |
| device_type | STRING | Yes | Device category |
| operating_system | STRING | Yes | Operating system |
| traffic_source | STRING | Yes | Traffic acquisition source |
| session_status | STRING | No | Current session status |

**Constraints:**
- session_id must be unique.
- anonymous_id cannot be null.
- last_activity_at must be greater than or equal to session_start.
- session_end must be greater than or equal to session_start when populated.
- Session inactivity threshold is 30 minutes.

**Allowed session_status values:**
- active
- expired
- closed

**Important:**
Authentication during an active session must not generate a new session_id.

# 3.5 events

**Description:** Behavioral events generated by visitors and registered customers.

**Granularity:** One record per individual event.

**Primary Key:** event_id

**Logical Foreign Keys:**
- user_id references users.user_id when populated.
- session_id references sessions.session_id when populated.
- product_id references products.product_id when populated.
- order_id references orders.order_id when populated.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| event_id | STRING | No | Unique event identifier |
| event_type | STRING | No | Behavioral event type |
| event_timestamp | TIMESTAMP | No | Original event occurrence timestamp |
| ingested_at | TIMESTAMP | No | Event ingestion timestamp |
| anonymous_id | STRING | Yes | Anonymous visitor identifier |
| user_id | STRING | Yes | Registered user identifier |
| session_id | STRING | Yes | Associated browsing session |
| product_id | STRING | Yes | Related product |
| order_id | STRING | Yes | Related confirmed order |
| quantity | INT | Yes | Product quantity when applicable |
| event_price | DECIMAL(18,2) | Yes | Price observed at event time |
| currency | STRING | Yes | Currency code |
| event_date | DATE | No | UTC calendar date derived from event_timestamp |

**Allowed event_type values:**
- view
- click
- add_to_cart
- purchase

**Constraints:**
- event_id must be unique.
- event_timestamp cannot be null.
- ingested_at cannot be null.
- At least one of anonymous_id or user_id must be populated.
- view, click and add_to_cart require product_id.
- purchase requires order_id.
- purchase events must reference confirmed orders.
- quantity must be greater than zero when populated.
- event_price must be non-negative when populated.
- event_date must match the UTC date of event_timestamp.

**Important:**
- purchase represents one confirmed order, not one purchased product.
- A purchase event must be deduplicated using its order_id.
- session_id is nullable to support backend-generated events.
- event_timestamp and ingested_at must remain separate for late-arriving event processing.

# 3.6 identity_links

**Description:** Historical associations between anonymous identities and registered users.

**Granularity:** One record per anonymous-to-registered identity association period.

**Primary Key:** identity_link_id

**Logical Foreign Key:** user_id references users.user_id.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| identity_link_id | STRING | No | Unique identity link identifier |
| anonymous_id | STRING | No | Anonymous visitor identifier |
| user_id | STRING | No | Registered user identifier |
| linked_at | TIMESTAMP | No | Effective start of the association |
| unlinked_at | TIMESTAMP | Yes | Effective end of the association |
| recorded_at | TIMESTAMP | No | Time when the association became available to the platform |
| link_source | STRING | No | Origin of the association |

**Allowed link_source values:**
- registration
- login

**Constraints:**
- identity_link_id must be unique.
- anonymous_id and user_id cannot be null.
- user_id must reference an existing registered user.
- unlinked_at must be greater than linked_at when populated.
- A single anonymous_id cannot have overlapping active association intervals.
- Multiple anonymous identities may be associated with the same user.
- Historical associations must be preserved.

**Temporal convention:**

Identity validity intervals use the half-open interval:

[linked_at, unlinked_at)

When unlinked_at is null, the association remains active.

**Point-in-time requirement:**

Identity resolution must consider both:
- Effective validity: linked_at and unlinked_at.
- Data availability: recorded_at.

# 3.7 orders

**Description:** Customer purchase orders.

**Granularity:** One record per order.

**Primary Key:** order_id

**Logical Foreign Key:** user_id references users.user_id.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| order_id | STRING | No | Unique order identifier |
| user_id | STRING | No | Registered customer identifier |
| order_timestamp | TIMESTAMP | No | Order creation timestamp |
| confirmed_at | TIMESTAMP | Yes | Order confirmation timestamp |
| order_status | STRING | No | Order lifecycle status |
| currency | STRING | No | Transaction currency |
| total_amount | DECIMAL(18,2) | No | Total order amount |
| created_at | TIMESTAMP | No | Record creation timestamp |
| updated_at | TIMESTAMP | No | Last record update timestamp |

**Allowed order_status values:**
- pending
- confirmed
- cancelled
- refunded

**Constraints:**
- order_id must be unique.
- user_id must reference an existing registered user.
- total_amount must be non-negative.
- confirmed_at must be populated when order_status is confirmed.
- confirmed_at cannot precede order_timestamp.
- updated_at must be greater than or equal to created_at.

# 3.8 order_items

**Description:** Product-level details belonging to customer orders.

**Granularity:** One record per product line in an order.

**Primary Key:** order_item_id

**Logical Foreign Keys:**
- order_id references orders.order_id.
- product_id references products.product_id.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| order_item_id | STRING | No | Unique order item identifier |
| order_id | STRING | No | Associated order identifier |
| product_id | STRING | No | Purchased product identifier |
| quantity | INT | No | Purchased quantity |
| unit_price | DECIMAL(18,2) | No | Historical unit price |
| discount_amount | DECIMAL(18,2) | No | Discount applied to the line |
| created_at | TIMESTAMP | No | Record creation timestamp |

**Constraints:**
- order_item_id must be unique.
- order_id must reference an existing order.
- product_id must reference an existing product.
- quantity must be greater than zero.
- unit_price must be non-negative.
- discount_amount must be non-negative.
- discount_amount cannot exceed the line's gross amount.

**Important:**
unit_price represents the historical transaction price, not the current catalog price.

# 3.9 carts

**Description:** Shopping cart state associated with anonymous or registered identities.

**Granularity:** One record per shopping cart.

**Primary Key:** cart_id

**Logical Foreign Keys:**
- user_id references users.user_id when populated.
- merged_into_cart_id references carts.cart_id when populated.
- converted_order_id references orders.order_id when populated.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| cart_id | STRING | No | Unique cart identifier |
| anonymous_id | STRING | Yes | Anonymous cart owner |
| user_id | STRING | Yes | Registered cart owner |
| cart_status | STRING | No | Current cart lifecycle status |
| created_at | TIMESTAMP | No | Cart creation timestamp |
| updated_at | TIMESTAMP | No | Last cart update timestamp |
| merged_into_cart_id | STRING | Yes | Destination cart after consolidation |
| merged_at | TIMESTAMP | Yes | Consolidation timestamp |
| converted_order_id | STRING | Yes | Order created from the cart |

**Allowed cart_status values:**
- active
- merged
- converted
- abandoned

**Constraints:**
- cart_id must be unique.
- Exactly one of anonymous_id or user_id must identify the original cart owner.
- An active cart must have exactly one owner identity.
- merged carts must reference a destination cart.
- converted carts must reference the resulting order.
- merged_at must be populated when cart_status is merged.

**Important:**
Cart consolidation must be idempotent. Historical source carts must remain available for traceability.

# 3.10 cart_items

**Description:** Current product quantities contained in a shopping cart.

**Granularity:** One record per product in a cart.

**Primary Key:** cart_item_id

**Logical Foreign Keys:**
- cart_id references carts.cart_id.
- product_id references products.product_id.

**Composite Business Key:** cart_id + product_id.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| cart_item_id | STRING | No | Unique cart item identifier |
| cart_id | STRING | No | Associated cart identifier |
| product_id | STRING | No | Product identifier |
| quantity | INT | No | Current product quantity |
| added_at | TIMESTAMP | No | Initial addition timestamp |
| updated_at | TIMESTAMP | No | Last modification timestamp |

**Constraints:**
- cart_item_id must be unique.
- cart_id must reference an existing cart.
- product_id must reference an existing product.
- quantity must be greater than zero.
- cart_id + product_id must be unique within the current cart state.
- updated_at must be greater than or equal to added_at.

**Important:**
cart_items represents current cart state. Historical add/remove actions are preserved in events.

## 4. Primary and Logical Foreign Keys Summary

| Table | Primary Key | Logical Foreign Keys |
|---|---|---|
| users | user_id | None |
| categories | category_id | parent_category_id |
| products | product_id | category_id |
| sessions | session_id | user_id |
| events | event_id | user_id, session_id, product_id, order_id |
| identity_links | identity_link_id | user_id |
| orders | order_id | user_id |
| order_items | order_item_id | order_id, product_id |
| carts | cart_id | user_id, merged_into_cart_id, converted_order_id |
| cart_items | cart_item_id | cart_id, product_id |

## 5. Data Quality Implementation Principles

The following validation categories will be implemented during the Medallion transformations.

### 5.1 Uniqueness
- Primary key uniqueness.
- Event deduplication.
- Composite cart item uniqueness.

### 5.2 Completeness
- Required fields cannot be null.
- Identifiers must be populated.
- Mandatory timestamps must exist.

### 5.3 Referential Integrity
- Products must reference valid categories.
- Order items must reference valid orders and products.
- Events must reference valid entities when their identifiers are populated.

### 5.4 Validity
- Event and status values must belong to their approved catalogs.
- Monetary amounts and quantities must follow their business constraints.
- Timestamps must respect temporal rules.

### 5.5 Temporal Consistency
- Identity association periods must not overlap for the same anonymous_id.
- Session timestamps must be chronologically consistent.
- Purchase confirmation must not precede order creation.
- Features must respect event-time and data-availability cutoffs.

## 6. Point-in-Time Correctness

For recommendation model training, historical features must only use information available at the relevant prediction cutoff.

The following timestamps serve different purposes:

| Timestamp | Meaning |
|---|---|
| event_timestamp | When the behavioral event occurred |
| ingested_at | When the event became available |
| linked_at | When an identity association became effective |
| unlinked_at | When an identity association ceased to be effective |
| recorded_at | When the identity association became available to the platform |

This separation is essential to prevent temporal leakage during feature computation and training dataset construction.

## 7. Scope and Evolution

This dictionary defines the initial logical data model for ShopSmart.

Physical implementation details, partitioning, clustering, Delta table properties, and schema evolution strategies will be defined during the ingestion and transformation phases.

Changes to the model must be documented and version-controlled.
