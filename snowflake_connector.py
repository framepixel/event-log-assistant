import os
import snowflake.connector
from dotenv import load_dotenv
from pathlib import Path
from shared_config import COLUMNS, LOADS

load_dotenv()  # Load environment variables from .env file

def get_connection():
    """Get a connection to Snowflake."""
    # Establish a connection to Snowflake
    conn = snowflake.connector.connect(
        account=os.environ["SNOWFLAKE_ACCOUNT"],
        user=os.environ["SNOWFLAKE_USER"],
        password=os.environ["SNOWFLAKE_PASSWORD"],
        warehouse=os.environ["SNOWFLAKE_WAREHOUSE"],
        database=os.environ["SNOWFLAKE_DATABASE"],
        schema=os.environ["SNOWFLAKE_SCHEMA"],
        role=os.environ["SNOWFLAKE_ROLE"],
        # This script runs no async queries, so log out on close.
        # Set explicitly to silence the FutureWarning about the default changing.
        enable_server_session_keep_alive_auto_detection=False,
        arrow_number_to_decimal=True  # keep prices exact
    )
    return conn

def load_table(conn, file_path, table_name, columns, schema):
    """
    Upload a CSV file to a Snowflake table.
    
    Args:
        conn: Snowflake connection object.
        file_path (Path): The path to the CSV file.
        table_name (str): The name of the Snowflake table to upload to.
        columns (list): The list of column names for the table.
        schema (str): The schema name in Snowflake where the table resides.

    Returns:
        None
    """
    posix_file_path = file_path.as_posix()  # Convert to POSIX path for Snowflake
    with conn.cursor() as cur:
        cur.execute(f"create schema if not exists {schema};")
        
        cur.execute(f"""
            create or replace table {schema}.{table_name} (
                {', '.join([f'{col} varchar' for col in columns])}
            );
        """)
        cur.execute(f"put 'file://{posix_file_path}' @{schema}.%{table_name} overwrite = true;");

        cur.execute(f"""
            copy into {schema}.{table_name}
            from @{schema}.%{table_name}
            file_format = (type = csv skip_header = 1 field_optionally_enclosed_by = '"');
        """)
        print(f"Successfully loaded {file_path} into {schema}.{table_name}.")
        print(cur.fetchall())

if __name__ == "__main__":
    conn = get_connection()
    try:
        for schema_name, load_info in LOADS.items():
            for table_name, columns in load_info["tables"].items():
                file_path = Path(__file__).parent / f'data/csv_files/{load_info["folder"]}/{table_name}.csv'
                load_table(conn, file_path, table_name, COLUMNS[columns], schema=schema_name)

    finally:
        conn.close()