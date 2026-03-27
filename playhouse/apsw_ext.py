"""
Peewee integration with APSW, "another python sqlite wrapper".

Project page: https://rogerbinns.github.io/apsw/

APSW is a really neat library that provides a thin wrapper on top of SQLite's
C interface.

Here are just a few reasons to use APSW, taken from the documentation:

* APSW gives all functionality of SQLite, including virtual tables, virtual
  file system, blob i/o, backups and file control.
* Connections can be shared across threads without any additional locking.
* Transactions are managed explicitly by your code.
* APSW can handle nested transactions.
* Unicode is handled correctly.
* APSW is faster.
"""
import apsw
from peewee import *
from peewee import __exception_wrapper__
from peewee import BooleanField as _BooleanField
from peewee import DateField as _DateField
from peewee import DateTimeField as _DateTimeField
from peewee import DecimalField as _DecimalField
from peewee import Insert
from peewee import TimeField as _TimeField
from peewee import logger

class APSWDatabase(SqliteDatabase):
    server_version = tuple((int(i) for i in apsw.sqlitelibversion().split('.')))

    def __init__(self, database, **kwargs):
        self._modules = {}
        super(APSWDatabase, self).__init__(database, **kwargs)

    def register_module(self, mod_name, mod_inst):
        pass

    def unregister_module(self, mod_name):
        pass

    def _connect(self):
        pass

    def _add_conn_hooks(self, conn):
        pass

    def _load_modules(self, conn):
        pass

    def _load_aggregates(self, conn):
        pass

    def _load_collations(self, conn):
        pass

    def _load_functions(self, conn):
        pass

    def _load_extensions(self, conn):
        pass

    def load_extension(self, extension):
        pass

    def last_insert_id(self, cursor, query_type=None):
        pass

    def rows_affected(self, cursor):
        pass

    def begin(self, lock_type='deferred'):
        pass

    def commit(self):
        pass

    def rollback(self):
        pass

def nh(s, v):
    pass

class BooleanField(_BooleanField):

    def db_value(self, v):
        pass

class DateField(_DateField):
    db_value = nh

class TimeField(_TimeField):
    db_value = nh

class DateTimeField(_DateTimeField):
    db_value = nh

class DecimalField(_DecimalField):
    db_value = nh