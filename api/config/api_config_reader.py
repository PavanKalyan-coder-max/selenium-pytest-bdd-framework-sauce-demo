
import configparser
from pathlib import Path


class APIConfigReader:

    _config = configparser.ConfigParser()
    _config_path = Path(__file__).resolve().parent / "api_config.ini"

    _config.read(_config_path)

    @classmethod
    def get_base_url(cls, environment="QA"):
        return cls._config.get(environment, "base_url")

    @classmethod
    def get_timeout(cls):
        return cls._config.getint("API", "timeout")
