"""
Contains types for core.py.
"""

import typing
import warnings
from typing import Any

import pydal
from witchery import Empty

from .pydal_compat import SQLAdapter as _SQLAdapter

SUPPORTED_DATABASE_TYPES = typing.Literal["psycopg2", "sqlite3", "pymysql"]
DATABASE_ALIASES_PSQL = typing.Literal["postgresql", "postgres", "psql"]
DATABASE_ALIASES_SQLITE = typing.Literal["sqlite"]
DATABASE_ALIASES_MYSQL = typing.Literal["mysql"]

DATABASE_ALIASES = DATABASE_ALIASES_PSQL | DATABASE_ALIASES_SQLITE | DATABASE_ALIASES_MYSQL
SUPPORTED_DATABASE_TYPES_WITH_ALIASES = SUPPORTED_DATABASE_TYPES | DATABASE_ALIASES

_SUPPORTED_OUTPUT_FORMATS = typing.Literal["default", "edwh-migrate"]
SUPPORTED_OUTPUT_FORMATS = _SUPPORTED_OUTPUT_FORMATS | None
DEFAULT_OUTPUT_FORMAT: SUPPORTED_OUTPUT_FORMATS = "default"


# On the old pydal layout the base class is untyped (Any); on the new layout it is typed.
class SQLAdapter(_SQLAdapter):  # type: ignore[misc, unused-ignore]
    """
    Typing friendly version of pydal's SQL Adapter.
    """


empty = Empty()


class UniversalSet(dict[str, Any]):
    """
    Dict that claims to contain every key and falls back to returning the key itself.
    """

    def __contains__(self, _: object) -> bool:
        """
        Every key is considered present.
        """
        return True

    def __getitem__(self, item: str) -> Any:
        """
        Return the stored value, or the key itself if it is missing.
        """
        try:
            return super().__getitem__(item)
        except KeyError:
            # e.g. for mapping `timestamp` as special field type
            return item


class CustomAdapter(SQLAdapter):
    """
    Adapter that prevents actual queries.
    """

    # the new pydal layout annotates `BaseAdapter.drivers` as an empty tuple
    drivers = ("sqlite3",)  # type: ignore[assignment, unused-ignore]

    def _log_attempt(self) -> None:
        from .state import state

        if state.verbosity > 2:
            warnings.warn("Prevented attempt to execute query while migrating.")

    @property
    def types(self) -> UniversalSet:
        """
        Special type that ensures 'x in types' is always true.
        """
        return UniversalSet(super().types)

    def id_query(self, _: Any) -> Empty:  # pragma: no cover
        """
        Normally generates table._id != None.
        """
        self._log_attempt()
        return empty

    def execute(self, *_: Any, **__: Any) -> Empty:
        """
        Normally executes an SQL query on the adapter.
        """
        self._log_attempt()
        return empty

    @property
    def cursor(self) -> Empty:
        """
        Trying to connect to the database.
        """
        self._log_attempt()
        return empty


class DummyDAL(pydal.DAL):  # type: ignore
    """
    Subclass of DAL that disables committing.
    """

    def commit(self) -> None:
        """
        Do Nothing.
        """

    def __getattribute__(self, item: str) -> Any:
        """
        Replace dal._adapter with a custom adapter that doesn't run queries.
        """
        if item == "_adapter":
            # the adapter's __init__ is untyped on the new pydal layout
            return CustomAdapter(  # type: ignore[no-untyped-call, unused-ignore]
                self, "", adapter_args={"driver": "sqlite3"}, driver_args=""
            )

        return super().__getattribute__(item)

    def __call__(self, *_: Any, **__: Any) -> Empty:
        """
        Prevents calling db() and thus creating a query.
        """
        return empty


try:
    import typedal

    # DummyDAL.__call__ intentionally differs from TypeDAL.__call__ (it must not build a query)
    class DummyTypeDAL(typedal.TypeDAL, DummyDAL):  # type: ignore[misc]
        """
        Variant of DummyDAL for TypeDAL.
        """

        def __init__(self, *args: Any, **settings: Any) -> None:
            """
            Force TypeDAL to ignore project/env settings.
            """
            # dummy typedal should not look at these settings:
            settings["use_pyproject"] = False
            settings["use_env"] = False
            if not settings.get("folder"):
                settings["folder"] = "/tmp/typedal2sql"

            super().__init__(*args, **settings)

except ImportError:  # pragma: no cover
    DummyTypeDAL = DummyDAL  # type: ignore
