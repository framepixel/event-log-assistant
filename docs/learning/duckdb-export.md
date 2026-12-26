# Exporting to DuckDB

## Concept

DuckDB is an analytical database that lives in one file and runs inside the Python process. There is no server and no login. Snowflake builds the data, and DuckDB serves it to the app.

- **Arrow** is an in-memory table format that both sides understand. The connector fetches a query result as an Arrow table, and DuckDB can query that Python variable by its name.
- **Types can change on the way.** By default the connector turned `number(10, 2)` prices into floating-point numbers, so total revenue ended in `.989999993`. The option `arrow_number_to_decimal=True` keeps them exact.
- **The file is a snapshot.** It does not follow changes in Snowflake.

## Decisions for this project

- The app reads DuckDB, not Snowflake. It costs nothing to run and needs no warehouse credentials in the cloud.
- Raw tables are exported as well as marts, because the evaluation compares the LLM on both.
- Column names are changed to lower case, because Snowflake returns them in capitals.
- The export replaces every table and stops with an error if a row count differs, so it is safe to run again.

## Interview questions

1. Why not let the app query the warehouse directly?
2. When is DuckDB a good choice, and when is it not?
3. How would you keep a snapshot like this up to date in production?
