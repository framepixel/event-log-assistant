# Marts and grain

## Concept

A mart is a table built for questions. Its **grain** is what one row represents, and choosing it is the first design decision.

- **Fan-out:** a join that multiplies rows. An order can be split over several packages, so joining packages to orders repeats the order price. On this log, total revenue would come out 2.4 times too high, without an error.
- **Conditional aggregation:** a `case` inside `min()` or `count()` turns many event rows into one row with a column per event type. It needs one join, instead of one join per event type.
- **Aggregate first, then join:** each CTE is brought to one row per key before the final join.

## Decisions for this project

| Mart | One row per |
| --- | --- |
| `fct_orders` | order |
| `fct_packages` | package |
| `fct_order_items` | item, with its order and its package |

- `fct_order_items` connects orders and packages, because each item belongs to exactly one of each.
- An order counts as delivered when its last package arrives: `max(delivered_at)`.
- Column descriptions state units, time zone and known quirks, because the LLM prompt uses them. What the log does not say, such as the currency, is described as unknown.
- Totals are compared with numbers counted from the source files. A model with swapped IDs still had the right row count, and only the totals and the `unique` test show that kind of mistake.

## Interview questions

1. What is the grain of a table, and why decide it before writing the SQL?
2. A dashboard shows more than twice the real revenue. How do you find out whether a join is the cause?
3. How would you calculate the time from order to delivery when an order ships in several packages?
