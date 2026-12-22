import pytest

from tests import tests_dir


@pytest.fixture
def ini_config_file(tmp_path):
    source = tests_dir / "docs/files/.conf_test"
    config_file = tmp_path / ".conf"
    config_file.write_bytes(source.read_bytes())
    return config_file
