COLUMNS = {"events": ["event_id", "event_type", "event_time"], 
            "objects": ["object_id", "object_type"], 
            "event_object": ["event_id", "object_id", "qualifier"], 
            "object_object": ["source_object_id", "target_object_id", "qualifier"], 
            "object_attributes": ["object_id", "attribute_name", "attribute_value", "attribute_time"],
            "bpi_events": ["event_id", "event_type", "event_time", "accepted", "action", "application_type", 
                            "credit_score", "event_id_raw", "event_origin", "first_withdrawal_amount", "loan_goal", 
                            "monthly_cost", "number_of_terms", "offer_id", "offered_amount", "requested_amount", 
                            "selected", "case_id", "idx", "lifecycle", "resource", "source_event_id"] }

LOADS = {
    "raw": {
        "folder": "order-management",
        "tables": {"events": "events", 
                   "objects": "objects", 
                   "event_object": "event_object", 
                   "object_object": "object_object", 
                   "object_attributes": "object_attributes"},  # table: key in COLUMNS
    },
    "raw_bpic2017": {
        "folder": "bpic2017",
        "tables": {"events": "bpi_events",
                   "objects": "objects",
                   "event_object": "event_object",
                   "object_object": "object_object",
                   }
    },
}