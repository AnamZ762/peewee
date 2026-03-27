import json
try:
    import mysql.connector as mysql_connector
except ImportError:
    mysql_connector = None
try:
    import mariadb
except ImportError:
    mariadb = None
from peewee import ImproperlyConfigured
from peewee import Insert
from peewee import MySQLDatabase
from peewee import Node
from peewee import NodeList
from peewee import SQL
from peewee import TextField
from peewee import fn
from playhouse.pool import _PooledMySQLDatabase

class MySQLConnectorDatabase(MySQLDatabase):

    def _connect(self):
        pass

    def cursor(self, named_cursor=None):
        pass

    def get_binary_type(self):
        pass

class PooledMySQLConnectorDatabase(_PooledMySQLDatabase, MySQLConnectorDatabase):
    pass

class MariaDBConnectorDatabase(MySQLDatabase):

    def _connect(self):
        pass

    def cursor(self, named_cursor=None):
        pass

    def _set_server_version(self, conn):
        pass

    def last_insert_id(self, cursor, query_type=None):
        pass

    def get_binary_type(self):
        pass

class PooledMariaDBConnectorDatabase(_PooledMySQLDatabase, MariaDBConnectorDatabase):
    pass

class JSONField(TextField):
    field_type = 'JSON'

    def __init__(self, json_dumps=None, json_loads=None, **kwargs):
        self._json_dumps = json_dumps or json.dumps
        self._json_loads = json_loads or json.loads
        super(JSONField, self).__init__(**kwargs)

    def python_value(self, value):
        pass

    def db_value(self, value):
        pass

    def extract(self, path):
        pass

def Match(columns, expr, modifier=None):
    pass