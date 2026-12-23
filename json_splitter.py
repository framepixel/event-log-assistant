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
    with open(file_path, 'r') as file:
        return json.load(file)

# %%
log = load_json_file(Path(__file__).parent / 'data/order-management.json')

# %%
def event_rows(log):
    for event in log["events"]:
        yield {"event_id": event["id"],
                "event_type": event["type"],
                "event_time": event["time"]
                }

# %%
def object_rows(log):
    for obj in log["objects"]:
        yield {"object_id": obj["id"], 
               "object_type": obj["type"]
               }

# %%
def event_object_rows(log):
    for event in log["events"]:
        for relationship in event["relationships"]:
            yield {"event_id": event["id"], 
                   "object_id": relationship["objectId"], 
                   "qualifier": relationship["qualifier"]
                   }

# %%
def object_object_rows(log):
    for obj in log["objects"]:
        for relationship in obj["relationships"]:
            yield {"source_object_id": obj["id"], 
                   "target_object_id": relationship["objectId"], 
                   "qualifier": relationship["qualifier"]
                   }

# %%
def object_attribute_rows(log):
    for obj in log["objects"]:
        for attribute in obj["attributes"]:
            yield {"object_id": obj["id"], 
                   "attribute_name": attribute["name"], 
                   "attribute_value": attribute["value"], 
                   "attribute_time": attribute["time"]
                   } 


if __name__ == "__main__":
    events = list(event_rows(log))
    objects = list(object_rows(log))
    event_object = list(event_object_rows(log))
    object_object = list(object_object_rows(log))
    object_attributes = list(object_attribute_rows(log))

    output_dir = Path(__file__).parent / "csv_files"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write the data to CSV files
    with open(output_dir / 'events.csv', 'w', newline='') as csvfile:
        fieldnames = list(events[0].keys())
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for event in events:
            writer.writerow(event)

    with open(output_dir / 'objects.csv', 'w', newline='') as csvfile:
        fieldnames = list(objects[0].keys())
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for obj in objects:
            writer.writerow(obj)

    with open(output_dir / 'event_object.csv', 'w', newline='') as csvfile:
        fieldnames = list(event_object[0].keys())
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for eo in event_object:
            writer.writerow(eo)

    with open(output_dir / 'object_object.csv', 'w', newline='') as csvfile:
        fieldnames = list(object_object[0].keys())
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for oo in object_object:
            writer.writerow(oo)

    with open(output_dir / 'object_attributes.csv', 'w', newline='') as csvfile:
        fieldnames = list(object_attributes[0].keys())
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for oa in object_attributes:
            writer.writerow(oa)