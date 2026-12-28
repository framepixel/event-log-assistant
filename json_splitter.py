# %%
import json
from pathlib import Path
import csv
from shared_config import COLUMNS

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
        for relationship in obj.get("relationships", []):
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

def bpi_event_rows(log):
    """
    Generate rows for the events CSV file from the BPI log data.
    
    Args:
        log (dict): The BPI log data as a Python dictionary.
    Yields:
        dict: A dictionary representing a row for the events CSV file.
    """
    for event in log["events"]:
        attributes = {a["name"]: a["value"] for a in event["attributes"]}
        yield {"event_id": event["id"],
                "event_type": event["type"],
                "event_time": event["time"],
                "accepted": attributes["Accepted"],
                "action": attributes["Action"],
                "application_type": attributes["ApplicationType"],
                "credit_score": attributes["CreditScore"], 
                "event_id_raw": attributes["EventIDraw"],
                "event_origin": attributes["EventOrigin"],
                "first_withdrawal_amount": attributes["FirstWithdrawalAmount"],
                "loan_goal": attributes["LoanGoal"],
                "monthly_cost": attributes["MonthlyCost"],
                "number_of_terms": attributes["NumberOfTerms"],
                "offer_id": attributes["OfferID"],
                "offered_amount": attributes["OfferedAmount"],
                "requested_amount": attributes["RequestedAmount"],
                "selected": attributes["Selected"],
                "case_id": attributes["case"],
                "idx": attributes["idx"],
                "lifecycle": attributes["lifecycle"],
                "resource": attributes["resource"],
                "source_event_id": attributes["EventID"]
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
    # Load the JSON log file
    log = load_json_file(Path(__file__).parent / 'data/raw/order-management.json')

    # Create the output directory if it doesn't exist
    output_dir = Path(__file__).parent / "data/csv_files/order-management"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write the data to CSV files
    write_csv(output_dir / 'events.csv', COLUMNS["events"], event_rows(log))
    write_csv(output_dir / 'objects.csv', COLUMNS["objects"], object_rows(log))
    write_csv(output_dir / 'event_object.csv', COLUMNS["event_object"], event_object_rows(log))
    write_csv(output_dir / 'object_object.csv', COLUMNS["object_object"], object_object_rows(log))
    write_csv(output_dir / 'object_attributes.csv', COLUMNS["object_attributes"], object_attribute_rows(log))