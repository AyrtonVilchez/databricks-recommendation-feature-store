
# ShopSmart — Business Rules

## 1. Purpose

This document defines the business rules governing the ShopSmart recommendation platform.

These rules establish the expected behavior of users, anonymous visitors, browsing sessions, shopping carts, events, and purchases.

## 2. User Identity

### BR-001 — Guest Browsing
ShopSmart allows visitors to browse the product catalog without registering.

### BR-002 — Purchase Authentication
A visitor must have a registered account and be authenticated to complete a purchase.

### BR-003 — Anonymous Identity
Each anonymous visitor receives a persistent `anonymous_id` associated with their browser or device.

### BR-004 — Registered Identity
Each registered customer is identified by a unique `user_id`.

### BR-005 — Identity Linking
An anonymous identity can be associated with a registered user after registration or authentication.

### BR-006 — Identity History
Historical anonymous-to-user associations must be preserved. Original events must not be overwritten when an identity is linked.

### BR-007 — Temporal Identity Uniqueness
An `anonymous_id` can be associated with only one `user_id` at a given instant. Historical associations are allowed, but their validity intervals must not overlap.

### BR-008 — Identity Resolution
Historical events may be associated with a registered user only when the identity link was valid at the relevant event time. Point-in-time processing must also respect when the link became available to the data platform.

## 3. Session Management

### BR-009 — Session Creation
A browsing session starts when a visitor performs their first activity.

### BR-010 — Session Inactivity
A session expires after 30 minutes without activity.

### BR-011 — Session Continuity
Registration or authentication during an active session does not create a new session.

### BR-012 — Session Restart
A new session is created when a visitor returns after the previous session has expired.

### BR-013 — Session Tracking
Session records must preserve their start time, last activity time, and end time when known.

## 4. Behavioral Events

### BR-014 — Event Types
The initial supported event types are:
- `view`
- `click`
- `add_to_cart`
- `purchase`

### BR-015 — Event Uniqueness
Every event must have a unique `event_id`.

### BR-016 — Event Immutability
Raw behavioral events must be preserved. Corrections and deduplication must be handled through controlled processing rather than silently overwriting the original records.

### BR-017 — Event Timestamps
Each event must contain its occurrence timestamp and ingestion timestamp.

### BR-018 — Purchase Event
A single `purchase` event represents one confirmed order, regardless of the number of products in that order.

## 5. Shopping Cart

### BR-019 — Guest Shopping Cart
Anonymous visitors can add products to their shopping carts.

### BR-020 — Cart Persistence
An anonymous shopping cart must be preserved when the visitor registers or authenticates.

### BR-021 — Cart Consolidation
When an anonymous visitor authenticates and an account already has an active cart, both carts must be consolidated.

### BR-022 — Duplicate Products
When the same product exists in both carts, quantities must be added together.

### BR-023 — Active Cart
After consolidation, the registered user must have only one active cart.

### BR-024 — Cart History
The original anonymous cart must be preserved and marked as merged. Its historical events must remain unchanged.

### BR-025 — Idempotent Consolidation
Repeating a cart consolidation operation must not duplicate items or add quantities more than once.

## 6. Orders and Purchases

### BR-026 — Authenticated Orders
Every order must belong to a registered user.

### BR-027 — Order Items
Every order must contain one or more order items.

### BR-028 — Purchase Confirmation
A `purchase` event is generated when an order reaches the `confirmed` state.

### BR-029 — Transactional Source of Truth
The `orders` and `order_items` tables are the authoritative source for purchase information.

### BR-030 — Purchase Deduplication
A confirmed order must not generate duplicate purchase events.

## 7. Data Quality and Point-in-Time Correctness

### BR-031 — Primary Identifiers
Primary identifiers must be unique and non-null.

### BR-032 — Referential Integrity
Relationships between entities must be validated during data processing.

### BR-033 — Valid Quantities
Product quantities must be greater than zero.

### BR-034 — Valid Monetary Values
Monetary values must use decimal precision and must not be negative unless a specific business rule permits it.

### BR-035 — Point-in-Time Correctness
Features used for model training must only use information available at the prediction or training cutoff time.

### BR-036 — Late Arriving Events
Events arriving after their occurrence time must retain both timestamps so that event-time and data-availability rules can be evaluated.

## 8. Scope

These rules define the initial ShopSmart business behavior. Changes must be documented and version-controlled before implementation.
