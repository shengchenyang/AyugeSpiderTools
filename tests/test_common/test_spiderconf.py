from unittest.mock import patch

import pytest
from scrapy.settings import Settings

from ayugespidertools.common.multiplexing import ReuseOperation
from ayugespidertools.common.spiderconf import (
    ESConfCreator,
    KafkaConfCreator,
    MongoDBConfCreator,
    MQConfCreator,
    MysqlConfCreator,
    OracleConfCreator,
    OssConfCreator,
    PostgreSQLConfCreator,
    ProxyCreator,
    get_spider_conf,
)
from ayugespidertools.common.utils import Tools
from tests import tests_dir


@pytest.mark.parametrize("remote_format", ["json", "yaml"])
@pytest.mark.parametrize(
    "creator",
    [
        MysqlConfCreator,
        MongoDBConfCreator,
        PostgreSQLConfCreator,
        ESConfCreator,
        OracleConfCreator,
        MQConfCreator,
        KafkaConfCreator,
        ProxyCreator,
        OssConfCreator,
    ],
)
def test_get_spider_conf_matches_local_conf(ini_config_file, creator, remote_format):
    local_settings = Settings(
        ReuseOperation.fetch_local_conf(ini_config_file.parent, {})
    )
    remote_settings = Settings({"APP_CONF_MANAGE": True})
    remote_file = tests_dir / "docs/files" / f".{remote_format}_test"
    remote_option = {"url": remote_file.as_uri(), "format": remote_format}
    remote_text = remote_file.read_text(encoding="utf-8")

    with patch.object(Tools, "get_remote_kvs", return_value=remote_text) as fetch:
        local_conf = get_spider_conf(creator(), local_settings, {})
        fetch.assert_not_called()
        remote_conf = get_spider_conf(creator(), remote_settings, remote_option)
        fetch.assert_called()

    assert local_conf is not None
    assert remote_conf == local_conf
