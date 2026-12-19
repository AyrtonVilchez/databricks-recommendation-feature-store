
# ShopSmart — Entity Relationship Model

## 1. Purpose

This document describes the logical entity relationship model for the ShopSmart Recommendation Feature Store Platform.

It defines entity relationships, cardinalities, primary keys, logical foreign keys, and data granularity.

The model supports customer behavior analytics, recommendation feature engineering, historical purchase analysis, and online recommendation use cases.

## 2. Model Overview

The logical data model consists of ten entities organized into five business domains.

| Domain | Entities |
|---|---|
| Customer Identity | users, identity_links |
| Product Catalog | categories, products |
| Customer Navigation | sessions, events |
| Shopping Cart | carts, cart_items |
| Transactions | orders, order_items |

## 3. Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ SESSIONS : participates
    USERS ||--o{ IDENTITY_LINKS : associated_with
    USERS ||--o{ ORDERS : places
    USERS ||--o{ CARTS : owns

    CATEGORIES ||--o{ PRODUCTS : classifies
    PRODUCTS ||--o{ EVENTS : referenced_by
    PRODUCTS ||--o{ ORDER_ITEMS : purchased_as
    PRODUCTS ||--o{ CART_ITEMS : added_to

    SESSIONS ||--o{ EVENTS : contains
    ORDERS ||--|{ ORDER_ITEMS : contains
    CARTS ||--o{ CART_ITEMS : contains

    CARTS o|--o{ CARTS : consolidated_into
    ORDERS o|--o| CARTS : originates_from
```

Note: Anonymous identities are represented through the anonymous_id attribute in sessions, events, carts, and identity_links. They are not modeled as registered users.

## 4. Entity Definitions and Granularity

### 4.1 users

**Granularity:** One record per registered customer.

**Primary Key:** user_id

Represents customers who have registered with ShopSmart.

Anonymous visitors do not generate records in this entity.

### 4.2 categories

**Granularity:** One record per product category.

**Primary Key:** category_id

**Self-referencing logical foreign key:** parent_category_id.

Supports hierarchical product categorization.

### 4.3 products

**Granularity:** One record per product.

**Primary Key:** product_id

**Logical Foreign Key:** category_id.

Each product belongs to one category in the initial model.

### 4.4 sessions

**Granularity:** One record per browsing session.

**Primary Key:** session_id

**Logical Foreign Key:** user_id, when the session is associated with a registered user.

Each session is associated with one anonymous_id and may become associated with a registered user after authentication.

A session can contain multiple behavioral events.

### 4.5 events

**Granularity:** One record per individual behavioral event.

**Primary Key:** event_id

**Logical Foreign Keys:**
- session_id
- user_id
- product_id
- order_id

An event can represent:
- Product view.
- Product click.
- Product added to cart.
- Confirmed purchase.

The event record preserves the identity and context available at the time of occurrence.

### 4.6 identity_links

**Granularity:** One record per anonymous-to-registered identity association period.

**Primary Key:** identity_link_id

**Logical Foreign Key:** user_id.

An anonymous identity may be associated with different registered users over time, provided the effective association intervals do not overlap.

One registered user may have multiple anonymous identities.

### 4.7 orders

**Granularity:** One record per customer order.

**Primary Key:** order_id

**Logical Foreign Key:** user_id.

Every order must belong to a registered customer.

### 4.8 order_items

**Granularity:** One record per product line within an order.

**Primary Key:** order_item_id

**Logical Foreign Keys:**
- order_id
- product_id

An order must contain one or more order items.

A product may appear in multiple orders.

### 4.9 carts

**Granularity:** One record per shopping cart.

**Primary Key:** cart_id

**Logical Foreign Keys:**
- user_id, when registered.
- merged_into_cart_id, when consolidated.
- converted_order_id, when purchased.

A cart belongs to either an anonymous identity or a registered user.

### 4.10 cart_items

**Granularity:** One record per product within a cart.

**Primary Key:** cart_item_id

**Logical Foreign Keys:**
- cart_id
- product_id

The combination cart_id + product_id must be unique in the current cart state.

## 5. Relationship Cardinalities

| Parent Entity | Child Entity | Cardinality | Description |
|---|---|---|---|
| users | sessions | 1:N | A registered user may participate in multiple sessions |
| users | identity_links | 1:N | A user may have multiple anonymous identities |
| users | orders | 1:N | A user may place multiple orders |
| users | carts | 1:N historically | A user may have multiple carts over time |
| categories | products | 1:N | A category may contain multiple products |
| sessions | events | 1:N | A session may contain multiple events |
| products | events | 1:N | A product may appear in multiple events |
| products | order_items | 1:N | A product may appear in multiple orders |
| products | cart_items | 1:N | A product may appear in multiple carts |
| orders | order_items | 1:N | An order contains one or more product lines |
| carts | cart_items | 1:N | A cart may contain multiple products |

## 6. Identity Resolution

### 6.1 Anonymous Identity

An anonymous visitor is identified by anonymous_id.

The identifier is persistent within the same browser or device, subject to application and privacy constraints.

### 6.2 Registered Identity

A registered customer is identified by user_id.

### 6.3 Identity Association

The identity_links entity records the historical association between anonymous_id and user_id.

An association has:
- Effective start timestamp: linked_at.
- Effective end timestamp: unlinked_at.
- Platform availability timestamp: recorded_at.

### 6.4 Temporal Integrity

For a given anonymous_id, effective association intervals must not overlap.

Intervals follow the convention:

[linked_at, unlinked_at)

A null unlinked_at represents an open-ended association.

Identity resolution for historical analytics must respect both effective validity and platform availability.

## 7. Session and Event Relationships

A session represents a continuous browsing period.

A session expires after 30 minutes of inactivity.

Events are associated with sessions whenever session context is available.

A user authentication event does not create a new session by itself.

The session_id remains unchanged during authentication within an active session.

Backend-generated events may not have a session_id.

## 8. Shopping Cart Relationships

A cart belongs to either:
- An anonymous identity.
- A registered user.

A cart may contain multiple cart_items.

Each cart_item references one product.

### 8.1 Cart Consolidation

When an anonymous visitor authenticates:

1. Retrieve the anonymous cart.
2. Retrieve the user's existing active cart, if any.
3. Consolidate products.
4. Sum quantities for matching products.
5. Keep one active cart for the registered user.
6. Mark the original anonymous cart as merged.
7. Preserve the original cart and event history.

### 8.2 Idempotency

Cart consolidation must be idempotent.

Repeated processing of the same consolidation operation must not duplicate products or increase quantities again.

## 9. Transaction Relationships

An order belongs to one registered user.

An order contains one or more order_items.

Each order_item represents one product line with its historical unit price and quantity.

A confirmed order generates exactly one purchase event.

The orders and order_items entities are the authoritative source for purchase transactions.

## 10. Analytical Design Considerations

### 10.1 Recommendation Features

The logical model supports feature computation at different granularities:

| Feature Entity | Source Entities | Example Features |
|---|---|---|
| User | users, events, orders | user_purchases_30d |
| Product | products, events, order_items | product_views_24h |
| User-Product | events, cart_items, order_items | user_product_views_7d |
| Session | sessions, events | session_product_views |

### 10.2 Point-in-Time Correctness

Historical feature computation must respect the prediction cutoff timestamp.

A feature must not use events, purchases, identity associations, or other information that was unavailable at the relevant cutoff.

### 10.3 Historical Versus Current State

The model distinguishes between:

- Historical behavior: events.
- Current browsing context: sessions.
- Current shopping intent: carts and cart_items.
- Completed transactions: orders and order_items.
- Current catalog information: products and categories.

This separation supports reproducible training datasets and reliable inference.

## 11. Implementation Considerations

The model will initially be implemented using Delta Lake tables governed by Unity Catalog.

The physical design will define:
- Table partitioning or liquid clustering where appropriate.
- Incremental processing.
- Schema evolution.
- Deduplication strategies.
- Data quality enforcement.
- Historical retention.
- Point-in-time feature computation.

Logical foreign keys and temporal constraints will be enforced through validation processes and tests.

## 12. Version History

| Version | Description |
|---|---|
| 1.0 | Initial logical model for ShopSmart Recommendation Platform |
