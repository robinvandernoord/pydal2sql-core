import inspect
import textwrap
import typing

import configuraptor
import pytest

from src.pydal2sql_core import state as state_module
from src.pydal2sql_core.state import (
    DB_Types,
    DEFAULT_VERBOSITY,
    ApplicationState,
    Config,
    Verbosity,
    create_enum_from_literal,
    get_pydal2sql_config,
)


@pytest.fixture(autouse=True)
def fresh_config():
    # Config is a singleton, make sure every test starts (and ends) without a cached instance:
    configuraptor.Singleton.clear(Config)
    yield
    configuraptor.Singleton.clear(Config)


@pytest.fixture
def pyproject(tmp_path):
    toml = tmp_path / "pyproject.toml"
    toml.write_text(
        textwrap.dedent(
            """
            [tool.pydal2sql]
            db-type = "psql"
            tables = ["person", "pet"]
            magic = true
            """
        )
    )
    return toml


def test_enum_repr():
    assert repr(DB_Types).startswith("DBType(")
    assert "'psql'" in repr(DB_Types)
    assert "'sqlite3'" in repr(DB_Types)


def test_create_enum_from_literal():
    flat = create_enum_from_literal("Flat", typing.Literal["one", "two words"])
    assert flat.ONE.value == "one"
    assert flat.TWO_WORDS.value == "two words"

    nested = create_enum_from_literal("Nested", typing.Union[typing.Literal["a"], typing.Literal["b", "c"]])
    assert [m.value for m in nested] == ["a", "b", "c"]

    single = create_enum_from_literal("Single", "just-one")
    assert [m.value for m in single] == ["just-one"]


def test_verbosity_comparisons():
    assert Verbosity.verbose > Verbosity.normal
    assert Verbosity.verbose > 2
    assert Verbosity.verbose > "2"
    assert Verbosity.verbose >= 3
    assert Verbosity.quiet < Verbosity.debug
    assert Verbosity.quiet <= "1"
    assert not Verbosity.quiet >= Verbosity.normal

    assert Verbosity.normal == 2
    assert Verbosity.normal == "2"
    assert Verbosity.normal == Verbosity.normal
    assert Verbosity.normal != Verbosity.debug
    # None means the default verbosity:
    assert Verbosity.normal == None  # noqa: E711
    assert Verbosity.debug != None  # noqa: E711

    # special values used by Typer:
    assert Verbosity.normal != Ellipsis
    assert Verbosity.normal != inspect._empty

    with pytest.raises(TypeError):
        assert Verbosity.normal == 2.0

    assert hash(Verbosity.verbose) == hash("3")
    assert {Verbosity.verbose: True}[Verbosity.verbose]


def test_get_config_from_toml(pyproject):
    config = get_pydal2sql_config(toml_path=str(pyproject), magic=False, output=None)

    assert config.db_type == "psql"
    assert config.tables == ["person", "pet"]
    # cli overwrites win over the toml, but None values are ignored:
    assert config.magic is False
    assert config.output is None
    assert config.pyproject == str(pyproject)


def test_get_config_without_toml(monkeypatch, capsys):
    monkeypatch.setattr(state_module, "find_pyproject_toml", lambda: None)

    config = get_pydal2sql_config()
    assert config.db_type is None
    assert config.pyproject is None
    assert not capsys.readouterr().err

    configuraptor.Singleton.clear(Config)

    config = get_pydal2sql_config(verbosity=Verbosity.verbose)
    assert config.db_type is None
    assert "falling back to defaults" in capsys.readouterr().err

    with pytest.raises(ValueError):
        get_pydal2sql_config(verbosity=Verbosity.debug)


FALLBACK_WARNING = "falling back to defaults"


@pytest.mark.parametrize(
    ("verbosity", "warns"),
    [(Verbosity.quiet, False), (Verbosity.normal, False), (Verbosity.verbose, True)],
)
def test_get_config_without_toml_keeps_overwrites(monkeypatch, capsys, verbosity, warns):
    # regression: this used to raise "TypeError: Config() takes no arguments"
    monkeypatch.setattr(state_module, "find_pyproject_toml", lambda: None)

    config = get_pydal2sql_config(verbosity=verbosity, magic=True, db_type="sqlite", output=None)
    assert config.magic is True
    assert config.db_type == "sqlite"
    assert config.output is None
    assert config.function == "define_tables"
    assert config.pyproject is None
    assert (FALLBACK_WARNING in capsys.readouterr().err) is warns


def test_get_config_without_toml_debug_still_raises(monkeypatch):
    monkeypatch.setattr(state_module, "find_pyproject_toml", lambda: None)

    with pytest.raises(ValueError):
        get_pydal2sql_config(verbosity=Verbosity.debug, magic=True)


@pytest.mark.parametrize(
    ("verbosity", "warns"),
    [(Verbosity.quiet, False), (Verbosity.normal, False), (Verbosity.verbose, True)],
)
@pytest.mark.parametrize(
    "contents",
    ["", '[project]\nname = "something"\n'],
    ids=["empty file", "no tool table"],
)
def test_get_config_without_tool_table_keeps_overwrites(tmp_path, capsys, verbosity, warns, contents):
    # regression: the fallback for a pyproject.toml without a [tool] table also raised TypeError.
    toml = tmp_path / "pyproject.toml"
    toml.write_text(contents)

    config = get_pydal2sql_config(toml_path=str(toml), verbosity=verbosity, magic=True)
    assert config.magic is True
    assert config.db_type is None
    assert config.pyproject is None
    assert (FALLBACK_WARNING in capsys.readouterr().err) is warns


def test_get_config_without_tool_table_debug_still_raises(tmp_path):
    toml = tmp_path / "pyproject.toml"
    toml.write_text('[project]\nname = "something"\n')

    with pytest.raises(KeyError):
        get_pydal2sql_config(toml_path=str(toml), verbosity=Verbosity.debug, magic=True)


@pytest.mark.parametrize("verbosity", [Verbosity.quiet, Verbosity.normal, Verbosity.verbose, Verbosity.debug])
def test_get_config_without_section(tmp_path, capsys, verbosity):
    # a [tool] table without a pydal2sql section loads fine (defaults + cli arguments), at every verbosity.
    toml = tmp_path / "pyproject.toml"
    toml.write_text('[tool.other]\nkey = "value"\n')

    config = get_pydal2sql_config(toml_path=str(toml), verbosity=verbosity, magic=True)
    assert config.magic is True
    assert config.db_type is None
    assert config.pyproject == str(toml)
    assert not capsys.readouterr().err


def test_get_config_broken_toml_keeps_overwrites(tmp_path, capsys):
    # regression: the fallback after a parse error also raised TypeError when cli arguments were passed.
    broken = tmp_path / "pyproject.toml"
    broken.write_text("[tool.pydal2sql\n")

    config = get_pydal2sql_config(toml_path=str(broken), magic=True)
    assert config.magic is True
    assert config.pyproject is None
    assert not capsys.readouterr().err

    configuraptor.Singleton.clear(Config)

    # debug still shows the real problem:
    with pytest.raises(Exception, match="(?i)toml|expected|invalid"):
        get_pydal2sql_config(toml_path=str(broken), verbosity=Verbosity.debug, magic=True)


def test_get_config_missing_explicit_toml(capsys):
    config = get_pydal2sql_config(toml_path="does-not-exist.toml", verbosity=Verbosity.verbose, magic=True)
    assert config.magic is True
    assert FALLBACK_WARNING in capsys.readouterr().err

    configuraptor.Singleton.clear(Config)

    with pytest.raises(FileNotFoundError):
        get_pydal2sql_config(toml_path="does-not-exist.toml", verbosity=Verbosity.debug)


def test_application_state_without_toml(monkeypatch):
    monkeypatch.setattr(state_module, "find_pyproject_toml", lambda: None)

    app_state = ApplicationState()
    config = app_state.load_config(magic=True, tables=["person"])
    assert config.magic is True
    assert config.tables == ["person"]
    assert app_state.get_config() is config


def test_get_config_invalid_toml(tmp_path, capsys):
    broken = tmp_path / "pyproject.toml"
    broken.write_text("[tool.pydal2sql\n")

    config = get_pydal2sql_config(toml_path=str(broken), verbosity=Verbosity.verbose)
    assert config.pyproject is None
    assert "falling back to defaults" in capsys.readouterr().err


def test_application_state(pyproject):
    app_state = ApplicationState()
    assert app_state.verbosity == DEFAULT_VERBOSITY
    assert app_state.config is None

    config = app_state.load_config(config_file=str(pyproject), verbosity=Verbosity.verbose)
    assert app_state.verbosity == Verbosity.verbose
    assert app_state.config_file == str(pyproject)
    assert app_state.config is config
    assert config.db_type == "psql"

    # get_config reuses the loaded config:
    assert app_state.get_config() is config

    updated = app_state.update_config(db_type="mysql", tables=None)
    assert updated is config
    assert updated.db_type == "mysql"
    assert updated.tables == ["person", "pet"]


def test_application_state_lazy_config(pyproject):
    app_state = ApplicationState(config_file=str(pyproject))

    # get_config loads the config when it was not loaded yet:
    config = app_state.get_config()
    assert app_state.config is config
    assert config.tables == ["person", "pet"]
