# Next release

- Add independent GitHub Actions workflows for CKAN 2.11 and 2.12.1, sharing test.ini.

- Support CKAN 2.12 / SQLAlchemy 2 with explicit query connections and transactions.
- Test commit, RETURNING results and rollback behavior.
- Use Bootstrap `btn-secondary` (CKAN 2.12 removed `btn-default`) and fix the admin nav icon.
- Fix the user filter of the query history page, which listed no users.

# 0.2.4 2026-11-09

 - Optional read-only database connection for queries (`ckanext.dbquery.sqlalchemy.url`) [#27](https://github.com/unckan/ckanext-dbquery/pull/27)

# 0.2.3 2025-06-15

 - Catch query errors [#23](https://github.com/unckan/ckanext-dbquery/pull/23)

# 0.2.2 2025-05-22

 - Fix the query page template

# 0.2.1 2025-05-21

 - Save executed queries (`dbquery_executed` model) [#8](https://github.com/unckan/ckanext-dbquery/pull/8)
 - Executed queries history views [#9](https://github.com/unckan/ckanext-dbquery/pull/9)
 - Add DBquery icon [#10](https://github.com/unckan/ckanext-dbquery/pull/10)
 - Add tests [#17](https://github.com/unckan/ckanext-dbquery/pull/17)
 - Load a previous query from the history [#18](https://github.com/unckan/ckanext-dbquery/pull/18)
 - Filters in the query history [#19](https://github.com/unckan/ckanext-dbquery/pull/19)
 - Fix ~stable release

# 0.2.0 2025-03-09

 - Basic query page template [#1](https://github.com/unckan/ckanext-dbquery/pull/1)
