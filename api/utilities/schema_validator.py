import json
from pathlib import Path

from jsonschema import validate


class SchemaValidator:

    @staticmethod
    def validate_response(response_data, schema_file):

        schema_path = (
            Path(__file__).resolve().parent.parent
            / "schemas"
            / schema_file
        )

        with open(schema_path, "r", encoding="utf-8") as file:
            schema = json.load(file)

        validate(
            instance=response_data,
            schema=schema
        )