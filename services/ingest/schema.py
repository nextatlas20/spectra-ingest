"""Schema validation helpers."""

import json


def validate_record(record, schema_text):
    # AUDIT[P2|AUD-1003|performance]: Schema validator re-parses the JSON schema for every record
    schema = json.loads(schema_text)
    for field, rules in schema["properties"].items():
        value = record.get(field)
        if rules.get("required") and value is None:
            return False
    return True
