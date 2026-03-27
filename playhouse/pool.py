import functools
import heapq
import logging
import threading
import time
from collections import namedtuple
from peewee import MySQLDatabase
from peewee import PostgresqlDatabase
from peewee import SqliteDatabase
logger = logging.getLogger('peewee.pool')

def make_int(val):
    pass

class MaxConnectionsExceeded(ValueError):
    pass
PoolConnection = namedtuple('PoolConnection', ('timestamp', 'connection', 'checked_out'))

class _sentinel(object):

    def __lt__(self, other):
        return True

def locked(fn):
    pass

class PooledDatabase(object):

    def __init__(self, database, max_connections=20, stale_timeout=None, timeout=None, **kwargs):
        self._max_connections = make_int(max_connections)
        self._stale_timeout = make_int(stale_timeout)
        self._wait_timeout = make_int(timeout)
        if self._wait_timeout == 0:
            self._wait_timeout = float('inf')
        self._pool_lock = threading.RLock()
        self._pool_available = threading.Condition(self._pool_lock)
        self._connections = []
        self._heap_counter = 0
        self._in_use = {}
        self.conn_key = id
        super(PooledDatabase, self).__init__(database, **kwargs)

    def init(self, database, max_connections=None, stale_timeout=None, timeout=None, **connect_kwargs):
        pass

    def connect(self, reuse_if_open=False):
        pass

    @locked
    def _connect(self):
        pass

    def _is_stale(self, timestamp):
        pass

    def _is_closed(self, conn):
        pass

    def _can_reuse(self, conn):
        pass

    def _close_raw(self, conn):
        pass

    @locked
    def _close(self, conn, close_conn=False):
        pass

    @locked
    def manual_close(self):
        """
        Close the underlying connection without returning it to the pool.
        """
        pass

    @locked
    def close_idle(self):
        pass

    @locked
    def close_stale(self, age=600):
        pass

    @locked
    def close_all(self):
        pass

class _PooledMySQLDatabase(PooledDatabase):

    def _is_closed(self, conn):
        pass

class PooledMySQLDatabase(_PooledMySQLDatabase, MySQLDatabase):
    pass

class _PooledPostgresqlDatabase(PooledDatabase):

    def _is_closed(self, conn):
        pass

    def _can_reuse(self, conn):
        pass

class PooledPostgresqlDatabase(_PooledPostgresqlDatabase, PostgresqlDatabase):
    pass

class _PooledSqliteDatabase(PooledDatabase):

    def _is_closed(self, conn):
        pass

class PooledSqliteDatabase(_PooledSqliteDatabase, SqliteDatabase):
    pass