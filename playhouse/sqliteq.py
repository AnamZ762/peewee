import logging
import weakref
from queue import Queue
from threading import local as thread_local
from threading import Event
from threading import Lock
from threading import Thread
try:
    import gevent
    from gevent import Greenlet as GThread
    from gevent.event import Event as GEvent
    from gevent.local import local as greenlet_local
    from gevent.queue import Queue as GQueue
except ImportError:
    GThread = GQueue = GEvent = None
from peewee import SqliteDatabase
logger = logging.getLogger('peewee.sqliteq')

class ResultTimeout(Exception):
    pass

class WriterPaused(Exception):
    pass

class ShutdownException(Exception):
    pass

class AsyncCursor(object):
    __slots__ = ('sql', 'params', 'timeout', '_event', '_cursor', '_exc', '_idx', '_rows', '_ready')

    def __init__(self, event, sql, params, timeout):
        self._event = event
        self.sql = sql
        self.params = params
        self.timeout = timeout
        self._cursor = self._exc = self._idx = self._rows = None
        self._ready = False

    def set_result(self, cursor, exc=None):
        pass

    def _wait(self, timeout=None):
        pass

    def __iter__(self):
        if not self._ready:
            self._wait()
        if self._exc is not None:
            raise self._exc
        return self

    def next(self):
        pass
    __next__ = next

    @property
    def lastrowid(self):
        pass

    @property
    def rowcount(self):
        pass

    @property
    def description(self):
        pass

    def close(self):
        pass

    def fetchall(self):
        pass

    def fetchone(self):
        pass
SHUTDOWN = StopIteration
QUERY = object()
PAUSE = object()
UNPAUSE = object()

class Writer(object):
    __slots__ = ('database', 'queue')

    def __init__(self, database, queue):
        self.database = database
        self.queue = queue

    def run(self):
        pass

    def wait_unpause(self):
        pass

    def loop(self, conn):
        pass

    def execute(self, obj):
        pass

class SqliteQueueDatabase(SqliteDatabase):
    WAL_MODE_ERROR_MESSAGE = 'SQLite must be configured to use the WAL journal mode when using this feature. WAL mode allows one or more readers to continue reading while another connection writes to the database.'

    def __init__(self, database, use_gevent=False, autostart=True, queue_max_size=None, results_timeout=None, *args, **kwargs):
        kwargs['check_same_thread'] = False
        self._qlock = Lock()
        pragmas = self._validate_journal_mode(kwargs.pop('pragmas', None))
        Parent = super(SqliteQueueDatabase, self)
        self._execute = Parent.execute_sql
        Parent.__init__(database, *args, pragmas=pragmas, **kwargs)
        self._autostart = autostart
        self._results_timeout = results_timeout
        self._is_stopped = True
        self._thread_helper = self.get_thread_impl(use_gevent)(queue_max_size)
        self._create_write_queue()
        if self._autostart:
            self.start()

    def get_thread_impl(self, use_gevent):
        pass

    def _validate_journal_mode(self, pragmas=None):
        pass

    def _create_write_queue(self):
        pass

    def queue_size(self):
        pass

    def execute_sql(self, sql, params=None, timeout=None):
        pass

    def start(self):
        pass

    def stop(self):
        pass

    def is_stopped(self):
        pass

    def pause(self):
        pass

    def unpause(self):
        pass

    def __unsupported__(self, *args, **kwargs):
        raise ValueError('This method is not supported by %r.' % type(self))
    atomic = transaction = savepoint = __unsupported__

class ThreadHelper(object):
    __slots__ = ('queue_max_size',)

    def __init__(self, queue_max_size=None):
        self.queue_max_size = queue_max_size

    def event(self):
        pass

    def queue(self, max_size=None):
        pass

    def thread(self, fn, *args, **kwargs):
        pass

class GreenletHelper(ThreadHelper):
    __slots__ = ()

    def event(self):
        pass

    def queue(self, max_size=None):
        pass

    def thread(self, fn, *args, **kwargs):
        pass