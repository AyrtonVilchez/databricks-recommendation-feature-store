from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = PROJECT_ROOT / "config" / "dev.yml"


def load_dev_config():
    with CONFIG_PATH.open(encoding="utf-8") as file:
        return yaml.safe_load(file)


def test_dev_environment_is_configured():
    config = load_dev_config()

    assert config["environment"] == "dev"


def test_feature_store_catalog_is_defined():
    config = load_dev_config()

    assert config["databricks"]["catalog"] == "ml_feature_store"


def test_required_schemas_are_defined():
    config = load_dev_config()

    schemas = config["databricks"]["schemas"]

    expected_schemas = {
        "bronze",
        "silver",
        "gold",
        "features",
        "ml",
        "monitoring",
    }

    assert expected_schemas.issubset(set(schemas.keys()))


def test_development_mode_is_enabled():
    config = load_dev_config()

    assert config["processing"]["mode"] == "development"
