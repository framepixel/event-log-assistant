import os
import snowflake.connector
from dotenv import load_dotenv
from pathlib import Path
from shared_config import COLUMNS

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

def load_table(conn, file_path, table_name, columns):
    """
    Upload a CSV file to a Snowflake table.
    
    Args:
        conn: Snowflake connection object.
        file_path (Path): The path to the CSV file.
        table_name (str): The name of the Snowflake table to upload to.
        columns (list): The list of column names for the table.

    Returns:
        None
    """
    posix_file_path = file_path.as_posix()  # Convert to POSIX path for Snowflake
    with conn.cursor() as cur:
        cur.execute(f"""
            create or replace table raw.{table_name} (
                {', '.join([f'{col} varchar' for col in columns])}
            );
        """)
        cur.execute(f"put 'file://{posix_file_path}' @%{table_name} overwrite = true;");

        cur.execute(f"""
            copy into raw.{table_name}
            from @%{table_name}
            file_format = (type = csv skip_header = 1 field_optionally_enclosed_by = '"');
        """)
        print(cur.fetchall())

if __name__ == "__main__":
    conn = get_connection()
    try:
        # Events
        events_file_path = Path(__file__).parent / 'data/csv_files/order-management/events.csv'
        events_columns = COLUMNS["events"]
        load_table(conn, events_file_path, "events", events_columns)

        # Objects
        objects_file_path = Path(__file__).parent / 'data/csv_files/order-management/objects.csv'
        objects_columns = COLUMNS["objects"]
        load_table(conn, objects_file_path, "objects", objects_columns)

        # Event-Object Relationships
        event_object_file_path = Path(__file__).parent / 'data/csv_files/order-management/event_object.csv'
        event_object_columns = COLUMNS["event_object"]
        load_table(conn, event_object_file_path, "event_object", event_object_columns)

        # Object-Object Relationships
        object_object_file_path = Path(__file__).parent / 'data/csv_files/order-management/object_object.csv'
        object_object_columns = COLUMNS["object_object"]
        load_table(conn, object_object_file_path, "object_object", object_object_columns)

        # Object Attributes
        object_attribute_file_path = Path(__file__).parent / 'data/csv_files/order-management/object_attributes.csv'
        object_attribute_columns = COLUMNS["object_attribute"]
        load_table(conn, object_attribute_file_path, "object_attributes", object_attribute_columns)
    finally:
        conn.close()