"""
Imports from pydal internals whose location depends on the installed pydal version.

pydal 20261107.0 merged the `adapters`, `dialects`, `parsers` and `representers` packages into
`pydal.backend_base` (the shared base classes) and `pydal.backends` (one module per database), and renamed
`Postgre` / `PostgreDialect` to `Postgres` / `PostgresDialect`. The classes kept their behavior,
so only the import locations differ.
"""

from importlib.util import find_spec
from typing import TYPE_CHECKING

# True on pydal >= 20261107.0; False on the older `pydal.adapters` / `pydal.dialects` layout.
PYDAL_BACKENDS_LAYOUT = find_spec("pydal.backend_base") is not None

# Only one of these branches runs in a given environment; CI covers both by testing against both pydal layouts.
# Type checkers only read the new layout: with both branches they would see two definitions of every name.
# (`TYPE_CHECKING` is bound here at import, so cli_support temporarily setting `typing.TYPE_CHECKING` has no effect.)
if TYPE_CHECKING or PYDAL_BACKENDS_LAYOUT:  # pragma: no cover
    from pydal.backend_base import Dialect, SQLAdapter, SQLDialect  # ty: ignore[import-not-found]
    from pydal.backends.mysql import MySQL, MySQLDialect  # ty: ignore[import-not-found]
    from pydal.backends.postgres import Postgres, PostgresDialect  # ty: ignore[import-not-found]
    from pydal.backends.sqlite import SQLite, SQLiteDialect  # ty: ignore[import-not-found]
else:  # pragma: no cover
    from pydal.adapters.base import SQLAdapter  # ty: ignore[import-not-found]
    from pydal.adapters.mysql import MySQL  # ty: ignore[import-not-found]
    from pydal.adapters.postgres import Postgre as Postgres  # ty: ignore[import-not-found]
    from pydal.adapters.sqlite import SQLite  # ty: ignore[import-not-found]
    from pydal.dialects import Dialect  # ty: ignore[import-not-found]
    from pydal.dialects.base import SQLDialect  # ty: ignore[import-not-found]
    from pydal.dialects.mysql import MySQLDialect  # ty: ignore[import-not-found]
    from pydal.dialects.postgre import PostgreDialect as PostgresDialect  # ty: ignore[import-not-found]
    from pydal.dialects.sqlite import SQLiteDialect  # ty: ignore[import-not-found]

__all__ = [
    "PYDAL_BACKENDS_LAYOUT",
    "Dialect",
    "MySQL",
    "MySQLDialect",
    "Postgres",
    "PostgresDialect",
    "SQLAdapter",
    "SQLDialect",
    "SQLite",
    "SQLiteDialect",
]
