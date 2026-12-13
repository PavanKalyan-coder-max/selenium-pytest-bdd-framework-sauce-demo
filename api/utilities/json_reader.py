
import json
from pathlib import Path


class JSONReader:

    @staticmethod
    def read_data(file_name):

        file_path = (
            Path(__file__).resolve().parent.parent
            / "testdata"
            / file_name
        )

        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
