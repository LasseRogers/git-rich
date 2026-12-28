import pytest

from gitrich.lol.ingest import is_blank


@pytest.mark.parametrize("content, blank", [
    (b"", True),
    (b"\r\n", True),
    (b"gameid,datacompleteness,url\n", False),
])
def test_is_blank(tmp_path, content, blank):
    path = tmp_path / "2027_LoL_esports_match_data_from_OraclesElixir.csv"
    path.write_bytes(content)
    assert is_blank(path) is blank
