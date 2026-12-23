# Loading an event log into Snowflake

## Concept

An OCEL 2.0 file is nested JSON: relationships and attributes sit inside each event and object. Warehouses work best with flat tables, so a Python step splits the file first.

| Table | One row per |
| --- | --- |
| `events` | event |
| `objects` | object |
| `event_object` | event, related object and qualifier |
| `object_object` | source object, target object and qualifier |
| `object_attributes` | object, attribute name and time the value was set |

- Snowflake cannot read files on a laptop. `PUT` uploads a local file to a **stage**, a storage area inside Snowflake. Every table has its own stage, written `@%table_name`.
- `COPY INTO` bulk-loads staged files into a table. It returns one row per file, with the status and the number of rows loaded.
- A connector `execute()` call runs one statement by default. `PUT` cannot run inside a multi-statement request, so each statement gets its own call.
- Joins multiply rows. The 2,000 `place order` events have 18,639 rows in `event_object`, so counting orders after that join needs `count(distinct ...)`.

## Decisions for this project

- Five flat raw tables instead of one JSON (`VARIANT`) column. This matches one staging model per raw table, and keeps a raw-tables baseline that can be queried.
- Every raw column is `varchar`. Casting to timestamps and numbers happens in dbt staging.
- Keys include the qualifier, because the same event and object can be linked twice with different qualifiers. Object attributes include the time, because a product's price changes.
- The loader recreates each table before loading, so running it twice gives the same row counts.
- The loader uses its own role, warehouse and database, not `ACCOUNTADMIN`. Credentials come from `.env`, which Git ignores.

## Interview questions

1. Why load raw data as text and cast it later, instead of casting while loading?
2. What happens if `COPY INTO` runs twice on the same staged files?
3. When would you use an external stage (cloud storage) instead of a table stage?
