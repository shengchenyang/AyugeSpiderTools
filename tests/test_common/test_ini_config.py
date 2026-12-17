from configparser import ConfigParser
from pathlib import Path

import pytest

from ayugespidertools.common.confighandler import ConfigRegistry
from ayugespidertools.common.multiplexing import ReuseOperation
from ayugespidertools.common.utils import Tools
from tests import tests_dir


@pytest.fixture
def ini_config_file(tmp_path):
    source = Path(tests_dir, "docs/files/.conf_test")
    config_file = tmp_path / ".conf"
    config_file.write_bytes(source.read_bytes())
    return config_file


def test_ini_parser_matches_local_conf(ini_config_file):
    ini_text = ini_config_file.read_text(encoding="utf-8")
    assert Tools.ini_parser(ini_text) == ReuseOperation.fetch_local_conf(
        ini_config_file.parent, {}
    )


def test_ini_parser_keys_match_registry_targets(ini_config_file):
    ini_text = ini_config_file.read_text(encoding="utf-8")
    parser = ConfigParser()
    parser.read_string(ini_text)

    expected_targets = {
        "nacos": "REMOTE_CONFIG",
        "consul": "REMOTE_CONFIG",
        "spider:demo_mq_task": "spider:demo_mq_task",
        "demo_mq_task_mq": "demo_mq_task_mq",
        "mysql": "MYSQL_CONFIG",
        "mongodb:uri": "MONGODB_CONFIG",
        "mongodb": "MONGODB_CONFIG",
        "postgresql": "POSTGRESQL_CONFIG",
        "elasticsearch": "ES_CONFIG",
        "mq": "MQ_CONFIG",
        "oracle": "ORACLE_CONFIG",
        "kafka": "KAFKA_CONFIG",
        "proxy": "PROXY_CONFIG",
        "oss:ali": "OSS_CONFIG",
        "custom_section": "custom_section",
    }
    targets = {
        section: ConfigRegistry.target_for(section) for section in parser.sections()
    }
    assert targets == expected_targets

    conf_data = Tools.ini_parser(ini_text)
    settings_keys = {
        target for section, target in expected_targets.items() if section != target
    }
    assert conf_data.keys() == settings_keys | {"AYUSPIDERS_CONFIG"}
    assert all(conf_data.values())
    assert (
        conf_data["AYUSPIDERS_CONFIG"]["demo_mq_task"]["task_mq"] == "demo_mq_task_mq"
    )
