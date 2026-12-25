# Staging models for an event log

## Concept

A staging model cleans one raw table: it renames, casts and does nothing else. Joins and calculations come later, in the marts. Every later model then starts from the same clean columns.

- **Composite key:** a key made of several columns. In `event_object`, the same employee can be both `forwarder` and `shipper` of one event, so event and object alone are not unique. The key needs the qualifier too.
- **Time zones:** `10:08:18Z` and `12:08:18+02:00` are the same moment. In Snowflake, casting text straight to `timestamp_ntz` drops the offset without an error. Casting to `timestamp_tz` first keeps it.
- **Compiling is not enough:** `dbt compile` can succeed on a model that selects a column that does not exist. `dbt build` runs the models and tests against the warehouse.

## Decisions for this project

- All times are converted to UTC and stored as `timestamp_ntz`, so events and attributes can be compared.
- `attribute_value` stays text, because it holds both numbers (price, weight) and words (role). Marts cast the attributes they need.
- Composite keys are tested with `dbt_utils.unique_combination_of_columns`.
- Sources and staging models are both tested. A failure in the source tests points to the load, and a failure only in staging points to the SQL.

## Interview questions

1. What belongs in a staging model, and what does not?
2. How do you test uniqueness when no single column is unique?
3. Two systems send timestamps in different time zones. How do you make them comparable, and what can go wrong?
