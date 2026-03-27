import logging
from pathlib import Path
from peewee import DecimalField
from peewee import ImproperlyConfigured
from peewee import OP
from peewee import SqliteDatabase
from peewee import __exception_wrapper__
from playhouse.pool import _PooledSqliteDatabase
from playhouse.sqlite_ext import RowIDField, DocIDField, AutoIncrementField, ISODateTimeField, JSONPath, JSONBPath, JSONField, JSONBField, SearchField, VirtualModel, FTSModel, FTS5Model
from playhouse.sqlite_udf import rank
try:
    import cysqlite
except ImportError as exc:
    raise ImportError('cysqlite is not installed')
logger = logging.getLogger('peewee')

def __status__(flag, return_highwater=False):

    def getter(self):
        result = cysqlite.status(flag)
        return result[1] if return_highwater else result
    return property(getter)

def __dbstatus__(flag, return_highwater=False, return_current=False):
    """
    Expose a sqlite3_dbstatus() call for a particular flag as a property of
    the Database instance. Unlike sqlite3_status(), the dbstatus properties
    pertain to the current connection.
    """

    def getter(self):
        if self._state.conn is None:
            raise ImproperlyConfigured('database connection not opened.')
        result = self._state.conn.status(flag)
        if return_current:
            return result[0]
        return result[1] if return_highwater else result
    return property(getter)

class TDecimalField(DecimalField):
    field_type = 'TEXT'

    def get_modifiers(self):
        pass

    def db_value(self, value):
        pass

class CySqliteDatabase(SqliteDatabase):

    def __init__(self, database, rank_functions=True, *args, **kwargs):
        super(CySqliteDatabase, self).__init__(database, *args, **kwargs)
        self._table_functions = []
        self._commit_hook = None
        self._rollback_hook = None
        self._update_hook = None
        self._authorizer = None
        self._trace = None
        self._progress = None
        if rank_functions:
            self.register_function(cysqlite.rank_bm25, 'fts_bm25')
            self.register_function(cysqlite.rank_lucene, 'fts_lucene')
            self.register_function(rank, 'fts_rank')

    def _connect(self):
        pass

    def _add_conn_hooks(self, conn):
        pass

    def _set_pragmas(self, conn):
        pass

    def _attach_databases(self, conn):
        pass

    def _load_aggregates(self, conn):
        pass

    def _load_collations(self, conn):
        pass

    def _load_functions(self, conn):
        pass

    def _load_window_functions(self, conn):
        pass

    def register_table_function(self, klass, name=None):
        pass

    def unregister_table_function(self, name):
        pass

    def table_function(self, name=None):
        pass

    def on_commit(self, fn):
        pass

    def on_rollback(self, fn):
        pass

    def on_update(self, fn):
        pass

    def authorizer(self, fn):
        pass

    def trace(self, fn, mask=2, expand_sql=True):
        pass

    def slow_query_log(self, threshold_ms=50, logger=None, level=logging.WARNING, expand_sql=True):
        pass

    def progress(self, fn, n=1):
        pass

    def begin(self, lock_type='deferred'):
        pass

    def commit(self):
        pass

    def rollback(self):
        pass

    @property
    def autocommit(self):
        pass

    def blob_open(self, table, column, rowid, read_only=False, dbname=None):
        pass

    def backup(self, destination, pages=None, name=None, progress=None, src_name=None):
        pass

    def backup_to_file(self, filename, pages=None, name=None, progress=None, src_name=None):
        pass
    memory_used = __status__(cysqlite.SQLITE_STATUS_MEMORY_USED)
    malloc_size = __status__(cysqlite.SQLITE_STATUS_MALLOC_SIZE, True)
    malloc_count = __status__(cysqlite.SQLITE_STATUS_MALLOC_COUNT)
    pagecache_used = __status__(cysqlite.SQLITE_STATUS_PAGECACHE_USED)
    pagecache_overflow = __status__(cysqlite.SQLITE_STATUS_PAGECACHE_OVERFLOW)
    pagecache_size = __status__(cysqlite.SQLITE_STATUS_PAGECACHE_SIZE, True)
    scratch_used = __status__(cysqlite.SQLITE_STATUS_SCRATCH_USED)
    scratch_overflow = __status__(cysqlite.SQLITE_STATUS_SCRATCH_OVERFLOW)
    scratch_size = __status__(cysqlite.SQLITE_STATUS_SCRATCH_SIZE, True)
    lookaside_used = __dbstatus__(cysqlite.SQLITE_DBSTATUS_LOOKASIDE_USED)
    lookaside_hit = __dbstatus__(cysqlite.SQLITE_DBSTATUS_LOOKASIDE_HIT, True)
    lookaside_miss = __dbstatus__(cysqlite.SQLITE_DBSTATUS_LOOKASIDE_MISS_SIZE, True)
    lookaside_miss_full = __dbstatus__(cysqlite.SQLITE_DBSTATUS_LOOKASIDE_MISS_FULL, True)
    cache_used = __dbstatus__(cysqlite.SQLITE_DBSTATUS_CACHE_USED, False, True)
    schema_used = __dbstatus__(cysqlite.SQLITE_DBSTATUS_SCHEMA_USED, False, True)
    statement_used = __dbstatus__(cysqlite.SQLITE_DBSTATUS_STMT_USED, False, True)
    cache_hit = __dbstatus__(cysqlite.SQLITE_DBSTATUS_CACHE_HIT, False, True)
    cache_miss = __dbstatus__(cysqlite.SQLITE_DBSTATUS_CACHE_MISS, False, True)
    cache_write = __dbstatus__(cysqlite.SQLITE_DBSTATUS_CACHE_WRITE, False, True)

class PooledCySqliteDatabase(_PooledSqliteDatabase, CySqliteDatabase):
    pass
OP.MATCH = 'MATCH'

def _sqlite_regexp(regex, value):
    pass