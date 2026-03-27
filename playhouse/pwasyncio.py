import asyncio
import collections
import contextvars
import json
import logging
from greenlet import greenlet, getcurrent
from peewee import *
from peewee import _atomic, _savepoint, _transaction
from peewee import __exception_wrapper__
from peewee import Node
from peewee import Psycopg3Adapter
from playhouse.postgres_ext import Json
try:
    import aiosqlite
except ImportError:
    aiosqlite = None
try:
    import asyncpg
except ImportError:
    asyncpg = None
try:
    import aiomysql
except ImportError:
    aiomysql = None
logger = logging.getLogger(__name__)

class MissingGreenletBridge(RuntimeError):
    pass

async def greenlet_spawn(fn, *args, **kwargs):
    pass

def await_(awaitable):
    pass

class _State(object):
    __slots__ = ('conn', 'closed', 'transactions', '_task_id')

    def __init__(self):
        self._task_id = None
        self.reset()

    def reset(self):
        pass

class _ConnectionState(object):

    def __init__(self):
        self._cv = contextvars.ContextVar('pwasyncio_state')
        self._states = {}
        self._orphaned_conns = []

    def _current(self):
        pass

    def _on_task_done(self, task):
        pass

    @property
    def conn(self):
        pass

    @property
    def closed(self):
        pass

    @property
    def transactions(self):
        pass

    def reset(self):
        pass

    def set_connection(self, conn):
        pass

class _async_transaction_helper(object):

    async def __aenter__(self):
        return await self.db.run(self.__enter__)

    async def __aexit__(self, exc_typ, exc, tb):
        return await self.db.run(self.__exit__, exc_typ, exc, tb)

    async def acommit(self):
        pass

    async def arollback(self):
        pass

class async_atomic(_async_transaction_helper, _atomic):
    pass

class async_transaction(_async_transaction_helper, _transaction):
    pass

class async_savepoint(_async_transaction_helper, _savepoint):
    pass

class AsyncDatabaseMixin(object):

    def __init__(self, database, **kwargs):
        self._pool_size = kwargs.pop('pool_size', 10)
        self._pool_min_size = kwargs.pop('pool_min_size', 1)
        self._acquire_timeout = kwargs.pop('acquire_timeout', 10)
        super(AsyncDatabaseMixin, self).__init__(database, **kwargs)
        self._state = _ConnectionState()
        self._pool = None
        self._pool_lock = asyncio.Lock()
        self._closing = False

    def execute_sql(self, sql, params=None):
        pass

    async def aexecute_sql(self, sql, params=None):
        pass

    def connect(self):
        pass

    async def aconnect(self):
        pass

    def close(self):
        pass

    async def aclose(self):
        pass

    async def _acquire_conn_async(self):
        pass

    async def _create_pool_async(self):
        pass

    async def _pool_acquire(self):
        pass

    async def _pool_release(self, conn):
        pass

    async def close_pool(self):
        pass

    async def _pool_close(self):
        pass

    async def __aenter__(self):
        await self.run(self.connect)
        return self

    async def __aexit__(self, exc_typ, exc, tb):
        await self.run(self.close)

    def atomic(self):
        pass

    def transaction(self):
        pass

    def savepoint(self):
        pass

    async def acreate_tables(self, *args, **kwargs):
        pass

    async def adrop_tables(self, *args, **kwargs):
        pass

    async def aexecute(self, query):
        pass

    async def get(self, query):
        pass

    async def list(self, query):
        pass

    async def scalar(self, query):
        pass

    async def count(self, query):
        pass

    async def exists(self, query):
        pass

    async def aprefetch(self, query, *subqueries):
        pass

    async def iterate(self, query, buffer_size=None):
        pass

    async def run(self, fn, *args, **kwargs):
        pass

    def is_closed(self):
        pass

class CursorAdapter(object):
    DEFAULT_BUFFER_SIZE = 100

    def __init__(self, rows=None, lastrowid=None, rowcount=None, description=None, fetch_many=None, cleanup=None, buffer_size=None):
        self._rows = rows or []
        self._idx = 0
        self.lastrowid = lastrowid
        self.rowcount = rowcount if rowcount is not None else len(self._rows)
        self.description = description or []
        self._fetch_many = fetch_many
        self._cleanup = cleanup
        self._buffer_size = buffer_size or self.DEFAULT_BUFFER_SIZE
        self._buffer = collections.deque()
        self._exhausted = False

    def fetchone(self):
        pass

    def _lazy_fetchone(self):
        pass

    def fetchall(self):
        pass

    def __iter__(self):
        if self._fetch_many is not None:
            return _lazy_cursor_iter(self)
        return iter(self._rows)

    def close(self):
        pass

    async def aclose(self):
        pass

def _lazy_cursor_iter(cursor):
    pass

class DummyCursor(object):

    def __init__(self, conn):
        self.conn = conn

    def execute(self, sql, params=None):
        pass

    async def _async_execute(self, sql, params):
        pass

class AsyncConnectionWrapper(object):

    def __init__(self, conn):
        self.conn = conn
        self._lock = asyncio.Lock()

    async def execute(self, sql, params=None):
        pass

    async def _execute(self, sql, params):
        pass

    def cursor(self):
        pass

    async def execute_iter(self, sql, params=None):
        pass

    async def close(self):
        pass

class AsyncSqlitePool(object):

    def __init__(self, database, pool_size=5, on_connect=None, **connect_params):
        self._database = database
        self._pool_size = pool_size
        self._on_connect = on_connect
        self._connect_params = connect_params
        self._queue = asyncio.Queue(maxsize=pool_size)
        self._all_connections = []
        self._closed = False

    async def initialize(self):
        pass

    async def _create_connection(self):
        pass

    async def acquire(self, timeout=None):
        pass

    def _conn_is_valid(self, conn):
        pass

    async def release(self, conn):
        pass

    async def close(self):
        pass

class AsyncSqliteConnection(AsyncConnectionWrapper):

    async def _execute(self, sql, params=None):
        pass

    async def execute_iter(self, sql, params=None):
        pass

class AsyncSqliteDatabase(AsyncDatabaseMixin, SqliteDatabase):

    async def _create_pool_async(self):
        pass

    async def _add_conn_hooks(self, conn):
        pass

    async def _set_pragmas(self, conn):
        pass

    async def _load_functions(self, conn):
        pass

    async def _pool_acquire(self):
        pass

    async def _pool_release(self, conn):
        pass

    async def _pool_close(self):
        pass

class AsyncMySQLConnection(AsyncConnectionWrapper):

    async def _execute(self, sql, params=None):
        pass

    async def execute_iter(self, sql, params=None):
        pass

class AsyncMySQLDatabase(AsyncDatabaseMixin, MySQLDatabase):

    async def _create_pool_async(self):
        pass

    async def _pool_acquire(self):
        pass

    async def _pool_release(self, conn):
        pass

    async def _pool_close(self):
        pass

class AsyncPostgresqlConnection(AsyncConnectionWrapper):

    async def _execute(self, sql, params=None):
        pass

    async def execute_iter(self, sql, params=None):
        pass

    @staticmethod
    def _translate_placeholders(sql):
        pass

class AsyncPgAdapter(Psycopg3Adapter):

    def __init__(self):
        super(AsyncPgAdapter, self).__init__()
        self.json_type = Json
        self.jsonb_type = Json

class AsyncPgAtomic(object):

    def __init__(self, db, *args, **kwargs):
        self.db = db
        self._begin_args = (args, kwargs)

    def __enter__(self):
        await_(self._abegin())
        self.db._state.transactions.append(self)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.db._state.transactions.pop()
        if exc_type:
            self.rollback(False)
        else:
            try:
                self.commit(False)
            except:
                self.rollback(False)
                raise

    def commit(self, begin=True):
        pass

    def rollback(self, begin=True):
        pass

    async def _abegin(self):
        pass

    async def acommit(self, begin=True):
        pass

    async def arollback(self, begin=True):
        pass

    async def __aenter__(self):
        await self._abegin()
        self.db._state.transactions.append(self)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        self.db._state.transactions.pop()
        if exc_type:
            await self.arollback(False)
        else:
            try:
                await self.acommit(False)
            except:
                await self.arollback(False)
                raise

class AsyncPostgresqlDatabase(AsyncDatabaseMixin, PostgresqlDatabase):
    psycopg2_adapter = psycopg3_adapter = AsyncPgAdapter

    async def register_adapters(self, conn):
        pass

    async def _create_pool_async(self):
        pass

    async def _pool_acquire(self):
        pass

    async def _pool_release(self, conn):
        pass

    async def _pool_close(self):
        pass

    def atomic(self, *args, **kwargs):
        pass

    def transaction(self, *args, **kwargs):
        pass

    def savepoint(self, *args, **kwargs):
        pass