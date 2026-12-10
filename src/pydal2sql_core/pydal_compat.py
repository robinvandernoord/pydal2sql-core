"""
Imports from pydal internals whose location depends on the installed pydal version.

pydal 20261107.0 merged the `adapters`, `dialects`, `parsers` and `representers` packages into
`pydal.backend_base` (the shared base classes) and `pydal.backends` (one module per database), and renamed
`Postgre` / `PostgreDialect` to `Postgres` / `PostgresDialect`. The classes kept their behavior,
so only the import locations differ.
"""

from importlib.util import find_spec

# True on pydal >= 20261107.0; False on the older `pydal.adapters` / `pydal.dialects` layout.
PYDAL_BACKENDS_LAYOUT = find_spec("pydal.backend_base") is not None

# Only one of these branches runs in a given environment; CI covers both by testing against both pydal layouts.
if PYDAL_BACKENDS_LAYOUT:  # pragma: no cover
    from pydal.backend_base import Dialect, SQLAdapter, SQLDialect
    from pydal.backends.mysql import MySQL, MySQLDialect
    from pydal.backends.postgres import Postgres, PostgresDialect
    from pydal.backends.sqlite import SQLite, SQLiteDialect
else:  # pragma: no cover
    # Import from the defining submodules: the package `__init__` modules have no `__all__`, so mypy
    # would reject the implicit re-exports. The `no-redef` ignores are only needed on the new layout.
    from pydal.adapters.base import SQLAdapter  # type: ignore[no-redef, unused-ignore]
    from pydal.adapters.mysql import MySQL
    from pydal.adapters.postgres import Postgre as Postgres
    from pydal.adapters.sqlite import SQLite
    from pydal.dialects import Dialect  # type: ignore[no-redef, unused-ignore]
    from pydal.dialects.base import SQLDialect  # type: ignore[no-redef, unused-ignore]
    from pydal.dialects.mysql import MySQLDialect
    from pydal.dialects.postgre import PostgreDialect as PostgresDialect
    from pydal.dialects.sqlite import SQLiteDialect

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
