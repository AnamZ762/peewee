import functools
import re
import sys
from peewee import *
from peewee import _atomic
from peewee import _manual
from peewee import ColumnMetadata
from peewee import EnclosedNodeList
from peewee import Entity
from peewee import ForeignKeyMetadata
from peewee import IndexMetadata
from peewee import NodeList
from playhouse.pool import _PooledPostgresqlDatabase
try:
    from playhouse.postgres_ext import ArrayField
    from playhouse.postgres_ext import BinaryJSONField
    from playhouse.postgres_ext import IntervalField
    JSONField = BinaryJSONField
except ImportError:
    ArrayField = BinaryJSONField = IntervalField = JSONField = None
NESTED_TX_MIN_VERSION = 200100
TXN_ERR_MSG = 'CockroachDB does not support nested transactions. You may alternatively use the @transaction context-manager/decorator, which only wraps the outer-most block in transactional logic. To run a transaction with automatic retries, use the run_transaction() helper.'

class ExceededMaxAttempts(OperationalError):
    pass

class UUIDKeyField(UUIDField):
    auto_increment = True

    def __init__(self, *args, **kwargs):
        if kwargs.get('constraints'):
            raise ValueError('%s cannot specify constraints.' % type(self))
        kwargs['constraints'] = [SQL('DEFAULT gen_random_uuid()')]
        kwargs.setdefault('primary_key', True)
        super(UUIDKeyField, self).__init__(*args, **kwargs)

class RowIDField(AutoField):
    field_type = 'INT'

    def __init__(self, *args, **kwargs):
        if kwargs.get('constraints'):
            raise ValueError('%s cannot specify constraints.' % type(self))
        kwargs['constraints'] = [SQL('DEFAULT unique_rowid()')]
        super(RowIDField, self).__init__(*args, **kwargs)

class CockroachDatabase(PostgresqlDatabase):
    field_types = PostgresqlDatabase.field_types.copy()
    field_types.update({'BLOB': 'BYTES'})
    release_after_rollback = True

    def __init__(self, database, *args, **kwargs):
        if 'dsn' not in kwargs and (database and (not database.startswith('postgresql://'))):
            kwargs.setdefault('user', 'root')
            kwargs.setdefault('port', 26257)
        super(CockroachDatabase, self).__init__(database, *args, **kwargs)

    def _set_server_version(self, conn):
        pass

    def _get_pk_constraint(self, table, schema=None):
        pass

    def get_indexes(self, table, schema=None):
        pass

    def conflict_statement(self, on_conflict, query):
        pass

    def conflict_update(self, oc, query):
        pass

    def extract_date(self, date_part, date_field):
        pass

    def from_timestamp(self, date_field):
        pass

    def begin(self, system_time=None, priority=None):
        pass

    def atomic(self, system_time=None, priority=None):
        pass

    def savepoint(self):
        pass

    def retry_transaction(self, max_attempts=None, system_time=None, priority=None):
        pass

    def run_transaction(self, cb, max_attempts=None, system_time=None, priority=None):
        pass

class _crdb_atomic(_atomic):

    def __enter__(self):
        if self.db.transaction_depth() > 0:
            if not isinstance(self.db.top_transaction(), _manual):
                raise NotImplementedError(TXN_ERR_MSG)
        return super(_crdb_atomic, self).__enter__()

def run_transaction(db, callback, max_attempts=None, system_time=None, priority=None):
    """
    Run transactional SQL in a transaction with automatic retries.

    User-provided `callback`:
    * Must accept one parameter, the `db` instance representing the connection
      the transaction is running under.
    * Must not attempt to commit, rollback or otherwise manage transactions.
    * May be called more than once.
    * Should ideally only contain SQL operations.

    Additionally, the database must not have any open transaction at the time
    this function is called, as CRDB does not support nested transactions.
    """
    pass

class PooledCockroachDatabase(_PooledPostgresqlDatabase, CockroachDatabase):
    pass