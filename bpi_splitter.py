import ijson
from pathlib import Path
from json_splitter import event_object_rows, object_object_rows, object_rows, write_csv, bpi_event_rows
from shared_config import COLUMNS
from itertools import islice

BPI_PATH = Path(__file__).parent / 'data/raw/bpic2017-ocel2.json'
output_dir = Path(__file__).parent / "data/csv_files/bpic2017"

if __name__ == "__main__":
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(BPI_PATH, "rb") as file:
        log_events = {"events": ijson.items(file, "events.item")}
        write_csv(output_dir / "events.csv", COLUMNS["bpi_events"], bpi_event_rows(log_events))

    with open(BPI_PATH, "rb") as file:
        log_objects = {"objects": ijson.items(file, "objects.item")}
        write_csv(output_dir / "objects.csv", COLUMNS["objects"], object_rows(log_objects))

    with open(BPI_PATH, "rb") as file:
        log_event_object = {"events": ijson.items(file, "events.item")}
        write_csv(output_dir / "event_object.csv", COLUMNS["event_object"], event_object_rows(log_event_object))

    with open(BPI_PATH, "rb") as file:
        log_object_object = {"objects": ijson.items(file, "objects.item")}
        write_csv(output_dir / "object_object.csv", COLUMNS["object_object"], object_object_rows(log_object_object))