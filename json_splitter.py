# %%
import json
from pathlib import Path
import csv

# %%
def load_json_file(file_path):
    """
    Load a JSON file and return its content as a Python object.
    
    Args:
        file_path (str): The path to the JSON file.
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        return json.load(file)

# %%
log = load_json_file(Path(__file__).parent / 'data/raw/order-management.json')

# %%
def event_rows(log):
    """
    Generate rows for the events CSV file from the log data.
    
    Args:
        log (dict): The log data as a Python dictionary.
    Yields:
        dict: A dictionary representing a row for the events CSV file.
    """
    for event in log["events"]:
        yield {"event_id": event["id"],
                "event_type": event["type"],
                "event_time": event["time"]
                }

# %%
def object_rows(log):
    """
    Generate rows for the objects CSV file from the log data.
    
    Args:
        log (dict): The log data as a Python dictionary.
    Yields:
        dict: A dictionary representing a row for the objects CSV file.
    """
    for obj in log["objects"]:
        yield {"object_id": obj["id"], 
               "object_type": obj["type"]
               }

# %%
def event_object_rows(log):
    """
    Generate rows for the event-object relationships CSV file from the log data.
    
    Args:
        log (dict): The log data as a Python dictionary.
    Yields:
        dict: A dictionary representing a row for the event-object relationships CSV file.
    """
    for event in log["events"]:
        for relationship in event["relationships"]:
            yield {"event_id": event["id"], 
                   "object_id": relationship["objectId"], 
                   "qualifier": relationship["qualifier"]
                   }

# %%
def object_object_rows(log):
    """
    Generate rows for the object-object relationships CSV file from the log data.

    Args:
        log (dict): The log data as a Python dictionary.
    Yields:
        dict: A dictionary representing a row for the object-object relationships CSV file.
    """
    for obj in log["objects"]:
        for relationship in obj["relationships"]:
            yield {"source_object_id": obj["id"], 
                   "target_object_id": relationship["objectId"], 
                   "qualifier": relationship["qualifier"]
                   }

# %%
def object_attribute_rows(log):
    """
    Generate rows for the object attributes CSV file from the log data.

    Args:
        log (dict): The log data as a Python dictionary.
    Yields:
        dict: A dictionary representing a row for the object attributes CSV file.
    """
    for obj in log["objects"]:
        for attribute in obj["attributes"]:
            yield {"object_id": obj["id"], 
                   "attribute_name": attribute["name"], 
                   "attribute_value": attribute["value"], 
                   "attribute_time": attribute["time"]
                   } 

def write_csv(file_path, fieldnames, rows):
    """
    Write rows of data to a CSV file.
    
    Args:
        file_path (str): The path to the output CSV file.
        fieldnames (list): A list of field names for the CSV header.
        rows (iterable): An iterable of dictionaries representing the rows to write.
    """
    with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)

if __name__ == "__main__":
    # Create the output directory if it doesn't exist
    output_dir = Path(__file__).parent / "data/csv_files"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write the data to CSV files
    write_csv(output_dir / 'events.csv', ['event_id', 'event_type', 'event_time'], event_rows(log))
    write_csv(output_dir / 'objects.csv', ['object_id', 'object_type'], object_rows(log))
    write_csv(output_dir / 'event_object.csv', ['event_id', 'object_id', 'qualifier'], event_object_rows(log))
    write_csv(output_dir / 'object_object.csv', ['source_object_id', 'target_object_id', 'qualifier'], object_object_rows(log))
    write_csv(output_dir / 'object_attributes.csv', ['object_id', 'attribute_name', 'attribute_value', 'attribute_time'], object_attribute_rows(log))