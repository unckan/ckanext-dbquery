import pytest
from ckan import model
from ckan.tests import factories


@pytest.fixture
def clean_db(reset_db, migrate_db_for):
    url = model.meta.engine.url
    if url.host == 'postgresql_uni' and url.database != 'ckan_dbquery_test':
        pytest.fail('Use ckan_dbquery_test for dbquery tests on postgresql_uni.', pytrace=False)
    reset_db()
    migrate_db_for('dbquery')


@pytest.fixture(autouse=True)
def load_standard_plugins(with_plugins):
    """ Use 'with_plugins' fixture in ALL tests """
    pass


@pytest.fixture
def normal_user():
    user = factories.UserWithToken()
    return user


@pytest.fixture
def sysadmin():
    user = factories.SysadminWithToken()
    return user


@pytest.fixture
def mock_executed_queries(sysadmin):
    from ckanext.dbquery.model import DBQueryExecuted

    queries = [
        DBQueryExecuted(query="SELECT * FROM package", user_id=sysadmin['id']),
        DBQueryExecuted(query="SELECT * FROM user", user_id=sysadmin['id']),
    ]
    for q in queries:
        q.save()

    return queries
