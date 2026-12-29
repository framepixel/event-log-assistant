import duckdb
from pathlib import Path
from snowflake_connector import get_connection

DB_PATH = Path(__file__).parent / 'data/event_log.duckdb'

conn = get_connection()

db = duckdb.connect(str(DB_PATH))  # data/event_log.duckdb

schemas = {"raw": ["events", "objects", "event_object", "object_object", "object_attributes"], 
           "analytics": ["fct_orders", "fct_order_items", "fct_packages", "fct_applications", "fct_offers"],
           "raw_bpic2017": ["events", "objects", "event_object", "object_object"]}
try:
    for schema, tables in schemas.items():
        db.execute(f"create schema if not exists {schema}")
        for table_name in tables:
            with conn.cursor() as cur:
                cur.execute(f"select * from {schema}.{table_name}")
                arrow_table = cur.fetch_arrow_all()

            arrow_table = arrow_table.rename_columns([name.lower() for name in arrow_table.column_names])
            db.execute(f"create or replace table {schema}.{table_name} as select * from arrow_table")

            snowflake_row_count = arrow_table.num_rows
            duckdb_row_count = db.execute(f"select count(*) from {schema}.{table_name}").fetchone()[0]
            if snowflake_row_count != duckdb_row_count:
                raise ValueError(f"Row count mismatch for {schema}.{table_name}: Snowflake={snowflake_row_count}, DuckDB={duckdb_row_count}")
            print(f"Successfully exported {schema}.{table_name} with {snowflake_row_count} rows.")
finally:
    conn.close()
    db.close()