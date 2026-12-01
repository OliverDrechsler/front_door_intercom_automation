from pathlib import Path
from unittest.mock import patch

import yaml

from config.config_util import Configuration


def create_test_configuration() -> Configuration:
    config_file = Path(__file__).parent.parent / "config_template.yaml"
    with config_file.open(encoding="utf-8") as file:
        config = yaml.safe_load(file)
    config["otp"]["password"] = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"

    with (
        patch.object(
            Configuration,
            "_Configuration__define_config_file",
            return_value=str(config_file),
        ),
        patch.object(
            Configuration,
            "_Configuration__read_config",
            return_value=config,
        ),
    ):
        return Configuration()
