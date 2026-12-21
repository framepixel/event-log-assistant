# dbt basics

## Concept

dbt turns raw warehouse tables into clean ones using `SELECT` statements stored in Git. Each file is a **model**, and dbt creates the view or table for it. dbt does not load data: something else has to put the raw tables in the warehouse first.

- `source()` points to a raw table, `ref()` points to another model. dbt reads these to work out the build order.
- **Staging models** rename, cast and clean one raw table each. **Marts** join and aggregate them into tables that people query.
- **Tests** are queries that look for bad rows. A test passes when it finds none.
- The **grain** is what one row represents, for example "one row per order". Aggregate to the right grain before joining, or the join multiplies rows and sums come out too high.

## Decisions for this project

- Snowflake is the warehouse, with dbt 2.x.
- Staging models are views, because they are cheap and always up to date. Marts are tables, because they are queried often.
- Every model gets a unique and not-null test on its key.
- Every mart column gets a description. The LLM prompt will use these descriptions, so they affect answer quality.

## Interview questions

1. What is the difference between `source()` and `ref()`, and why not write the table name directly?
2. When would you build a model as a view, a table or an incremental model?
3. A revenue total is twice as high as expected after adding a join. How do you find the cause?
