# Changelog

<!--next-version-placeholder-->

## v0.7.6 (2026-12-18)

### Build
* mark Python 3.15 support

## v0.7.5 (2026-12-17)

### Fix
* **compat:** support PyDAL 20261107.0

## v0.7.4 (2026-11-13)

### Fix
* **pydal:** revert support for pydal >= 20261107.0 and pin below it

## v0.7.3 (2026-11-10)

### Fixes
* **pydal:** support both legacy and backend-based imports
* **ci:** run checks on Python 3.12

## v0.7.2 (2026-04-22)

### Fix

* `render_schema_from_code`: pass write mode (w/a) to Path.write ([`c258473`](https://github.com/robinvandernoord/pydal2sql-core/commit/c258473a9e1008f7c50410d56f34a70b44d30bd8))

## v0.7.1 (2026-04-22)

### Fix

* **cli:** Always run schema definition functions when tables filter is provided ([`b99c184`](https://github.com/robinvandernoord/pydal2sql-core/commit/b99c18467afb5c225eedb4cddd166f6103bddb7f))

## v0.7.0 (2026-04-22)

### Feature

* Extract reusable `find_file_contents` ([`4a1832b`](https://github.com/robinvandernoord/pydal2sql-core/commit/4a1832b6220da3aa57da83b8bfa366454a8bb2b5))

## v0.6.1 (2026-04-22)

### Fix

* Support setting `db_type` from code again ([`d9cf38a`](https://github.com/robinvandernoord/pydal2sql-core/commit/d9cf38a234b5c51a3d15adf343e9e4ada220b68c))

## v0.6.0 (2026-04-22)

### Feature

* Extract reusable 'render_schema_from_code' from 'handle_cli' ([`578c1bf`](https://github.com/robinvandernoord/pydal2sql-core/commit/578c1bf28f434f994467397e551954d287d454d3))

### Documentation

* Mark support for newer python versions ([`732f231`](https://github.com/robinvandernoord/pydal2sql-core/commit/732f231441a31c66aa0d6c6f8442363b497e38ae))

## v0.5.1 (2025-11-01)

### Fix

* Set default db type to None instead of `postpone` ([`a9924ca`](https://github.com/robinvandernoord/pydal2sql-core/commit/a9924caf49d098e21e1f1c30d9bcb767af988a92))

## v0.5.0 (2025-11-01)

### Feature

* **helpers:** Add detect_typedal() to identify TypeDAL imports ([`60af2b6`](https://github.com/robinvandernoord/pydal2sql-core/commit/60af2b6c0fca1961a2ab7bde7838d9f0576eea26))
* **cli:** Print traceback when verbosity >2 on migration errors ([`9faa303`](https://github.com/robinvandernoord/pydal2sql-core/commit/9faa30381068d01ca53670f43cc8108182237456))

### Fix

* **types:** Allow unmapped SQL types via UniversalSet to prevent type rejections ([`8db7944`](https://github.com/robinvandernoord/pydal2sql-core/commit/8db7944de6a59dfc68bf0d803d310481008f2cc9))
* Reuse typedal's `evaluate_forward_reference` logic which deals with differences in Python versions ([`6b7dae3`](https://github.com/robinvandernoord/pydal2sql-core/commit/6b7dae3c526014868e5f352996482c9aafc39292))

## v0.4.0 (2024-08-05)

### Feature

* Add core_stub functionality to generate a stub migration ([`cdfa7f2`](https://github.com/robinvandernoord/pydal2sql-core/commit/cdfa7f237b6e97de0f350a104ebb67937ec259e8))

## v0.3.8 (2024-07-04)

### Fix

* Update PYTHONPATH for local imports, which could help some cases ([`6c5fb17`](https://github.com/robinvandernoord/pydal2sql-core/commit/6c5fb17b5594ff68a375d29a48debb165af02e83))

## v0.3.7 (2024-05-01)

### Fix

* Allow indented blocks if magic ✨ is enabled ([`98d1955`](https://github.com/robinvandernoord/pydal2sql-core/commit/98d1955e29c9f457fec68c0b4c20de4f7d458ca5))

## v0.3.6 (2024-04-17)

### Fix

* If 'default=' is a callable, it's result is NOT stored in the CREATE statement ([`3548347`](https://github.com/robinvandernoord/pydal2sql-core/commit/35483479c63986110e69dfd61a7d75ede15262be))

## v0.3.5 (2024-03-20)

### Fix

* Require 'black' as a dependency ([`3cf51d3`](https://github.com/robinvandernoord/pydal2sql-core/commit/3cf51d3894e90ddd5ea6677c4fdb70a1b03a364b))

## v0.3.4 (2023-12-05)

### Fix

* Sqlite:memory is now mapped to sqlite dialect ([`3aa4666`](https://github.com/robinvandernoord/pydal2sql-core/commit/3aa466602e6acb771fb63189f74cfa8eaaf398f0))
* **typedal:** TypeDAL 2.2 fix ([`2f2f3e4`](https://github.com/robinvandernoord/pydal2sql-core/commit/2f2f3e446bb714df9d86f8f5b525aeac8cb8dd3d))

## v0.3.3 (2023-11-20)

### Fix

* Don't `create` on `alter` fail automatically, let the user decide ([`2fbc3cc`](https://github.com/robinvandernoord/pydal2sql-core/commit/2fbc3cc0fe085a7aeec466c4f6fb3ce82e96fd72))

## v0.3.2 (2023-11-20)

### Fix

* **create:** Migrations are now printed in the same order the tables are defined ([`ad2b1f8`](https://github.com/robinvandernoord/pydal2sql-core/commit/ad2b1f8e281f425baee1fb2efec84f0850f5c307))

## v0.3.1 (2023-11-20)

### Fix

* Use `--output-file -` will print to stdout ([`e49a7ac`](https://github.com/robinvandernoord/pydal2sql-core/commit/e49a7ac171089fb4c06c38d7eebdff2eda49f8cf))
* Don't write empty migrations ([`c2cb33e`](https://github.com/robinvandernoord/pydal2sql-core/commit/c2cb33ede1db6de95261aa361c66d9e992b0219b))

## v0.3.0 (2023-11-20)

### Feature

* Prevent duplicate migrations in edwh-migrate format ([`1592173`](https://github.com/robinvandernoord/pydal2sql-core/commit/1592173f91dd5ccfab49137ce345dddc44c1fa90))

## v0.2.0 (2023-11-17)

### Feature

* Use a dummy DAL in order to prevent queries actually being executed on a database ([`14c3bfd`](https://github.com/robinvandernoord/pydal2sql-core/commit/14c3bfd94b9953758f0c876e33c76be0fedf3102))
* Allow different output format (edwh-migrate) + output file ([`d2b214f`](https://github.com/robinvandernoord/pydal2sql-core/commit/d2b214f6fbde1970c24dab58c74328ee014efec7))
* Expose core_ and handle_cli methods from the top level of the library ([`6f41d47`](https://github.com/robinvandernoord/pydal2sql-core/commit/6f41d47a0fe3e267d374211eb3591782424a73f2))
* Move core create and alter functionality to this library ([`3f3a260`](https://github.com/robinvandernoord/pydal2sql-core/commit/3f3a260f89bc9c57d83e529fef7920a9faa59349))

### Fix

* Make all checks pass, including pytest 100% cov ([`d0bea7e`](https://github.com/robinvandernoord/pydal2sql-core/commit/d0bea7eadf14c22375682070806001f8a125596d))
* **edwh-migrate:** Multiple migrations are now split up into multiple migrate functions ([`c6839a5`](https://github.com/robinvandernoord/pydal2sql-core/commit/c6839a53f4597baa25703ada537f56ddadc3fd53))
* After trying `create` on alter fail, suppress exceptions and return False if it fails ([`a2d68c5`](https://github.com/robinvandernoord/pydal2sql-core/commit/a2d68c57e3181d4d22efa2e24d8ebf9dc2eccd24))
* Use proper dialect of the selected db type instead of plain SQL ([`76835a7`](https://github.com/robinvandernoord/pydal2sql-core/commit/76835a71cec931b59d121397fc73d99d3395089d))
* Support TypeDAL in addition to pydal ([`b0cbc11`](https://github.com/robinvandernoord/pydal2sql-core/commit/b0cbc117da165bf68b40df9af2eb436d741cc59b))

### Documentation

* Added todo ([`e18091e`](https://github.com/robinvandernoord/pydal2sql-core/commit/e18091ed844e121cbe7b46f94c26174785549a03))

## v0.1.1 (2023-07-31)
### Fix
* Replaced reference to pydal2sql to pydal2sql_core ([`45cd339`](https://github.com/robinvandernoord/pydal2sql-core/commit/45cd339b56c32a928a4b0ac5eb7746c7a905be71))

## v0.1.0 (2023-07-31)

### Feature

* Split pydal2sql core functionality from main (cli) package. ([`ae70d4d`](https://github.com/robinvandernoord/pydal2sql-core/commit/ae70d4d1f755f09c6db80c42c1806984c9a7ad25))

### Fix

* --function should now also work for ALTER (in addition to CREATE) ([`02cc8da`](https://github.com/robinvandernoord/pydal2sql-core/commit/02cc8dafc002db10e1e05a55a6e9664c59d0aac1))
* Moved magic to `witchery` package and WIP on more pytests ([`071fc0d`](https://github.com/robinvandernoord/pydal2sql-core/commit/071fc0d10039cec9fd777880c611f3b8ad12f027))

### Documentation

* Updated readme ([`170ad53`](https://github.com/robinvandernoord/pydal2sql-core/commit/170ad53d66f521263dca7715f12000bb3b458e92))
