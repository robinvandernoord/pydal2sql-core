import pytest

from src.pydal2sql_core.state import Verbosity, state
from src.pydal2sql_core.types import CustomAdapter, DummyDAL, UniversalSet, empty


def test_universal_set():
    types = UniversalSet({"string": "VARCHAR(%(length)s)"})

    assert "string" in types
    assert "anything" in types
    assert types["string"] == "VARCHAR(%(length)s)"
    # missing keys are mapped to themselves:
    assert types["timestamp"] == "timestamp"


def test_custom_adapter(monkeypatch):
    db = DummyDAL(None, migrate=False)
    adapter = db._adapter

    assert isinstance(adapter, CustomAdapter)
    assert isinstance(adapter.types, UniversalSet)
    assert "made-up-type" in adapter.types

    # quiet by default:
    assert adapter.execute("SELECT 1;") is empty
    assert adapter.cursor is empty

    monkeypatch.setattr(state, "verbosity", Verbosity.verbose)
    with pytest.warns(UserWarning, match="Prevented attempt to execute query"):
        assert adapter.execute("SELECT 1;") is empty
