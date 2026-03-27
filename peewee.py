from bisect import bisect_left
from bisect import bisect_right
from collections.abc import Callable
from collections.abc import Mapping
from contextlib import contextmanager
from copy import deepcopy
from functools import reduce
from functools import wraps
from inspect import isclass
import calendar
import collections
import datetime
import decimal
import hashlib
import itertools
import logging
import operator
import re
import socket
import struct
import sys
import threading
import time
import uuid
import warnings
try:
    from pysqlite3 import dbapi2 as pysq3
except ImportError:
    pysq3 = None
try:
    import sqlite3
except ImportError:
    sqlite3 = pysq3
else:
    if pysq3 and pysq3.sqlite_version_info >= sqlite3.sqlite_version_info:
        sqlite3 = pysq3
try:
    from psycopg2cffi import compat
    compat.register()
except ImportError:
    pass
try:
    import psycopg2
    from psycopg2 import errors as pg_errors
    from psycopg2 import extensions as pg_extensions
    from psycopg2.extras import register_uuid as pg_register_uuid
    from psycopg2.extras import Json as Json_pg2
    pg_register_uuid()
except ImportError:
    psycopg2 = pg_errors = Json_pg2 = None
try:
    import psycopg
    from psycopg import errors as pg3_errors
    from psycopg.pq import TransactionStatus
    from psycopg.types.json import Json as Json_pg3
    from psycopg.types.json import Jsonb as Jsonb_pg3
except ImportError:
    psycopg = pg3_errors = Json_pg3 = Jsonb_pg3 = None
mysql_passwd = False
try:
    import pymysql as mysql
except ImportError:
    try:
        import MySQLdb as mysql
        mysql_passwd = True
    except ImportError:
        mysql = None
__version__ = '4.0.2'
__all__ = ['AnyField', 'AsIs', 'AutoField', 'BareField', 'BigAutoField', 'BigBitField', 'BigIntegerField', 'BinaryUUIDField', 'BitField', 'BlobField', 'BooleanField', 'Case', 'Cast', 'CharField', 'Check', 'chunked', 'Column', 'CompositeKey', 'Context', 'Database', 'DatabaseError', 'DatabaseProxy', 'DataError', 'DateField', 'DateTimeField', 'DecimalField', 'Default', 'DeferredForeignKey', 'DeferredThroughModel', 'DJANGO_MAP', 'DoesNotExist', 'DoubleField', 'DQ', 'EXCLUDED', 'Field', 'FixedCharField', 'FloatField', 'fn', 'ForeignKeyField', 'IdentityField', 'ImproperlyConfigured', 'Index', 'IntegerField', 'IntegrityError', 'InterfaceError', 'InternalError', 'IPField', 'JOIN', 'ManyToManyField', 'Model', 'ModelIndex', 'MySQLDatabase', 'NotSupportedError', 'OP', 'OperationalError', 'PostgresqlDatabase', 'PrimaryKeyField', 'prefetch', 'PREFETCH_TYPE', 'ProgrammingError', 'Proxy', 'QualifiedNames', 'SchemaManager', 'SmallIntegerField', 'Select', 'SQL', 'SqliteDatabase', 'Table', 'TextField', 'TimeField', 'TimestampField', 'Tuple', 'UUIDField', 'Value', 'ValuesList', 'Window']
logger = logging.getLogger('peewee')
logger.addHandler(logging.NullHandler())
callable_ = lambda c: isinstance(c, Callable)
multi_types = (list, tuple, frozenset, set, range)

def reraise(tp, value, tb=None):
    pass
if sys.version_info < (3, 12):
    utcfromtimestamp = datetime.datetime.utcfromtimestamp
    utcnow = datetime.datetime.utcnow
else:

    def utcfromtimestamp(ts):
        pass

    def utcnow():
        pass
if sqlite3:
    sqlite3.register_adapter(decimal.Decimal, str)
    sqlite3.register_adapter(datetime.date, str)
    sqlite3.register_adapter(datetime.time, str)
    if sys.version_info >= (3, 12):

        def datetime_adapter(d):
            pass

        def convert_date(d):
            pass

        def convert_timestamp(t):
            pass
        sqlite3.register_adapter(datetime.datetime, datetime_adapter)
        sqlite3.register_converter('date', convert_date)
        sqlite3.register_converter('timestamp', convert_timestamp)
    __sqlite_version__ = sqlite3.sqlite_version_info
else:
    __sqlite_version__ = (0, 0, 0)
__date_parts__ = set(('year', 'month', 'day', 'hour', 'minute', 'second'))
__sqlite_datetime_formats__ = ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M:%S.%f', '%Y-%m-%d', '%H:%M:%S', '%H:%M:%S.%f', '%H:%M')
__sqlite_date_trunc__ = {'year': '%Y-01-01 00:00:00', 'month': '%Y-%m-01 00:00:00', 'day': '%Y-%m-%d 00:00:00', 'hour': '%Y-%m-%d %H:00:00', 'minute': '%Y-%m-%d %H:%M:00', 'second': '%Y-%m-%d %H:%M:%S'}
__mysql_date_trunc__ = __sqlite_date_trunc__.copy()
__mysql_date_trunc__['minute'] = '%Y-%m-%d %H:%i:00'
__mysql_date_trunc__['second'] = '%Y-%m-%d %H:%i:%S'

def _sqlite_date_part(lookup_type, datetime_string):
    pass

def _sqlite_date_trunc(lookup_type, datetime_string):
    pass

def _sqlite_regexp(regex, value):
    pass

def __deprecated__(s):
    warnings.warn(s, DeprecationWarning)

class attrdict(dict):

    def __getattr__(self, attr):
        try:
            return self[attr]
        except KeyError:
            raise AttributeError(attr)

    def __setattr__(self, attr, value):
        self[attr] = value

    def __iadd__(self, rhs):
        self.update(rhs)
        return self

    def __add__(self, rhs):
        d = attrdict(self)
        d.update(rhs)
        return d
SENTINEL = object()
OP = attrdict(AND='AND', OR='OR', ADD='+', SUB='-', MUL='*', DIV='/', BIN_AND='&', BIN_OR='|', XOR='#', MOD='%', EQ='=', LT='<', LTE='<=', GT='>', GTE='>=', NE='!=', IN='IN', NOT_IN='NOT IN', IS='IS', IS_NOT='IS NOT', LIKE='LIKE', ILIKE='ILIKE', BETWEEN='BETWEEN', REGEXP='REGEXP', IREGEXP='IREGEXP', CONCAT='||', BITWISE_NEGATION='~')
DJANGO_MAP = attrdict({'eq': operator.eq, 'lt': operator.lt, 'lte': operator.le, 'gt': operator.gt, 'gte': operator.ge, 'ne': operator.ne, 'in': operator.lshift, 'is': lambda l, r: Expression(l, OP.IS, r), 'is_not': lambda l, r: Expression(l, OP.IS_NOT, r), 'like': lambda l, r: Expression(l, OP.LIKE, r), 'ilike': lambda l, r: Expression(l, OP.ILIKE, r), 'regexp': lambda l, r: Expression(l, OP.REGEXP, r)})
FIELD = attrdict(AUTO='INTEGER', BIGAUTO='BIGINT', BIGINT='BIGINT', BLOB='BLOB', BOOL='SMALLINT', CHAR='CHAR', DATE='DATE', DATETIME='DATETIME', DECIMAL='DECIMAL', DEFAULT='', DOUBLE='REAL', FLOAT='REAL', INT='INTEGER', SMALLINT='SMALLINT', TEXT='TEXT', TIME='TIME', UUID='TEXT', UUIDB='BLOB', VARCHAR='VARCHAR')
JOIN = attrdict(INNER='INNER JOIN', LEFT_OUTER='LEFT OUTER JOIN', RIGHT_OUTER='RIGHT OUTER JOIN', FULL='FULL JOIN', FULL_OUTER='FULL OUTER JOIN', CROSS='CROSS JOIN', NATURAL='NATURAL JOIN', LATERAL='LATERAL', LEFT_LATERAL='LEFT JOIN LATERAL')
ROW = attrdict(TUPLE=1, DICT=2, NAMED_TUPLE=3, CONSTRUCTOR=4, MODEL=5)
PREFETCH_TYPE = attrdict(WHERE=1, JOIN=2)
SCOPE_NORMAL = 1
SCOPE_SOURCE = 2
SCOPE_VALUES = 4
SCOPE_CTE = 8
SCOPE_COLUMN = 16
CSQ_PARENTHESES_NEVER = 0
CSQ_PARENTHESES_ALWAYS = 1
CSQ_PARENTHESES_UNNESTED = 2
SNAKE_CASE_STEP1 = re.compile('(.)_*([A-Z][a-z]+)')
SNAKE_CASE_STEP2 = re.compile('([a-z0-9])_*([A-Z])')
MODEL_BASE = '_metaclass_helper_'

def with_metaclass(meta, base=object):
    pass

def merge_dict(source, overrides):
    pass

def quote(path, quote_chars):
    pass
is_model = lambda o: isclass(o) and issubclass(o, Model)

def ensure_tuple(value):
    pass

def ensure_entity(value):
    pass

def make_snake_case(s):
    pass

def chunked(it, n):
    pass

class _callable_context_manager(object):

    def __call__(self, fn):

        @wraps(fn)
        def inner(*args, **kwargs):
            with self:
                return fn(*args, **kwargs)
        return inner

class Proxy(object):
    """
    Create a proxy or placeholder for another object.
    """
    __slots__ = ('obj', '_callbacks')

    def __init__(self):
        self._callbacks = []
        self.initialize(None)

    def initialize(self, obj):
        pass

    def attach_callback(self, callback):
        pass

    def passthrough(method):
        pass
    __enter__ = passthrough('__enter__')
    __exit__ = passthrough('__exit__')

    def __getattr__(self, attr):
        if self.obj is None:
            raise AttributeError('Cannot use uninitialized Proxy.')
        return getattr(self.obj, attr)

    def __setattr__(self, attr, value):
        if attr not in self.__slots__:
            raise AttributeError('Cannot set attribute on proxy.')
        return super(Proxy, self).__setattr__(attr, value)

class DatabaseProxy(Proxy):
    """
    Proxy implementation specifically for proxying `Database` objects.
    """
    __slots__ = ('obj', '_callbacks', '_Model')

    def connection_context(self):
        pass

    def atomic(self, *args, **kwargs):
        pass

    def manual_commit(self):
        pass

    def transaction(self, *args, **kwargs):
        pass

    def savepoint(self):
        pass

    @property
    def Model(self):
        pass

class ModelDescriptor(object):
    pass

class AliasManager(object):
    __slots__ = ('_counter', '_current_index', '_mapping')

    def __init__(self):
        self._counter = 0
        self._current_index = 0
        self._mapping = []
        self.push()

    @property
    def mapping(self):
        pass

    def add(self, source):
        pass

    def get(self, source, any_depth=False):
        pass

    def __getitem__(self, source):
        return self.get(source)

    def __setitem__(self, source, alias):
        self.mapping[source] = alias

    def push(self):
        pass

    def pop(self):
        pass

class State(collections.namedtuple('_State', ('scope', 'parentheses', 'settings'))):

    def __new__(cls, scope=SCOPE_NORMAL, parentheses=False, **kwargs):
        return super(State, cls).__new__(cls, scope, parentheses, kwargs)

    def __call__(self, scope=None, parentheses=None, **kwargs):
        scope = self.scope if scope is None else scope
        if kwargs and self.settings:
            settings = self.settings.copy()
            settings.update(kwargs)
        elif kwargs:
            settings = kwargs
        else:
            settings = self.settings
        return State(scope, parentheses, **settings)

    def __getattr__(self, attr_name):
        return self.settings.get(attr_name)

def __scope_context__(scope):

    @contextmanager
    def inner(self, **kwargs):
        with self(scope=scope, **kwargs):
            yield self
    return inner

class Context(object):
    __slots__ = ('stack', '_sql', '_values', 'alias_manager', 'state')

    def __init__(self, **settings):
        self.stack = []
        self._sql = []
        self._values = []
        self.alias_manager = AliasManager()
        self.state = State(**settings)

    def as_new(self):
        pass

    def column_sort_key(self, item):
        pass

    @property
    def scope(self):
        pass

    @property
    def parentheses(self):
        pass

    @property
    def subquery(self):
        pass

    def __call__(self, **overrides):
        if overrides and overrides.get('scope') == self.scope:
            del overrides['scope']
        self.stack.append(self.state)
        self.state = self.state(**overrides)
        return self
    scope_normal = __scope_context__(SCOPE_NORMAL)
    scope_source = __scope_context__(SCOPE_SOURCE)
    scope_values = __scope_context__(SCOPE_VALUES)
    scope_cte = __scope_context__(SCOPE_CTE)
    scope_column = __scope_context__(SCOPE_COLUMN)

    def __enter__(self):
        if self.parentheses:
            self.literal('(')
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.parentheses:
            self.literal(')')
        self.state = self.stack.pop()

    @contextmanager
    def push_alias(self):
        pass

    def sql(self, obj):
        pass

    def literal(self, keyword):
        pass

    def value(self, value, converter=None, add_param=True):
        pass

    def __sql__(self, ctx):
        ctx._sql.extend(self._sql)
        ctx._values.extend(self._values)
        return ctx

    def parse(self, node):
        pass

    def query(self):
        pass

def query_to_string(query):
    pass

def _query_val_transform(v):
    pass

class Node(object):
    _coerce = True
    __isabstractmethod__ = False

    def clone(self):
        pass

    def __sql__(self, ctx):
        raise NotImplementedError

    @staticmethod
    def copy(method):
        pass

    def coerce(self, _coerce=True):
        pass

    def is_alias(self):
        pass

    def unwrap(self):
        pass

class ColumnFactory(object):
    __slots__ = ('node',)

    def __init__(self, node):
        self.node = node

    def __getattr__(self, attr):
        return Column(self.node, attr)
    __getitem__ = __getattr__

class _DynamicColumn(object):
    __slots__ = ()

    def __get__(self, instance, instance_type=None):
        if instance is not None:
            return ColumnFactory(instance)
        return self

class _ExplicitColumn(object):
    __slots__ = ()

    def __get__(self, instance, instance_type=None):
        if instance is not None:
            raise AttributeError('%s specifies columns explicitly, and does not support dynamic column lookups.' % instance)
        return self

class Star(Node):

    def __init__(self, source):
        self.source = source

    def __sql__(self, ctx):
        return ctx.sql(QualifiedNames(self.source)).literal('.*')

class Source(Node):
    c = _DynamicColumn()

    def __init__(self, alias=None):
        super(Source, self).__init__()
        self._alias = alias

    @Node.copy
    def alias(self, name):
        pass

    def select(self, *columns):
        pass

    @property
    def __star__(self):
        return Star(self)

    def join(self, dest, join_type=JOIN.INNER, on=None):
        pass

    def left_outer_join(self, dest, on=None):
        pass

    def cte(self, name, recursive=False, columns=None, materialized=None):
        pass

    def get_sort_key(self, ctx):
        pass

    def apply_alias(self, ctx):
        pass

    def apply_column(self, ctx):
        pass

class _HashableSource(object):

    def __init__(self, *args, **kwargs):
        super(_HashableSource, self).__init__(*args, **kwargs)
        self._update_hash()

    @Node.copy
    def alias(self, name):
        pass

    def _update_hash(self):
        pass

    def _get_hash(self):
        pass

    def __hash__(self):
        return self._hash

    def __eq__(self, other):
        if isinstance(other, _HashableSource):
            return self._hash == other._hash
        return Expression(self, OP.EQ, other)

    def __ne__(self, other):
        if isinstance(other, _HashableSource):
            return self._hash != other._hash
        return Expression(self, OP.NE, other)

    def _e(op):
        pass
    __lt__ = _e(OP.LT)
    __le__ = _e(OP.LTE)
    __gt__ = _e(OP.GT)
    __ge__ = _e(OP.GTE)

def __bind_database__(meth):

    @wraps(meth)
    def inner(self, *args, **kwargs):
        result = meth(self, *args, **kwargs)
        if self._database:
            return result.bind(self._database)
        return result
    return inner

def __join__(join_type=JOIN.INNER, inverted=False):

    def method(self, other):
        if inverted:
            self, other = (other, self)
        return Join(self, other, join_type=join_type)
    return method

class BaseTable(Source):
    __and__ = __join__(JOIN.INNER)
    __add__ = __join__(JOIN.LEFT_OUTER)
    __sub__ = __join__(JOIN.RIGHT_OUTER)
    __or__ = __join__(JOIN.FULL_OUTER)
    __mul__ = __join__(JOIN.CROSS)
    __rand__ = __join__(JOIN.INNER, inverted=True)
    __radd__ = __join__(JOIN.LEFT_OUTER, inverted=True)
    __rsub__ = __join__(JOIN.RIGHT_OUTER, inverted=True)
    __ror__ = __join__(JOIN.FULL_OUTER, inverted=True)
    __rmul__ = __join__(JOIN.CROSS, inverted=True)

class _BoundTableContext(object):

    def __init__(self, table, database):
        self.table = table
        self.database = database

    def __call__(self, fn):

        @wraps(fn)
        def inner(*args, **kwargs):
            with _BoundTableContext(self.table, self.database):
                return fn(*args, **kwargs)
        return inner

    def __enter__(self):
        self._orig_database = self.table._database
        self.table.bind(self.database)
        if self.table._model is not None:
            self.table._model.bind(self.database)
        return self.table

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.table.bind(self._orig_database)
        if self.table._model is not None:
            self.table._model.bind(self._orig_database)

class Table(_HashableSource, BaseTable):

    def __init__(self, name, columns=None, primary_key=None, schema=None, alias=None, _model=None, _database=None):
        self.__name__ = name
        self._columns = columns
        self._primary_key = primary_key
        self._schema = schema
        self._path = (schema, name) if schema else (name,)
        self._model = _model
        self._database = _database
        super(Table, self).__init__(alias=alias)
        if columns is not None:
            self.c = _ExplicitColumn()
            for column in columns:
                setattr(self, column, Column(self, column))
        if primary_key:
            col_src = self if self._columns else self.c
            self.primary_key = getattr(col_src, primary_key)
        else:
            self.primary_key = None

    def clone(self):
        pass

    def bind(self, database=None):
        pass

    def bind_ctx(self, database=None):
        pass

    def _get_hash(self):
        pass

    @__bind_database__
    def select(self, *columns):
        pass

    @__bind_database__
    def insert(self, insert=None, columns=None, **kwargs):
        pass

    @__bind_database__
    def replace(self, insert=None, columns=None, **kwargs):
        pass

    @__bind_database__
    def update(self, update=None, **kwargs):
        pass

    @__bind_database__
    def delete(self):
        pass

    def __sql__(self, ctx):
        if ctx.scope == SCOPE_VALUES:
            return ctx.sql(Entity(*self._path))
        if self._alias:
            ctx.alias_manager[self] = self._alias
        if ctx.scope == SCOPE_SOURCE:
            return self.apply_alias(ctx.sql(Entity(*self._path)))
        else:
            return self.apply_column(ctx)

class Join(BaseTable):

    def __init__(self, lhs, rhs, join_type=JOIN.INNER, on=None, alias=None):
        super(Join, self).__init__(alias=alias)
        self.lhs = lhs
        self.rhs = rhs
        self.join_type = join_type
        self._on = on

    def on(self, predicate):
        pass

    def __sql__(self, ctx):
        ctx.sql(self.lhs).literal(' %s ' % self.join_type).sql(self.rhs)
        if self._on is not None:
            ctx.literal(' ON ').sql(self._on)
        return ctx

class ValuesList(_HashableSource, BaseTable):

    def __init__(self, values, columns=None, alias=None):
        self._values = values
        self._columns = columns
        super(ValuesList, self).__init__(alias=alias)

    def _get_hash(self):
        pass

    @Node.copy
    def columns(self, *names):
        pass

    def __sql__(self, ctx):
        if self._alias:
            ctx.alias_manager[self] = self._alias
        if ctx.scope == SCOPE_SOURCE or ctx.scope == SCOPE_NORMAL:
            with ctx(parentheses=not ctx.parentheses):
                ctx = ctx.literal('VALUES ').sql(CommaNodeList([EnclosedNodeList(row) for row in self._values]))
            if ctx.scope == SCOPE_SOURCE:
                ctx.literal(' AS ').sql(Entity(ctx.alias_manager[self]))
                if self._columns:
                    entities = [Entity(c) for c in self._columns]
                    ctx.sql(EnclosedNodeList(entities))
        else:
            ctx.sql(Entity(ctx.alias_manager[self]))
        return ctx

class CTE(_HashableSource, Source):

    def __init__(self, name, query, recursive=False, columns=None, materialized=None):
        self._alias = name
        self._query = query
        self._recursive = recursive
        self._materialized = materialized
        if columns is not None:
            columns = [Entity(c) if isinstance(c, str) else c for c in columns]
        self._columns = columns
        query._cte_list = ()
        super(CTE, self).__init__(alias=name)

    def select_from(self, *columns):
        pass

    def _get_hash(self):
        pass

    def union_all(self, rhs):
        pass
    __add__ = union_all

    def union(self, rhs):
        pass
    __or__ = union

    def __sql__(self, ctx):
        if ctx.scope != SCOPE_CTE:
            return ctx.sql(Entity(self._alias))
        with ctx.push_alias():
            ctx.alias_manager[self] = self._alias
            ctx.sql(Entity(self._alias))
            if self._columns:
                ctx.literal(' ').sql(EnclosedNodeList(self._columns))
            ctx.literal(' AS ')
            if self._materialized:
                ctx.literal('MATERIALIZED ')
            elif self._materialized is False:
                ctx.literal('NOT MATERIALIZED ')
            with ctx.scope_normal(parentheses=True):
                ctx.sql(self._query)
        return ctx

class ColumnBase(Node):
    _converter = None

    @Node.copy
    def converter(self, converter=None):
        pass

    def alias(self, alias):
        pass

    def unalias(self):
        pass

    def bind_to(self, dest):
        pass

    def cast(self, as_type):
        pass

    def asc(self, collation=None, nulls=None):
        pass
    __pos__ = asc

    def desc(self, collation=None, nulls=None):
        pass
    __neg__ = desc

    def __invert__(self):
        return Negated(self)

    def _e(op, inv=False):
        """
        Lightweight factory which returns a method that builds an Expression
        consisting of the left-hand and right-hand operands, using `op`.
        """
        pass
    __and__ = _e(OP.AND)
    __or__ = _e(OP.OR)
    __add__ = _e(OP.ADD)
    __sub__ = _e(OP.SUB)
    __mul__ = _e(OP.MUL)
    __div__ = __truediv__ = _e(OP.DIV)
    __xor__ = _e(OP.XOR)
    __radd__ = _e(OP.ADD, inv=True)
    __rsub__ = _e(OP.SUB, inv=True)
    __rmul__ = _e(OP.MUL, inv=True)
    __rdiv__ = __rtruediv__ = _e(OP.DIV, inv=True)
    __rand__ = _e(OP.AND, inv=True)
    __ror__ = _e(OP.OR, inv=True)
    __rxor__ = _e(OP.XOR, inv=True)

    def __eq__(self, rhs):
        op = OP.IS if rhs is None else OP.EQ
        return Expression(self, op, rhs)

    def __ne__(self, rhs):
        op = OP.IS_NOT if rhs is None else OP.NE
        return Expression(self, op, rhs)
    __lt__ = _e(OP.LT)
    __le__ = _e(OP.LTE)
    __gt__ = _e(OP.GT)
    __ge__ = _e(OP.GTE)
    __lshift__ = _e(OP.IN)
    __rshift__ = _e(OP.IS)
    __mod__ = _e(OP.LIKE)
    __pow__ = _e(OP.ILIKE)
    like = _e(OP.LIKE)
    ilike = _e(OP.ILIKE)
    bin_and = _e(OP.BIN_AND)
    bin_or = _e(OP.BIN_OR)
    in_ = _e(OP.IN)
    not_in = _e(OP.NOT_IN)
    regexp = _e(OP.REGEXP)
    iregexp = _e(OP.IREGEXP)

    def is_null(self, is_null=True):
        pass

    def _escape_like_expr(self, s, template):
        pass

    def contains(self, rhs):
        pass

    def startswith(self, rhs):
        pass

    def endswith(self, rhs):
        pass

    def between(self, lo, hi):
        pass

    def concat(self, rhs):
        pass

    def __getitem__(self, item):
        if isinstance(item, slice):
            if item.start is None or item.stop is None:
                raise ValueError('BETWEEN range must have both a start- and end-point.')
            return self.between(item.start, item.stop)
        return self == item
    __iter__ = None

    def distinct(self):
        pass

    def collate(self, collation):
        pass

    def get_sort_key(self, ctx):
        pass

class Column(ColumnBase):

    def __init__(self, source, name):
        self.source = source
        self.name = name

    def get_sort_key(self, ctx):
        pass

    def __hash__(self):
        return hash((self.source, self.name))

    def __sql__(self, ctx):
        if ctx.scope == SCOPE_VALUES:
            return ctx.sql(Entity(self.name))
        else:
            with ctx.scope_column():
                return ctx.sql(self.source).literal('.').sql(Entity(self.name))

class WrappedNode(ColumnBase):

    def __init__(self, node):
        self.node = node
        self._coerce = getattr(node, '_coerce', True)
        self._converter = getattr(node, '_converter', None)

    def is_alias(self):
        pass

    def unwrap(self):
        pass

class EntityFactory(object):
    __slots__ = ('node',)

    def __init__(self, node):
        self.node = node

    def __getattr__(self, attr):
        return Entity(self.node, attr)

class _DynamicEntity(object):
    __slots__ = ()

    def __get__(self, instance, instance_type=None):
        if instance is not None:
            return EntityFactory(instance._alias)
        return self

class Alias(WrappedNode):
    c = _DynamicEntity()

    def __init__(self, node, alias):
        super(Alias, self).__init__(node)
        self._alias = alias

    def __hash__(self):
        return hash(self._alias)

    @property
    def name(self):
        pass

    @name.setter
    def name(self, value):
        pass

    def alias(self, alias=None):
        pass

    def unalias(self):
        pass

    def is_alias(self):
        pass

    def __sql__(self, ctx):
        if ctx.scope == SCOPE_SOURCE:
            return ctx.sql(self.node).literal(' AS ').sql(Entity(self._alias))
        else:
            return ctx.sql(Entity(self._alias))

class BindTo(WrappedNode):

    def __init__(self, node, dest):
        super(BindTo, self).__init__(node)
        self.dest = dest

    def __sql__(self, ctx):
        return ctx.sql(self.node)

class Negated(WrappedNode):

    def __invert__(self):
        return self.node

    def __sql__(self, ctx):
        return ctx.literal('NOT ').sql(self.node)

class BitwiseMixin(object):

    def __and__(self, other):
        return self.bin_and(other)

    def __or__(self, other):
        return self.bin_or(other)

    def __sub__(self, other):
        return self.bin_and(other.bin_negated())

    def __invert__(self):
        return BitwiseNegated(self)

class BitwiseNegated(BitwiseMixin, WrappedNode):

    def __invert__(self):
        return self.node

    def __sql__(self, ctx):
        if ctx.state.operations:
            op_sql = ctx.state.operations.get(self.op, self.op)
        else:
            op_sql = self.op
        return ctx.literal(op_sql).sql(self.node)

class Value(ColumnBase):

    def __init__(self, value, converter=None, unpack=True):
        self.value = value
        self.converter = converter
        self.multi = unpack and isinstance(self.value, multi_types)
        if self.multi:
            self.values = []
            for item in self.value:
                if isinstance(item, Node):
                    self.values.append(item)
                else:
                    self.values.append(Value(item, self.converter))

    def __sql__(self, ctx):
        if self.multi:
            return ctx.sql(EnclosedNodeList(self.values))
        return ctx.value(self.value, self.converter)

class ValueLiterals(WrappedNode):

    def __sql__(self, ctx):
        with ctx(value_literals=True):
            return ctx.sql(self.node)

def AsIs(value, converter=None):
    pass

class Cast(WrappedNode):

    def __init__(self, node, cast):
        super(Cast, self).__init__(node)
        self._cast = cast
        self._coerce = False

    def __sql__(self, ctx):
        return ctx.literal('CAST(').sql(self.node).literal(' AS %s)' % self._cast)

class Ordering(WrappedNode):

    def __init__(self, node, direction, collation=None, nulls=None):
        super(Ordering, self).__init__(node)
        self.direction = direction
        self.collation = collation
        self.nulls = nulls
        if nulls and nulls.lower() not in ('first', 'last'):
            raise ValueError('Ordering nulls= parameter must be "first" or "last", got: %s' % nulls)

    def collate(self, collation=None):
        pass

    def _null_ordering_case(self, nulls):
        pass

    def __sql__(self, ctx):
        if self.nulls and (not ctx.state.nulls_ordering):
            ctx.sql(self._null_ordering_case(self.nulls)).literal(', ')
        ctx.sql(self.node).literal(' %s' % self.direction)
        if self.collation:
            ctx.literal(' COLLATE %s' % self.collation)
        if self.nulls and ctx.state.nulls_ordering:
            ctx.literal(' NULLS %s' % self.nulls)
        return ctx

def Asc(node, collation=None, nulls=None):
    pass

def Desc(node, collation=None, nulls=None):
    pass

class Expression(ColumnBase):

    def __init__(self, lhs, op, rhs, flat=False):
        self.lhs = lhs
        self.op = op
        self.rhs = rhs
        self.flat = flat

    def __sql__(self, ctx):
        overrides = {'parentheses': not self.flat, 'in_expr': True}
        node = raw_node = self.lhs
        if isinstance(raw_node, WrappedNode):
            node = raw_node.unwrap()
        if isinstance(node, Field) and raw_node._coerce:
            overrides['converter'] = node.db_value
            overrides['is_fk_expr'] = isinstance(node, ForeignKeyField)
        else:
            overrides['converter'] = None
        if ctx.state.operations:
            op_sql = ctx.state.operations.get(self.op, self.op)
        else:
            op_sql = self.op
        with ctx(**overrides):
            op_in = self.op == OP.IN or self.op == OP.NOT_IN
            if op_in and ctx.as_new().parse(self.rhs)[0] == '()':
                return ctx.literal('0 = 1' if self.op == OP.IN else '1 = 1')
            rhs = self.rhs
            if rhs is None and (self.op == OP.IS or self.op == OP.IS_NOT):
                rhs = SQL('NULL')
            return ctx.sql(self.lhs).literal(' %s ' % op_sql).sql(rhs)

class StringExpression(Expression):

    def __add__(self, rhs):
        return self.concat(rhs)

    def __radd__(self, lhs):
        return StringExpression(lhs, OP.CONCAT, self)

class Entity(ColumnBase):

    def __init__(self, *path):
        self._path = [part.replace('"', '""') for part in path if part]

    def __getattr__(self, attr):
        return Entity(*self._path + [attr])

    def get_sort_key(self, ctx):
        pass

    def __hash__(self):
        return hash((self.__class__.__name__, tuple(self._path)))

    def __sql__(self, ctx):
        return ctx.literal(quote(self._path, ctx.state.quote or '""'))

class SQL(ColumnBase):

    def __init__(self, sql, params=None):
        self.sql = sql
        self.params = params

    def __sql__(self, ctx):
        ctx.literal(self.sql)
        if self.params:
            for param in self.params:
                ctx.value(param, False, add_param=False)
        return ctx

def Check(constraint, name=None):
    pass

def Default(value):
    pass

class Function(ColumnBase):
    no_coerce_functions = set(('sum', 'count', 'avg', 'cast', 'array_agg'))

    def __init__(self, name, arguments, coerce=True, python_value=None):
        self.name = name
        self.arguments = arguments
        self._filter = None
        self._order_by = None
        self._python_value = python_value
        if name and name.lower() in self.no_coerce_functions:
            self._coerce = False
        else:
            self._coerce = coerce

    def __getattr__(self, attr):

        def decorator(*args, **kwargs):
            return Function(attr, args, **kwargs)
        return decorator

    @Node.copy
    def filter(self, where=None):
        pass

    @Node.copy
    def order_by(self, *ordering):
        pass

    @Node.copy
    def python_value(self, func=None):
        pass

    def over(self, partition_by=None, order_by=None, start=None, end=None, frame_type=None, window=None, exclude=None):
        pass

    def __sql__(self, ctx):
        ctx.literal(self.name)
        if not len(self.arguments):
            ctx.literal('()')
        else:
            args = self.arguments
            if self._order_by:
                args = list(args)
                args[-1] = NodeList((args[-1], SQL('ORDER BY'), CommaNodeList(self._order_by)))
            with ctx(in_function=True, function_arg_count=len(self.arguments)):
                ctx.sql(EnclosedNodeList([arg if isinstance(arg, Node) else Value(arg, False) for arg in args]))
        if self._filter:
            ctx.literal(' FILTER (WHERE ').sql(self._filter).literal(')')
        return ctx
fn = Function(None, None)

class Window(Node):
    CURRENT_ROW = SQL('CURRENT ROW')
    GROUP = SQL('GROUP')
    TIES = SQL('TIES')
    NO_OTHERS = SQL('NO OTHERS')
    GROUPS = 'GROUPS'
    RANGE = 'RANGE'
    ROWS = 'ROWS'

    def __init__(self, partition_by=None, order_by=None, start=None, end=None, frame_type=None, extends=None, exclude=None, alias=None, _inline=False):
        super(Window, self).__init__()
        if start is not None and (not isinstance(start, SQL)):
            start = SQL(start)
        if end is not None and (not isinstance(end, SQL)):
            end = SQL(end)
        self.partition_by = ensure_tuple(partition_by)
        self.order_by = ensure_tuple(order_by)
        self.start = start
        self.end = end
        if self.start is None and self.end is not None:
            raise ValueError('Cannot specify WINDOW end without start.')
        self._alias = alias or 'w'
        self._inline = _inline
        self.frame_type = frame_type
        self._extends = extends
        self._exclude = exclude

    def alias(self, alias=None):
        pass

    @Node.copy
    def as_range(self):
        pass

    @Node.copy
    def as_rows(self):
        pass

    @Node.copy
    def as_groups(self):
        pass

    @Node.copy
    def extends(self, window=None):
        pass

    @Node.copy
    def exclude(self, frame_exclusion=None):
        pass

    @staticmethod
    def following(value=None):
        pass

    @staticmethod
    def preceding(value=None):
        pass

    def __sql__(self, ctx):
        if ctx.scope != SCOPE_SOURCE and (not self._inline):
            ctx.literal(self._alias)
            ctx.literal(' AS ')
        with ctx(parentheses=True):
            parts = []
            if self._extends is not None:
                ext = self._extends
                if isinstance(ext, Window):
                    ext = SQL(ext._alias)
                elif isinstance(ext, str):
                    ext = SQL(ext)
                parts.append(ext)
            if self.partition_by:
                parts.extend((SQL('PARTITION BY'), CommaNodeList(self.partition_by)))
            if self.order_by:
                parts.extend((SQL('ORDER BY'), CommaNodeList(self.order_by)))
            if self.start is not None and self.end is not None:
                frame = self.frame_type or 'ROWS'
                parts.extend((SQL('%s BETWEEN' % frame), self.start, SQL('AND'), self.end))
            elif self.start is not None:
                parts.extend((SQL(self.frame_type or 'ROWS'), self.start))
            elif self.frame_type is not None:
                parts.append(SQL('%s UNBOUNDED PRECEDING' % self.frame_type))
            if self._exclude is not None:
                parts.extend((SQL('EXCLUDE'), self._exclude))
            ctx.sql(NodeList(parts))
        return ctx

class WindowAlias(Node):

    def __init__(self, window):
        self.window = window

    def alias(self, window_alias):
        pass

    def __sql__(self, ctx):
        return ctx.literal(self.window._alias or 'w')

class _InFunction(Node):

    def __init__(self, node, in_function=True):
        self.node = node
        self.in_function = in_function

    def __sql__(self, ctx):
        with ctx(in_function=self.in_function):
            return ctx.sql(self.node)

class Case(ColumnBase):

    def __init__(self, predicate, expression_tuples, default=None):
        self.predicate = predicate
        self.expression_tuples = expression_tuples
        self.default = default

    def __sql__(self, ctx):
        clauses = [SQL('CASE')]
        if self.predicate is not None:
            clauses.append(self.predicate)
        for expr, value in self.expression_tuples:
            clauses.extend((SQL('WHEN'), expr, SQL('THEN'), _InFunction(value)))
        if self.default is not None:
            clauses.extend((SQL('ELSE'), _InFunction(self.default)))
        clauses.append(SQL('END'))
        with ctx(in_function=False):
            return ctx.sql(NodeList(clauses))

class ForUpdate(Node):

    def __init__(self, expr, of=None, nowait=None):
        expr = 'FOR UPDATE' if expr is True else expr
        if expr.lower().endswith('nowait'):
            expr = expr[:-7]
            nowait = True
        self._expr = expr
        if of is not None and (not isinstance(of, (list, set, tuple))):
            of = (of,)
        self._of = of
        self._nowait = nowait

    def __sql__(self, ctx):
        ctx.literal(self._expr)
        if self._of is not None:
            ctx.literal(' OF ').sql(CommaNodeList(self._of))
        if self._nowait:
            ctx.literal(' NOWAIT')
        return ctx

class NodeList(ColumnBase):

    def __init__(self, nodes, glue=' ', parens=False):
        self.nodes = nodes
        self.glue = glue
        self.parens = parens
        if parens and len(self.nodes) == 1 and isinstance(self.nodes[0], Expression) and (not self.nodes[0].flat):
            self.nodes = (self.nodes[0].clone(),)
            self.nodes[0].flat = True

    def __sql__(self, ctx):
        n_nodes = len(self.nodes)
        if n_nodes == 0:
            return ctx.literal('()') if self.parens else ctx
        with ctx(parentheses=self.parens):
            for i in range(n_nodes - 1):
                ctx.sql(self.nodes[i])
                ctx.literal(self.glue)
            ctx.sql(self.nodes[n_nodes - 1])
        return ctx

def CommaNodeList(nodes):
    pass

def EnclosedNodeList(nodes):
    pass

class _Namespace(Node):
    __slots__ = ('_name',)

    def __init__(self, name):
        self._name = name

    def __getattr__(self, attr):
        return NamespaceAttribute(self, attr)
    __getitem__ = __getattr__

class NamespaceAttribute(ColumnBase):

    def __init__(self, namespace, attribute):
        self._namespace = namespace
        self._attribute = attribute

    def __sql__(self, ctx):
        return ctx.literal(self._namespace._name + '.').sql(Entity(self._attribute))
EXCLUDED = _Namespace('EXCLUDED')

class DQ(ColumnBase):

    def __init__(self, **query):
        super(DQ, self).__init__()
        self.query = query
        self._negated = False

    @Node.copy
    def __invert__(self):
        self._negated = not self._negated

    def clone(self):
        pass
Tuple = lambda *a: EnclosedNodeList(a)

class QualifiedNames(WrappedNode):

    def __sql__(self, ctx):
        with ctx.scope_column():
            return ctx.sql(self.node)

def qualify_names(node):
    pass

class OnConflict(Node):

    def __init__(self, action=None, update=None, preserve=None, where=None, conflict_target=None, conflict_where=None, conflict_constraint=None):
        self._action = action
        self._update = update
        self._preserve = ensure_tuple(preserve)
        self._where = where
        if conflict_target is not None and conflict_constraint is not None:
            raise ValueError('only one of "conflict_target" and "conflict_constraint" may be specified.')
        self._conflict_target = ensure_tuple(conflict_target)
        self._conflict_where = conflict_where
        self._conflict_constraint = conflict_constraint

    def get_conflict_statement(self, ctx, query):
        pass

    def get_conflict_update(self, ctx, query):
        pass

    @Node.copy
    def preserve(self, *columns):
        pass

    @Node.copy
    def update(self, _data=None, **kwargs):
        pass

    @Node.copy
    def where(self, *expressions):
        pass

    @Node.copy
    def conflict_target(self, *constraints):
        pass

    @Node.copy
    def conflict_where(self, *expressions):
        pass

    @Node.copy
    def conflict_constraint(self, constraint):
        pass

def database_required(method):
    pass

class BaseQuery(Node):
    default_row_type = ROW.DICT

    def __init__(self, _database=None, **kwargs):
        self._database = _database
        self._cursor_wrapper = None
        self._row_type = None
        self._constructor = None
        super(BaseQuery, self).__init__(**kwargs)

    def bind(self, database=None):
        pass

    def clone(self):
        pass

    @Node.copy
    def dicts(self, as_dict=True):
        pass

    @Node.copy
    def tuples(self, as_tuple=True):
        pass

    @Node.copy
    def namedtuples(self, as_namedtuple=True):
        pass

    @Node.copy
    def objects(self, constructor=None):
        pass

    def _get_cursor_wrapper(self, cursor):
        pass

    def __sql__(self, ctx):
        raise NotImplementedError

    def sql(self):
        pass

    @database_required
    def execute(self, database):
        pass

    def _execute(self, database):
        pass

    def iterator(self, database=None):
        pass

    def _ensure_execution(self):
        pass

    def __iter__(self):
        self._ensure_execution()
        return iter(self._cursor_wrapper)

    def __getitem__(self, value):
        self._ensure_execution()
        if isinstance(value, slice):
            index = value.stop
        else:
            index = value
        if index is not None:
            index = index + 1 if index >= 0 else 0
        self._cursor_wrapper.fill_cache(index)
        return self._cursor_wrapper.row_cache[value]

    def __len__(self):
        self._ensure_execution()
        return len(self._cursor_wrapper)

    def __str__(self):
        return query_to_string(self)

class RawQuery(BaseQuery):

    def __init__(self, sql=None, params=None, **kwargs):
        super(RawQuery, self).__init__(**kwargs)
        self._sql = sql
        self._params = params

    def __sql__(self, ctx):
        ctx.literal(self._sql)
        if self._params:
            for param in self._params:
                ctx.value(param, add_param=False)
        return ctx

    def _execute(self, database):
        pass

class Query(BaseQuery):

    def __init__(self, where=None, order_by=None, limit=None, offset=None, **kwargs):
        super(Query, self).__init__(**kwargs)
        self._where = where
        self._order_by = order_by
        self._limit = limit
        self._offset = offset
        self._cte_list = None

    @Node.copy
    def with_cte(self, *cte_list):
        pass

    @Node.copy
    def where(self, *expressions):
        pass

    @Node.copy
    def orwhere(self, *expressions):
        pass

    @Node.copy
    def order_by(self, *values):
        pass

    @Node.copy
    def order_by_extend(self, *values):
        pass

    @Node.copy
    def limit(self, value=None):
        pass

    @Node.copy
    def offset(self, value=None):
        pass

    @Node.copy
    def paginate(self, page, paginate_by=20):
        pass

    def _apply_ordering(self, ctx):
        pass

    def __sql__(self, ctx):
        if self._cte_list:
            recursive = any((cte._recursive for cte in self._cte_list))
            with ctx.scope_cte(subquery=False):
                ctx.literal('WITH RECURSIVE ' if recursive else 'WITH ').sql(CommaNodeList(self._cte_list)).literal(' ')
        return ctx

def __compound_select__(operation, inverted=False):

    @__bind_database__
    def method(self, other):
        if inverted:
            self, other = (other, self)
        return CompoundSelectQuery(self, operation, other)
    return method

class SelectQuery(Query):
    union_all = __add__ = __compound_select__('UNION ALL')
    union = __or__ = __compound_select__('UNION')
    intersect = __and__ = __compound_select__('INTERSECT')
    except_ = __sub__ = __compound_select__('EXCEPT')
    __radd__ = __compound_select__('UNION ALL', inverted=True)
    __ror__ = __compound_select__('UNION', inverted=True)
    __rand__ = __compound_select__('INTERSECT', inverted=True)
    __rsub__ = __compound_select__('EXCEPT', inverted=True)

    def select_from(self, *columns):
        pass

class SelectBase(_HashableSource, Source, SelectQuery):

    def _get_hash(self):
        pass

    def _execute(self, database):
        pass

    @database_required
    def peek(self, database, n=1):
        pass

    @database_required
    def first(self, database, n=1):
        pass

    @database_required
    def scalar(self, database, as_tuple=False, as_dict=False):
        pass

    @database_required
    def scalars(self, database):
        pass

    @database_required
    def count(self, database, clear_limit=False):
        pass

    @database_required
    def exists(self, database):
        pass

    @database_required
    def get(self, database):
        pass

class CompoundSelectQuery(SelectBase):

    def __init__(self, lhs, op, rhs):
        super(CompoundSelectQuery, self).__init__()
        self.lhs = lhs
        self.op = op
        self.rhs = rhs

    @property
    def _returning(self):
        pass

    @database_required
    def exists(self, database):
        pass

    def _get_query_key(self):
        pass

    def _wrap_parens(self, ctx, subq):
        pass

    def __sql__(self, ctx):
        if ctx.scope == SCOPE_COLUMN:
            return self.apply_column(ctx)
        super(CompoundSelectQuery, self).__sql__(ctx)
        outer_parens = ctx.subquery or ctx.scope == SCOPE_SOURCE
        with ctx(parentheses=outer_parens):
            lhs_parens = self._wrap_parens(ctx, self.lhs)
            with ctx.scope_normal(parentheses=lhs_parens, subquery=False):
                ctx.sql(self.lhs)
            ctx.literal(' %s ' % self.op)
            with ctx.push_alias():
                rhs_parens = self._wrap_parens(ctx, self.rhs)
                with ctx.scope_normal(parentheses=rhs_parens, subquery=False):
                    ctx.sql(self.rhs)
            with ctx.scope_values():
                self._apply_ordering(ctx)
        return self.apply_alias(ctx)

class Select(SelectBase):

    def __init__(self, from_list=None, columns=None, group_by=None, having=None, distinct=None, windows=None, for_update=None, for_update_of=None, nowait=None, lateral=None, **kwargs):
        super(Select, self).__init__(**kwargs)
        self._from_list = (list(from_list) if isinstance(from_list, tuple) else from_list) or []
        self._returning = columns
        self._group_by = group_by
        self._having = having
        self._windows = None
        self._for_update = for_update
        self._for_update_of = for_update_of
        self._for_update_nowait = nowait
        self._lateral = lateral
        self._distinct = self._simple_distinct = None
        if distinct:
            if isinstance(distinct, bool):
                self._simple_distinct = distinct
            else:
                self._distinct = distinct
        self._cursor_wrapper = None

    def clone(self):
        pass

    @Node.copy
    def columns(self, *columns, **kwargs):
        pass
    select = columns

    @Node.copy
    def select_extend(self, *columns):
        pass

    @property
    def selected_columns(self):
        pass

    @selected_columns.setter
    def selected_columns(self, value):
        pass

    @Node.copy
    def from_(self, *sources):
        pass

    @Node.copy
    def join(self, dest, join_type=JOIN.INNER, on=None):
        pass

    def left_outer_join(self, dest, on=None):
        pass

    @Node.copy
    def group_by(self, *columns):
        pass

    def group_by_extend(self, *values):
        """@Node.copy used from group_by() call"""
        pass

    @Node.copy
    def having(self, *expressions):
        pass

    @Node.copy
    def distinct(self, *columns):
        pass

    @Node.copy
    def window(self, *windows):
        pass

    @Node.copy
    def for_update(self, for_update=True, of=None, nowait=None):
        pass

    @Node.copy
    def lateral(self, lateral=True):
        pass

    def _get_query_key(self):
        pass

    def __sql_selection__(self, ctx, is_subquery=False):
        return ctx.sql(CommaNodeList(self._returning))

    def __sql__(self, ctx):
        if ctx.scope == SCOPE_COLUMN:
            return self.apply_column(ctx)
        if self._lateral and ctx.scope == SCOPE_SOURCE:
            ctx.literal('LATERAL ')
        is_subquery = ctx.subquery
        state = {'converter': None, 'in_function': False, 'parentheses': is_subquery or ctx.scope == SCOPE_SOURCE, 'subquery': True}
        if ctx.state.in_function and ctx.state.function_arg_count == 1:
            state['parentheses'] = False
        with ctx.scope_normal(**state):
            super(Select, self).__sql__(ctx)
            ctx.literal('SELECT ')
            if self._simple_distinct or self._distinct is not None:
                ctx.literal('DISTINCT ')
                if self._distinct:
                    ctx.literal('ON ').sql(EnclosedNodeList(self._distinct)).literal(' ')
            with ctx.scope_source():
                ctx = self.__sql_selection__(ctx, is_subquery)
            if self._from_list:
                with ctx.scope_source(parentheses=False):
                    ctx.literal(' FROM ').sql(CommaNodeList(self._from_list))
            if self._where is not None:
                ctx.literal(' WHERE ').sql(self._where)
            if self._group_by:
                ctx.literal(' GROUP BY ').sql(CommaNodeList(self._group_by))
            if self._having is not None:
                ctx.literal(' HAVING ').sql(self._having)
            if self._windows is not None:
                ctx.literal(' WINDOW ')
                ctx.sql(CommaNodeList(self._windows))
            self._apply_ordering(ctx)
            if self._for_update:
                if not ctx.state.for_update:
                    raise ValueError('FOR UPDATE specified but not supported by database.')
                ctx.literal(' ')
                ctx.sql(ForUpdate(self._for_update, self._for_update_of, self._for_update_nowait))
        if ctx.state.in_function or (ctx.state.in_expr and self._alias is None):
            return ctx
        return self.apply_alias(ctx)

class _WriteQuery(Query):

    def __init__(self, table, returning=None, **kwargs):
        self.table = table
        self._returning = returning
        self._return_cursor = True if returning else False
        super(_WriteQuery, self).__init__(**kwargs)

    def cte(self, name, recursive=False, columns=None, materialized=None):
        pass

    @Node.copy
    def returning(self, *returning):
        pass

    def apply_returning(self, ctx):
        pass

    def _execute(self, database):
        pass

    def execute_returning(self, database):
        pass

    def handle_result(self, database, cursor):
        pass

    def _set_table_alias(self, ctx):
        pass

    def __sql__(self, ctx):
        super(_WriteQuery, self).__sql__(ctx)
        self._set_table_alias(ctx)
        return ctx

class Update(_WriteQuery):

    def __init__(self, table, update=None, **kwargs):
        super(Update, self).__init__(table, **kwargs)
        self._update = update
        self._from = None

    @Node.copy
    def from_(self, *sources):
        pass

    def __sql__(self, ctx):
        super(Update, self).__sql__(ctx)
        with ctx.scope_values(subquery=True):
            ctx.literal('UPDATE ')
            expressions = []
            for k, v in sorted(self._update.items(), key=ctx.column_sort_key):
                if not isinstance(v, Node):
                    if isinstance(k, Field):
                        v = k.to_value(v)
                    else:
                        v = Value(v, unpack=False)
                elif isinstance(v, Model) and isinstance(k, ForeignKeyField):
                    v = k.to_value(v)
                if not isinstance(v, Value):
                    v = qualify_names(v)
                expressions.append(NodeList((k, SQL('='), v)))
            ctx.sql(self.table).literal(' SET ').sql(CommaNodeList(expressions))
            if self._from:
                with ctx.scope_source(parentheses=False):
                    ctx.literal(' FROM ').sql(CommaNodeList(self._from))
            if self._where:
                with ctx.scope_normal():
                    ctx.literal(' WHERE ').sql(self._where)
            self._apply_ordering(ctx)
            return self.apply_returning(ctx)

class Insert(_WriteQuery):
    SIMPLE = 0
    QUERY = 1
    MULTI = 2

    class DefaultValuesException(Exception):
        pass

    def __init__(self, table, insert=None, columns=None, on_conflict=None, **kwargs):
        super(Insert, self).__init__(table, **kwargs)
        self._insert = insert
        self._columns = columns
        self._on_conflict = on_conflict
        self._query_type = None
        self._as_rowcount = False

    def where(self, *expressions):
        pass

    @Node.copy
    def as_rowcount(self, _as_rowcount=True):
        pass

    @Node.copy
    def on_conflict_ignore(self, ignore=True):
        pass

    @Node.copy
    def on_conflict_replace(self, replace=True):
        pass

    @Node.copy
    def on_conflict(self, *args, **kwargs):
        pass

    def _simple_insert(self, ctx):
        pass

    def get_default_data(self):
        pass

    def get_default_columns(self):
        pass

    def _generate_insert(self, insert, ctx):
        pass

    def _query_insert(self, ctx):
        pass

    def _default_values(self, ctx):
        pass

    def __sql__(self, ctx):
        super(Insert, self).__sql__(ctx)
        with ctx.scope_values():
            stmt = None
            if self._on_conflict is not None:
                stmt = self._on_conflict.get_conflict_statement(ctx, self)
            ctx.sql(stmt or SQL('INSERT')).literal(' INTO ').sql(self.table).literal(' ')
            if isinstance(self._insert, Mapping) and (not self._columns):
                try:
                    self._simple_insert(ctx)
                except self.DefaultValuesException:
                    self._default_values(ctx)
                self._query_type = Insert.SIMPLE
            elif isinstance(self._insert, (SelectQuery, SQL)):
                self._query_insert(ctx)
                self._query_type = Insert.QUERY
            else:
                self._generate_insert(self._insert, ctx)
                self._query_type = Insert.MULTI
            if self._on_conflict is not None:
                update = self._on_conflict.get_conflict_update(ctx, self)
                if update is not None:
                    ctx.literal(' ').sql(update)
            return self.apply_returning(ctx)

    def _execute(self, database):
        pass

    def handle_result(self, database, cursor):
        pass

class Delete(_WriteQuery):

    def __sql__(self, ctx):
        super(Delete, self).__sql__(ctx)
        with ctx.scope_values(subquery=True):
            ctx.literal('DELETE FROM ').sql(self.table)
            if self._where is not None:
                with ctx.scope_normal():
                    ctx.literal(' WHERE ').sql(self._where)
            self._apply_ordering(ctx)
            return self.apply_returning(ctx)

class Index(Node):

    def __init__(self, name, table, expressions, unique=False, safe=False, where=None, using=None, nulls_distinct=None):
        self._name = name
        self._table = Entity(table) if not isinstance(table, Table) else table
        self._expressions = expressions
        self._where = where
        self._unique = unique
        self._safe = safe
        self._using = using
        self._nulls_distinct = nulls_distinct
        if self._nulls_distinct is not None and (not self._unique):
            raise ValueError('NULLS DISTINCT is only available with UNIQUE.')

    @Node.copy
    def safe(self, _safe=True):
        pass

    @Node.copy
    def where(self, *expressions):
        pass

    @Node.copy
    def using(self, _using=None):
        pass

    @Node.copy
    def nulls_distinct(self, nulls_distinct=None):
        pass

    def __sql__(self, ctx):
        statement = 'CREATE UNIQUE INDEX ' if self._unique else 'CREATE INDEX '
        with ctx.scope_values(subquery=True):
            ctx.literal(statement)
            if self._safe:
                ctx.literal('IF NOT EXISTS ')
            if ctx.state.index_schema_prefix and isinstance(self._table, Table) and self._table._schema:
                index_name = Entity(self._table._schema, self._name)
                table_name = Entity(self._table.__name__)
            else:
                index_name = Entity(self._name)
                table_name = self._table
            ctx.sql(index_name)
            if self._using is not None and ctx.state.index_using_precedes_table:
                ctx.literal(' USING %s' % self._using)
            ctx.literal(' ON ').sql(table_name).literal(' ')
            if self._using is not None and (not ctx.state.index_using_precedes_table):
                ctx.literal('USING %s ' % self._using)
            ctx.sql(EnclosedNodeList([SQL(expr) if isinstance(expr, str) else expr for expr in self._expressions]))
            if self._where is not None:
                ctx.literal(' WHERE ').sql(self._where)
            if self._nulls_distinct is not None:
                ctx.literal(' NULLS DISTINCT' if self._nulls_distinct else ' NULLS NOT DISTINCT')
        return ctx

class ModelIndex(Index):

    def __init__(self, model, fields, unique=False, safe=True, where=None, using=None, name=None, nulls_distinct=None):
        self._model = model
        if name is None:
            name = self._generate_name_from_fields(model, fields)
        if using is None:
            for field in fields:
                if isinstance(field, Field) and hasattr(field, 'index_type'):
                    using = field.index_type
        super(ModelIndex, self).__init__(name=name, table=model._meta.table, expressions=fields, unique=unique, safe=safe, where=where, using=using, nulls_distinct=nulls_distinct)

    def _generate_name_from_fields(self, model, fields):
        pass

def _truncate_constraint_name(constraint, maxlen=64):
    pass

class PeeweeException(Exception):

    def __init__(self, *args):
        if args and isinstance(args[0], Exception):
            self.orig, args = (args[0], args[1:])
        super(PeeweeException, self).__init__(*args)

class ImproperlyConfigured(PeeweeException):
    pass

class DatabaseError(PeeweeException):
    pass

class DataError(DatabaseError):
    pass

class IntegrityError(DatabaseError):
    pass

class InterfaceError(PeeweeException):
    pass

class InternalError(DatabaseError):
    pass

class NotSupportedError(DatabaseError):
    pass

class OperationalError(DatabaseError):
    pass

class ProgrammingError(DatabaseError):
    pass

class ExceptionWrapper(object):
    __slots__ = ('exceptions',)

    def __init__(self, exceptions):
        self.exceptions = exceptions

    def __enter__(self):
        pass

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            return
        if pg_errors is not None and exc_type.__name__ not in self.exceptions and issubclass(exc_type, pg_errors.Error):
            exc_type = exc_type.__bases__[0]
        elif pg3_errors is not None and exc_type.__name__ not in self.exceptions and issubclass(exc_type, pg3_errors.Error):
            exc_type = exc_type.__bases__[0]
        if exc_type.__name__ in self.exceptions:
            new_type = self.exceptions[exc_type.__name__]
            exc_args = exc_value.args
            reraise(new_type, new_type(exc_value, *exc_args), traceback)
EXCEPTIONS = {'ConstraintError': IntegrityError, 'DatabaseError': DatabaseError, 'DataError': DataError, 'IntegrityError': IntegrityError, 'InterfaceError': InterfaceError, 'InternalError': InternalError, 'NotSupportedError': NotSupportedError, 'OperationalError': OperationalError, 'ProgrammingError': ProgrammingError, 'TransactionRollbackError': OperationalError, 'UndefinedFunction': ProgrammingError, 'UniqueViolation': IntegrityError}
__exception_wrapper__ = ExceptionWrapper(EXCEPTIONS)
IndexMetadata = collections.namedtuple('IndexMetadata', ('name', 'sql', 'columns', 'unique', 'table'))
ColumnMetadata = collections.namedtuple('ColumnMetadata', ('name', 'data_type', 'null', 'primary_key', 'table', 'default'))
ForeignKeyMetadata = collections.namedtuple('ForeignKeyMetadata', ('column', 'dest_table', 'dest_column', 'table'))
ViewMetadata = collections.namedtuple('ViewMetadata', ('name', 'sql'))

class _ConnectionState(object):

    def __init__(self, **kwargs):
        super(_ConnectionState, self).__init__(**kwargs)
        self.reset()

    def reset(self):
        pass

    def set_connection(self, conn):
        pass

class _ConnectionLocal(_ConnectionState, threading.local):
    pass

class _NoopLock(object):
    __slots__ = ()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

class ConnectionContext(object):
    __slots__ = ('db',)

    def __init__(self, db):
        self.db = db

    def __enter__(self):
        if self.db.is_closed():
            self.db.connect()

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.db.close()

    def __call__(self, fn):

        @wraps(fn)
        def inner(*args, **kwargs):
            with ConnectionContext(self.db):
                return fn(*args, **kwargs)
        return inner

class Database(_callable_context_manager):
    context_class = Context
    field_types = {}
    operations = {}
    param = '?'
    quote = '""'
    server_version = None
    compound_select_parentheses = CSQ_PARENTHESES_NEVER
    for_update = False
    index_schema_prefix = False
    index_using_precedes_table = False
    limit_max = None
    nulls_ordering = False
    returning_clause = False
    safe_create_index = True
    safe_drop_index = True
    sequences = False
    truncate_table = True

    def __init__(self, database, thread_safe=True, autorollback=False, field_types=None, operations=None, autocommit=None, autoconnect=True, **kwargs):
        self._field_types = merge_dict(FIELD, self.field_types)
        self._operations = merge_dict(OP, self.operations)
        if field_types:
            self._field_types.update(field_types)
        if operations:
            self._operations.update(operations)
        self.autoconnect = autoconnect
        self.thread_safe = thread_safe
        if thread_safe:
            self._state = _ConnectionLocal()
            self._lock = threading.Lock()
        else:
            self._state = _ConnectionState()
            self._lock = _NoopLock()
        if autorollback:
            __deprecated__('Peewee no longer uses the "autorollback" option, as we always run in autocommit-mode now. This changes psycopg2\'s semantics so that the conn is not left in a transaction-aborted state.')
        if autocommit is not None:
            __deprecated__('Peewee no longer uses the "autocommit" option, as the semantics now require it to always be True. Because some database-drivers also use the "autocommit" parameter, you are receiving a warning so you may update your code and remove the parameter, as in the future, specifying autocommit could impact the behavior of the database driver you are using.')
        self.connect_params = {}
        self.init(database, **kwargs)

    def init(self, database, **kwargs):
        pass

    def __enter__(self):
        if self.is_closed():
            self.connect()
        ctx = self.atomic()
        self._state.ctx.append(ctx)
        ctx.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        ctx = self._state.ctx.pop()
        try:
            ctx.__exit__(exc_type, exc_val, exc_tb)
        finally:
            if not self._state.ctx:
                self.close()

    def connection_context(self):
        pass

    def _connect(self):
        pass

    def connect(self, reuse_if_open=False):
        pass

    def _initialize_connection(self, conn):
        pass

    def _set_server_version(self, conn):
        pass

    def close(self):
        pass

    def _close(self, conn):
        pass

    def is_closed(self):
        pass

    def is_connection_usable(self):
        pass

    def connection(self):
        pass

    def cursor(self, named_cursor=None):
        pass

    def execute_sql(self, sql, params=None):
        pass

    def execute(self, query, **context_options):
        pass

    def get_context_options(self):
        pass

    def get_sql_context(self, **context_options):
        pass

    def conflict_statement(self, on_conflict, query):
        pass

    def conflict_update(self, on_conflict, query):
        pass

    def _build_on_conflict_update(self, on_conflict, query):
        pass

    def last_insert_id(self, cursor, query_type=None):
        pass

    def rows_affected(self, cursor):
        pass

    def default_values_insert(self, ctx):
        pass

    def session_start(self):
        pass

    def session_commit(self):
        pass

    def session_rollback(self):
        pass

    def in_transaction(self):
        pass

    def push_transaction(self, transaction):
        pass

    def pop_transaction(self):
        pass

    def transaction_depth(self):
        pass

    def top_transaction(self):
        pass

    def atomic(self, *args, **kwargs):
        pass

    def manual_commit(self):
        pass

    def transaction(self, *args, **kwargs):
        pass

    def savepoint(self):
        pass

    def begin(self):
        pass

    def rollback(self):
        pass

    def commit(self):
        pass

    def batch_commit(self, it, n):
        pass

    def table_exists(self, table_name, schema=None):
        pass

    def get_tables(self, schema=None):
        pass

    def get_indexes(self, table, schema=None):
        pass

    def get_columns(self, table, schema=None):
        pass

    def get_primary_keys(self, table, schema=None):
        pass

    def get_foreign_keys(self, table, schema=None):
        pass

    def sequence_exists(self, seq):
        pass

    def create_tables(self, models, **options):
        pass

    def drop_tables(self, models, **kwargs):
        pass

    def extract_date(self, date_part, date_field):
        pass

    def truncate_date(self, date_part, date_field):
        pass

    def to_timestamp(self, date_field):
        pass

    def from_timestamp(self, date_field):
        pass

    def random(self):
        pass

    def bind(self, models, bind_refs=True, bind_backrefs=True):
        pass

    def bind_ctx(self, models, bind_refs=True, bind_backrefs=True):
        pass

    def get_noop_select(self, ctx):
        pass

    @property
    def Model(self):
        pass

def __pragma__(name):

    def __get__(self):
        return self.pragma(name)

    def __set__(self, value):
        return self.pragma(name, value)
    return property(__get__, __set__)

class SqliteDatabase(Database):
    field_types = {'BIGAUTO': FIELD.AUTO, 'BIGINT': FIELD.INT, 'BOOL': FIELD.INT, 'DOUBLE': FIELD.FLOAT, 'SMALLINT': FIELD.INT, 'UUID': FIELD.TEXT}
    operations = {'LIKE': 'GLOB', 'ILIKE': 'LIKE'}
    index_schema_prefix = True
    limit_max = -1
    server_version = __sqlite_version__
    truncate_table = False

    def __init__(self, database, pragmas=None, regexp_function=False, rank_functions=False, *args, **kwargs):
        isolation = kwargs.pop('isolation_level', None)
        if isolation is not None:
            raise ImproperlyConfigured('isolation_level must be None when using peewee.')
        self._pragmas = pragmas or ()
        super(SqliteDatabase, self).__init__(database, *args, **kwargs)
        self._aggregates = {}
        self._collations = {}
        self._functions = {}
        self._window_functions = {}
        self._extensions = set()
        self._attached = {}
        self.nulls_ordering = self.server_version >= (3, 30, 0)
        self.register_function(_sqlite_date_part, 'date_part', 2)
        self.register_function(_sqlite_date_trunc, 'date_trunc', 2)
        if regexp_function:
            self.register_function(_sqlite_regexp, 'regexp', 2)
        if rank_functions:
            from playhouse.sqlite_udf import register_udf_groups, RANK
            register_udf_groups(self, RANK)

    def init(self, database, pragmas=None, timeout=5, returning_clause=None, **kwargs):
        pass

    def _set_server_version(self, conn):
        pass

    def _connect(self):
        pass

    def _add_conn_hooks(self, conn):
        pass

    def _set_pragmas(self, conn):
        pass

    def _attach_databases(self, conn):
        pass

    def pragma(self, key, value=SENTINEL, permanent=False, schema=None):
        pass
    cache_size = __pragma__('cache_size')
    foreign_keys = __pragma__('foreign_keys')
    journal_mode = __pragma__('journal_mode')
    journal_size_limit = __pragma__('journal_size_limit')
    mmap_size = __pragma__('mmap_size')
    page_size = __pragma__('page_size')
    read_uncommitted = __pragma__('read_uncommitted')
    synchronous = __pragma__('synchronous')
    wal_autocheckpoint = __pragma__('wal_autocheckpoint')
    application_id = __pragma__('application_id')
    user_version = __pragma__('user_version')
    data_version = __pragma__('data_version')

    @property
    def timeout(self):
        pass

    @timeout.setter
    def timeout(self, seconds):
        pass

    def _load_aggregates(self, conn):
        pass

    def _load_collations(self, conn):
        pass

    def _load_functions(self, conn):
        pass

    def _load_window_functions(self, conn):
        pass

    def register_aggregate(self, klass, name=None, num_params=-1):
        pass

    def aggregate(self, name=None, num_params=-1):
        pass

    def register_collation(self, fn, name=None):
        pass

    def collation(self, name=None):
        pass

    def register_function(self, fn, name=None, num_params=-1, deterministic=None):
        pass

    def func(self, name=None, num_params=-1, deterministic=None):
        pass

    def register_window_function(self, klass, name=None, num_params=-1):
        pass

    def window_function(self, name=None, num_params=-1):
        pass

    def unregister_aggregate(self, name):
        pass

    def unregister_collation(self, name):
        pass

    def unregister_function(self, name):
        pass

    def unregister_window_function(self, name):
        pass

    def _load_extensions(self, conn):
        pass

    def load_extension(self, extension):
        pass

    def unload_extension(self, extension):
        pass

    def attach(self, filename, name):
        pass

    def detach(self, name):
        pass

    def last_insert_id(self, cursor, query_type=None):
        pass

    def rows_affected(self, cursor):
        pass

    def begin(self, lock_type=None):
        pass

    def commit(self):
        pass

    def rollback(self):
        pass

    def get_tables(self, schema=None):
        pass

    def get_views(self, schema=None):
        pass

    def get_indexes(self, table, schema=None):
        pass

    def get_columns(self, table, schema=None):
        pass

    def get_primary_keys(self, table, schema=None):
        pass

    def get_foreign_keys(self, table, schema=None):
        pass

    def get_binary_type(self):
        pass

    def conflict_statement(self, on_conflict, query):
        pass

    def conflict_update(self, oc, query):
        pass

    def extract_date(self, date_part, date_field):
        pass

    def truncate_date(self, date_part, date_field):
        pass

    def to_timestamp(self, date_field):
        pass

    def from_timestamp(self, date_field):
        pass

class _BasePsycopgAdapter(object):
    isolation_levels = {}

    def __init__(self):
        self.isolation_levels_inv = {v: k for k, v in self.isolation_levels.items()}

    def isolation_level_int(self, isolation_level):
        pass

    def isolation_level_str(self, isolation_level):
        pass

class Psycopg2Adapter(_BasePsycopgAdapter):
    isolation_levels = {1: 'READ COMMITTED', 2: 'REPEATABLE READ', 3: 'SERIALIZABLE', 4: 'READ UNCOMMITTED'}

    def __init__(self):
        super(Psycopg2Adapter, self).__init__()
        self.json_type = Json_pg2
        self.jsonb_type = Json_pg2
        self.cast_json_case = True

    def check_driver(self):
        pass

    def get_binary_type(self):
        pass

    def connect(self, db, **params):
        pass

    def get_server_version(self, conn):
        pass

    def is_connection_usable(self, conn):
        pass

    def is_connection_reusable(self, conn):
        pass

    def is_connection_closed(self, conn):
        pass

    def extract_date(self, date_part, date_field):
        pass

class Psycopg3Adapter(_BasePsycopgAdapter):
    isolation_levels = {1: 'READ UNCOMMITTED', 2: 'READ COMMITTED', 3: 'REPEATABLE READ', 4: 'SERIALIZABLE'}

    def __init__(self):
        super(Psycopg3Adapter, self).__init__()
        self.json_type = Json_pg3
        self.jsonb_type = Jsonb_pg3
        self.cast_json_case = False

    def check_driver(self):
        pass

    def get_binary_type(self):
        pass

    def connect(self, db, **params):
        pass

    def get_server_version(self, conn):
        pass

    def is_connection_usable(self, conn):
        pass

    def is_connection_reusable(self, conn):
        pass

    def is_connection_closed(self, conn):
        pass

    def extract_date(self, date_part, date_field):
        pass

class PostgresqlDatabase(Database):
    field_types = {'AUTO': 'SERIAL', 'BIGAUTO': 'BIGSERIAL', 'BLOB': 'BYTEA', 'BOOL': 'BOOLEAN', 'DATETIME': 'TIMESTAMP', 'DECIMAL': 'NUMERIC', 'DOUBLE': 'DOUBLE PRECISION', 'UUID': 'UUID', 'UUIDB': 'BYTEA'}
    operations = {'REGEXP': '~', 'IREGEXP': '~*'}
    param = '%s'
    compound_select_parentheses = CSQ_PARENTHESES_ALWAYS
    for_update = True
    nulls_ordering = True
    returning_clause = True
    sequences = True
    psycopg2_adapter = Psycopg2Adapter
    psycopg3_adapter = Psycopg3Adapter

    def init(self, database, register_unicode=True, encoding=None, isolation_level=None, **kwargs):
        pass

    def _connect(self):
        pass

    def _set_server_version(self, conn):
        pass

    def is_connection_usable(self):
        pass

    def last_insert_id(self, cursor, query_type=None):
        pass

    def rows_affected(self, cursor):
        pass

    def begin(self, isolation_level=None):
        pass

    def get_tables(self, schema=None):
        pass

    def get_views(self, schema=None):
        pass

    def get_indexes(self, table, schema=None):
        pass

    def get_columns(self, table, schema=None):
        pass

    def get_primary_keys(self, table, schema=None):
        pass

    def get_foreign_keys(self, table, schema=None):
        pass

    def sequence_exists(self, sequence):
        pass

    def get_binary_type(self):
        pass

    def conflict_statement(self, on_conflict, query):
        pass

    def conflict_update(self, oc, query):
        pass

    def extract_date(self, date_part, date_field):
        pass

    def truncate_date(self, date_part, date_field):
        pass

    def interval(self, val):
        pass

    def to_timestamp(self, date_field):
        pass

    def from_timestamp(self, date_field):
        pass

    def get_noop_select(self, ctx):
        pass

    def set_time_zone(self, timezone):
        pass

    def set_isolation_level(self, isolation_level):
        pass

class MySQLDatabase(Database):
    field_types = {'AUTO': 'INTEGER AUTO_INCREMENT', 'BIGAUTO': 'BIGINT AUTO_INCREMENT', 'BOOL': 'BOOL', 'DECIMAL': 'NUMERIC', 'DOUBLE': 'DOUBLE PRECISION', 'FLOAT': 'FLOAT', 'UUID': 'VARCHAR(40)', 'UUIDB': 'VARBINARY(16)'}
    operations = {'LIKE': 'LIKE BINARY', 'ILIKE': 'LIKE', 'REGEXP': 'REGEXP BINARY', 'IREGEXP': 'REGEXP', 'XOR': 'XOR'}
    param = '%s'
    quote = '``'
    compound_select_parentheses = CSQ_PARENTHESES_UNNESTED
    for_update = True
    index_using_precedes_table = True
    limit_max = 2 ** 64 - 1
    safe_create_index = False
    safe_drop_index = False
    sql_mode = 'PIPES_AS_CONCAT'

    def init(self, database, **kwargs):
        pass

    def _connect(self):
        pass

    def _set_server_version(self, conn):
        pass

    def _extract_server_version(self, version):
        pass

    def is_connection_usable(self):
        pass

    def default_values_insert(self, ctx):
        pass

    def begin(self, isolation_level=None):
        pass

    def get_tables(self, schema=None):
        pass

    def get_views(self, schema=None):
        pass

    def get_indexes(self, table, schema=None):
        pass

    def get_columns(self, table, schema=None):
        pass

    def get_primary_keys(self, table, schema=None):
        pass

    def get_foreign_keys(self, table, schema=None):
        pass

    def get_binary_type(self):
        pass

    def conflict_statement(self, on_conflict, query):
        pass

    def conflict_update(self, on_conflict, query):
        pass

    def extract_date(self, date_part, date_field):
        pass

    def truncate_date(self, date_part, date_field):
        pass

    def to_timestamp(self, date_field):
        pass

    def from_timestamp(self, date_field):
        pass

    def random(self):
        pass

    def get_noop_select(self, ctx):
        pass

class _manual(object):

    def __init__(self, db):
        self.db = db

    def __call__(self, fn):

        @wraps(fn)
        def inner(*args, **kwargs):
            with _manual(self.db):
                return fn(*args, **kwargs)
        return inner

    def __enter__(self):
        top = self.db.top_transaction()
        if top is not None and (not isinstance(top, _manual)):
            raise ValueError('Cannot enter manual commit block while a transaction is active.')
        self.db.push_transaction(self)

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.db.pop_transaction() is not self:
            raise ValueError('Transaction stack corrupted while exiting manual commit block.')

class _atomic(object):

    def __init__(self, db, *args, **kwargs):
        self.db = db
        self._transaction_args = (args, kwargs)

    def __call__(self, fn):

        @wraps(fn)
        def inner(*args, **kwargs):
            a, k = self._transaction_args
            with _atomic(self.db, *a, **k):
                return fn(*args, **kwargs)
        return inner

    def __enter__(self):
        if self.db.transaction_depth() == 0:
            args, kwargs = self._transaction_args
            self._helper = self.db.transaction(*args, **kwargs)
        elif isinstance(self.db.top_transaction(), _manual):
            raise ValueError('Cannot enter atomic commit block while in manual commit mode.')
        else:
            self._helper = self.db.savepoint()
        return self._helper.__enter__()

    def __exit__(self, exc_type, exc_val, exc_tb):
        return self._helper.__exit__(exc_type, exc_val, exc_tb)

class _transaction(object):

    def __init__(self, db, *args, **kwargs):
        self.db = db
        self._begin_args = (args, kwargs)

    def __call__(self, fn):

        @wraps(fn)
        def inner(*args, **kwargs):
            a, k = self._begin_args
            with _transaction(self.db, *a, **k):
                return fn(*args, **kwargs)
        return inner

    def _begin(self):
        pass

    def commit(self, begin=True):
        pass

    def rollback(self, begin=True):
        pass

    def __enter__(self):
        if self.db.transaction_depth() == 0:
            self._begin()
        self.db.push_transaction(self)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        depth = self.db.transaction_depth()
        self.db.pop_transaction()
        if exc_type and depth == 1:
            self.rollback(False)
        elif depth == 1:
            try:
                self.commit(False)
            except:
                self.rollback(False)
                raise

class _savepoint(object):

    def __init__(self, db, sid=None):
        self.db = db
        self.sid = sid or 's' + uuid.uuid4().hex
        self.quoted_sid = self.sid.join(self.db.quote)

    def __call__(self, fn):

        @wraps(fn)
        def inner(*args, **kwargs):
            with _savepoint(self.db):
                return fn(*args, **kwargs)
        return inner

    def _begin(self):
        pass

    def commit(self, begin=True):
        pass

    def rollback(self, begin=True):
        pass

    def __enter__(self):
        self._begin()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.rollback(False)
        else:
            try:
                self.commit(begin=False)
            except:
                self.rollback(begin=False)
                raise

class CursorWrapper(object):

    def __init__(self, cursor):
        self.cursor = cursor
        self.count = 0
        self.index = 0
        self.initialized = False
        self.populated = False
        self.row_cache = []

    def __iter__(self):
        if self.populated:
            return iter(self.row_cache)
        return ResultIterator(self)

    def __getitem__(self, item):
        if isinstance(item, slice):
            stop = item.stop
            if stop is None or stop < 0:
                self.fill_cache()
            else:
                self.fill_cache(stop)
            return self.row_cache[item]
        elif isinstance(item, int):
            self.fill_cache(item if item > 0 else 0)
            return self.row_cache[item]
        else:
            raise ValueError('CursorWrapper only supports integer and slice indexes.')

    def __len__(self):
        self.fill_cache()
        return self.count

    def initialize(self):
        pass

    def iterate(self, cache=True):
        pass

    def process_row(self, row):
        pass

    def iterator(self):
        """Efficient one-pass iteration over the result set."""
        pass

    def fill_cache(self, n=0):
        pass

class DictCursorWrapper(CursorWrapper):

    def _initialize_columns(self):
        pass
    initialize = _initialize_columns

    def _row_to_dict(self, row):
        pass
    process_row = _row_to_dict

class NamedTupleCursorWrapper(CursorWrapper):

    def initialize(self):
        pass

    def process_row(self, row):
        pass

class ObjectCursorWrapper(DictCursorWrapper):

    def __init__(self, cursor, constructor):
        super(ObjectCursorWrapper, self).__init__(cursor)
        self.constructor = constructor

    def process_row(self, row):
        pass

class ResultIterator(object):

    def __init__(self, cursor_wrapper):
        self.cursor_wrapper = cursor_wrapper
        self.index = 0

    def __iter__(self):
        return self

    def next(self):
        pass
    __next__ = next

class FieldAccessor(object):

    def __init__(self, model, field, name):
        self.model = model
        self.field = field
        self.name = name

    def __get__(self, instance, instance_type=None):
        if instance is not None:
            return instance.__data__.get(self.name)
        return self.field

    def __set__(self, instance, value):
        instance.__data__[self.name] = value
        instance._dirty.add(self.name)

class ForeignKeyAccessor(FieldAccessor):

    def __init__(self, model, field, name):
        super(ForeignKeyAccessor, self).__init__(model, field, name)
        self.rel_model = field.rel_model

    def get_rel_instance(self, instance):
        pass

    def __get__(self, instance, instance_type=None):
        if instance is not None:
            return self.get_rel_instance(instance)
        return self.field

    def __set__(self, instance, obj):
        if isinstance(obj, self.rel_model):
            instance.__data__[self.name] = getattr(obj, self.field.rel_field.name)
            instance.__rel__[self.name] = obj
        else:
            fk_value = instance.__data__.get(self.name)
            instance.__data__[self.name] = obj
            if (obj != fk_value or obj is None) and self.name in instance.__rel__:
                del instance.__rel__[self.name]
        instance._dirty.add(self.name)

class BackrefAccessor(object):

    def __init__(self, field):
        self.field = field
        self.model = field.rel_model
        self.rel_model = field.model

    def __get__(self, instance, instance_type=None):
        if instance is not None:
            dest = self.field.rel_field.name
            return self.rel_model.select().where(self.field == getattr(instance, dest))
        return self

class ObjectIdAccessor(object):
    """Gives direct access to the underlying id"""

    def __init__(self, field):
        self.field = field

    def __get__(self, instance, instance_type=None):
        if instance is not None:
            value = instance.__data__.get(self.field.name)
            if value is None and self.field.name in instance.__rel__:
                rel_obj = instance.__rel__[self.field.name]
                value = getattr(rel_obj, self.field.rel_field.name)
            return value
        return self.field

    def __set__(self, instance, value):
        setattr(instance, self.field.name, value)

class Field(ColumnBase):
    _field_counter = 0
    _order = 0
    accessor_class = FieldAccessor
    auto_increment = False
    default_index_type = None
    field_type = 'DEFAULT'
    unpack = True

    def __init__(self, null=False, index=False, unique=False, column_name=None, default=None, primary_key=False, constraints=None, sequence=None, collation=None, unindexed=False, choices=None, help_text=None, verbose_name=None, index_type=None, db_column=None, _hidden=False):
        if db_column is not None:
            __deprecated__('"db_column" has been deprecated in favor of "column_name" for Field objects.')
            column_name = db_column
        self.null = null
        self.index = index
        self.unique = unique
        self.column_name = column_name
        self.default = default
        self.primary_key = primary_key
        self.constraints = constraints
        self.sequence = sequence
        self.collation = collation
        self.unindexed = unindexed
        self.choices = choices
        self.help_text = help_text
        self.verbose_name = verbose_name
        self.index_type = index_type or self.default_index_type
        self._hidden = _hidden
        Field._field_counter += 1
        self._order = Field._field_counter
        self._sort_key = (self.primary_key and 1 or 2, self._order)

    def __hash__(self):
        return hash(self.name + '.' + self.model.__name__)

    def __repr__(self):
        if hasattr(self, 'model') and getattr(self, 'name', None):
            return '<%s: %s.%s>' % (type(self).__name__, self.model.__name__, self.name)
        return '<%s: (unbound)>' % type(self).__name__

    def bind(self, model, name, set_attribute=True):
        pass

    @property
    def column(self):
        pass

    def adapt(self, value):
        pass

    def db_value(self, value):
        pass

    def python_value(self, value):
        pass

    def to_value(self, value, case=False):
        pass

    def get_sort_key(self, ctx):
        pass

    def __sql__(self, ctx):
        return ctx.sql(self.column)

    def get_modifiers(self):
        pass

    def ddl_datatype(self, ctx):
        pass

    def ddl(self, ctx):
        pass

class AnyField(Field):
    field_type = 'ANY'

class IntegerField(Field):
    field_type = 'INT'

    def adapt(self, value):
        pass

class BigIntegerField(IntegerField):
    field_type = 'BIGINT'

class SmallIntegerField(IntegerField):
    field_type = 'SMALLINT'

class AutoField(IntegerField):
    auto_increment = True
    field_type = 'AUTO'

    def __init__(self, *args, **kwargs):
        if kwargs.get('primary_key') is False:
            raise ValueError('%s must always be a primary key.' % type(self))
        kwargs['primary_key'] = True
        super(AutoField, self).__init__(*args, **kwargs)

class BigAutoField(AutoField):
    field_type = 'BIGAUTO'

class IdentityField(AutoField):
    field_type = 'INT GENERATED BY DEFAULT AS IDENTITY'

    def __init__(self, generate_always=False, **kwargs):
        if generate_always:
            self.field_type = 'INT GENERATED ALWAYS AS IDENTITY'
        super(IdentityField, self).__init__(**kwargs)

class PrimaryKeyField(AutoField):

    def __init__(self, *args, **kwargs):
        __deprecated__('"PrimaryKeyField" has been renamed to "AutoField". Please update your code accordingly as this will be completely removed in a subsequent release.')
        super(PrimaryKeyField, self).__init__(*args, **kwargs)

class FloatField(Field):
    field_type = 'FLOAT'

    def adapt(self, value):
        pass

class DoubleField(FloatField):
    field_type = 'DOUBLE'

class DecimalField(Field):
    field_type = 'DECIMAL'

    def __init__(self, max_digits=10, decimal_places=5, auto_round=False, rounding=None, *args, **kwargs):
        self.max_digits = max_digits
        self.decimal_places = decimal_places
        self.auto_round = auto_round
        self.rounding = rounding or decimal.DefaultContext.rounding
        self._exp = decimal.Decimal(10) ** (-self.decimal_places)
        super(DecimalField, self).__init__(*args, **kwargs)

    def get_modifiers(self):
        pass

    def db_value(self, value):
        pass

    def python_value(self, value):
        pass

class _StringField(Field):

    def adapt(self, value):
        pass

    def __add__(self, other):
        return StringExpression(self, OP.CONCAT, other)

    def __radd__(self, other):
        return StringExpression(other, OP.CONCAT, self)

class CharField(_StringField):
    field_type = 'VARCHAR'

    def __init__(self, max_length=255, *args, **kwargs):
        self.max_length = max_length
        super(CharField, self).__init__(*args, **kwargs)

    def get_modifiers(self):
        pass

class FixedCharField(CharField):
    field_type = 'CHAR'

    def python_value(self, value):
        pass

class TextField(_StringField):
    field_type = 'TEXT'

class FieldDatabaseHook(object):

    def _db_hook(self, database):
        pass

    def bind(self, model, name, set_attribute=True):
        pass

class BlobField(FieldDatabaseHook, Field):
    field_type = 'BLOB'

    def _db_hook(self, database):
        pass

    def db_value(self, value):
        pass

class BitField(BitwiseMixin, BigIntegerField):

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('default', 0)
        super(BitField, self).__init__(*args, **kwargs)
        self.__current_flag = 1

    def flag(self, value=None):
        pass

class BigBitFieldData(object):

    def __init__(self, instance, name):
        self.instance = instance
        self.name = name
        value = self.instance.__data__.get(self.name)
        if not value:
            value = bytearray()
        elif not isinstance(value, bytearray):
            value = bytearray(value)
        self._buffer = self.instance.__data__[self.name] = value

    def clear(self):
        pass

    def _ensure_length(self, idx):
        pass

    def set_bit(self, idx):
        pass

    def clear_bit(self, idx):
        pass

    def toggle_bit(self, idx):
        pass

    def is_set(self, idx):
        pass
    __getitem__ = is_set

    def __setitem__(self, item, value):
        self.set_bit(item) if value else self.clear_bit(item)
    __delitem__ = clear_bit

    def __len__(self):
        return len(self._buffer)

    def _get_compatible_data(self, other):
        pass

    def _bitwise_op(self, other, op):
        pass

    def __and__(self, other):
        return self._bitwise_op(other, operator.and_)

    def __or__(self, other):
        return self._bitwise_op(other, operator.or_)

    def __xor__(self, other):
        return self._bitwise_op(other, operator.xor)

    def __iter__(self):
        for b in self._buffer:
            for j in range(8):
                yield (1 if b & 1 << j else 0)

    def __repr__(self):
        return repr(self._buffer)
    if sys.version_info[0] < 3:

        def __str__(self):
            return bytes(self._buffer)
    else:

        def __bytes__(self):
            return bytes(self._buffer)

class BigBitFieldAccessor(FieldAccessor):

    def __get__(self, instance, instance_type=None):
        if instance is None:
            return self.field
        return BigBitFieldData(instance, self.name)

    def __set__(self, instance, value):
        if isinstance(value, memoryview):
            value = value.tobytes()
        elif isinstance(value, bytearray):
            value = bytes(value)
        elif isinstance(value, BigBitFieldData):
            value = bytes(value._buffer)
        elif isinstance(value, str):
            value = value.encode('utf-8')
        elif not isinstance(value, bytes):
            raise ValueError('Value must be either a bytes, memoryview or BigBitFieldData instance.')
        super(BigBitFieldAccessor, self).__set__(instance, value)

class BigBitField(BlobField):
    accessor_class = BigBitFieldAccessor

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('default', bytes)
        super(BigBitField, self).__init__(*args, **kwargs)

    def db_value(self, value):
        pass

class UUIDField(Field):
    field_type = 'UUID'

    def db_value(self, value):
        pass

    def python_value(self, value):
        pass

class BinaryUUIDField(BlobField):
    field_type = 'UUIDB'

    def db_value(self, value):
        pass

    def python_value(self, value):
        pass

def _date_part(date_part):
    pass

def format_date_time(value, formats, post_process=None):
    pass

def simple_date_time(value):
    pass

class _BaseFormattedField(Field):
    formats = None

    def __init__(self, formats=None, *args, **kwargs):
        if formats is not None:
            self.formats = formats
        super(_BaseFormattedField, self).__init__(*args, **kwargs)

class DateTimeField(_BaseFormattedField):
    field_type = 'DATETIME'
    formats = ['%Y-%m-%d %H:%M:%S.%f', '%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M:%S.%f%z', '%Y-%m-%d %H:%M:%S%z', '%Y-%m-%d']

    def adapt(self, value):
        pass

    def to_timestamp(self):
        pass

    def truncate(self, part):
        pass
    year = property(_date_part('year'))
    month = property(_date_part('month'))
    day = property(_date_part('day'))
    hour = property(_date_part('hour'))
    minute = property(_date_part('minute'))
    second = property(_date_part('second'))

class DateField(_BaseFormattedField):
    field_type = 'DATE'
    formats = ['%Y-%m-%d', '%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M:%S.%f']

    def adapt(self, value):
        pass

    def to_timestamp(self):
        pass

    def truncate(self, part):
        pass
    year = property(_date_part('year'))
    month = property(_date_part('month'))
    day = property(_date_part('day'))

class TimeField(_BaseFormattedField):
    field_type = 'TIME'
    formats = ['%H:%M:%S.%f', '%H:%M:%S', '%H:%M', '%Y-%m-%d %H:%M:%S.%f', '%Y-%m-%d %H:%M:%S']

    def adapt(self, value):
        pass
    hour = property(_date_part('hour'))
    minute = property(_date_part('minute'))
    second = property(_date_part('second'))

def _timestamp_date_part(date_part):
    pass

class TimestampField(BigIntegerField):
    valid_resolutions = [10 ** i for i in range(7)]

    def __init__(self, *args, **kwargs):
        self.resolution = kwargs.pop('resolution', None)
        if not self.resolution:
            self.resolution = 1
        elif self.resolution in range(2, 7):
            self.resolution = 10 ** self.resolution
        elif self.resolution not in self.valid_resolutions:
            raise ValueError('TimestampField resolution must be one of: %s' % ', '.join((str(i) for i in self.valid_resolutions)))
        self.ticks_to_microsecond = 1000000 // self.resolution
        self.utc = kwargs.pop('utc', False) or False
        dflt = utcnow if self.utc else datetime.datetime.now
        kwargs.setdefault('default', dflt)
        super(TimestampField, self).__init__(*args, **kwargs)

    def local_to_utc(self, dt):
        pass

    def utc_to_local(self, dt):
        pass

    def get_timestamp(self, value):
        pass

    def db_value(self, value):
        pass

    def python_value(self, value):
        pass

    def from_timestamp(self):
        pass
    year = property(_timestamp_date_part('year'))
    month = property(_timestamp_date_part('month'))
    day = property(_timestamp_date_part('day'))
    hour = property(_timestamp_date_part('hour'))
    minute = property(_timestamp_date_part('minute'))
    second = property(_timestamp_date_part('second'))

class IPField(BigIntegerField):

    def db_value(self, val):
        pass

    def python_value(self, val):
        pass

class BooleanField(Field):
    field_type = 'BOOL'
    adapt = bool

class BareField(Field):

    def __init__(self, adapt=None, *args, **kwargs):
        super(BareField, self).__init__(*args, **kwargs)
        if adapt is not None:
            self.adapt = adapt

    def ddl_datatype(self, ctx):
        pass

class ForeignKeyField(Field):
    accessor_class = ForeignKeyAccessor
    backref_accessor_class = BackrefAccessor

    def __init__(self, model, field=None, backref=None, on_delete=None, on_update=None, deferrable=None, _deferred=None, rel_model=None, to_field=None, object_id_name=None, lazy_load=True, constraint_name=None, related_name=None, *args, **kwargs):
        kwargs.setdefault('index', True)
        super(ForeignKeyField, self).__init__(*args, **kwargs)
        if rel_model is not None:
            __deprecated__('"rel_model" has been deprecated in favor of "model" for ForeignKeyField objects.')
            model = rel_model
        if to_field is not None:
            __deprecated__('"to_field" has been deprecated in favor of "field" for ForeignKeyField objects.')
            field = to_field
        if related_name is not None:
            __deprecated__('"related_name" has been deprecated in favor of "backref" for Field objects.')
            backref = related_name
        self._is_self_reference = model == 'self'
        self.rel_model = model
        self.rel_field = field
        self.declared_backref = backref
        self.backref = None
        self.on_delete = on_delete
        self.on_update = on_update
        self.deferrable = deferrable
        self.deferred = _deferred
        self.object_id_name = object_id_name
        self.lazy_load = lazy_load
        self.constraint_name = constraint_name

    @property
    def field_type(self):
        pass

    def get_modifiers(self):
        pass

    def get_constraint_name(self):
        pass

    def adapt(self, value):
        pass

    def db_value(self, value):
        pass

    def python_value(self, value):
        pass

    def bind(self, model, name, set_attribute=True):
        pass

    def foreign_key_constraint(self, explicit_name=False):
        pass

    def __getattr__(self, attr):
        if attr.startswith('__'):
            raise AttributeError('Cannot look-up non-existant "__" methods.')
        if attr in self.rel_model._meta.fields:
            return self.rel_model._meta.fields[attr]
        raise AttributeError('Foreign-key has no attribute %s, nor is it a valid field on the related model.' % attr)

class DeferredForeignKey(Field):
    _unresolved = set()

    def __init__(self, rel_model_name, **kwargs):
        self.field_kwargs = kwargs
        self.rel_model_name = rel_model_name.lower()
        DeferredForeignKey._unresolved.add(self)
        super(DeferredForeignKey, self).__init__(column_name=kwargs.get('column_name'), null=kwargs.get('null'), primary_key=kwargs.get('primary_key'))
    __hash__ = object.__hash__

    def __deepcopy__(self, memo=None):
        return DeferredForeignKey(self.rel_model_name, **self.field_kwargs)

    def set_model(self, rel_model):
        pass

    @staticmethod
    def resolve(model_cls):
        pass

class DeferredThroughModel(object):

    def __init__(self):
        self._refs = []

    def set_field(self, model, field, name):
        pass

    def set_model(self, through_model):
        pass

class MetaField(Field):
    column_name = default = model = name = None
    primary_key = False

class ManyToManyFieldAccessor(FieldAccessor):

    def __init__(self, model, field, name):
        super(ManyToManyFieldAccessor, self).__init__(model, field, name)
        self.model = field.model
        self.rel_model = field.rel_model
        self.through_model = field.through_model
        src_fks = self.through_model._meta.model_refs[self.model]
        dest_fks = self.through_model._meta.model_refs[self.rel_model]
        if not src_fks:
            raise ValueError('Cannot find foreign-key to "%s" on "%s" model.' % (self.model, self.through_model))
        elif not dest_fks:
            raise ValueError('Cannot find foreign-key to "%s" on "%s" model.' % (self.rel_model, self.through_model))
        self.src_fk = src_fks[0]
        self.dest_fk = dest_fks[0]

    def __get__(self, instance, instance_type=None, force_query=False):
        if instance is not None:
            if not force_query and self.src_fk.backref != '+':
                backref = getattr(instance, self.src_fk.backref)
                if isinstance(backref, list):
                    return [getattr(obj, self.dest_fk.name) for obj in backref]
            src_id = getattr(instance, self.src_fk.rel_field.name)
            if src_id is None and self.field._prevent_unsaved:
                raise ValueError('Cannot get many-to-many "%s" for unsaved instance "%s".' % (self.field, instance))
            return ManyToManyQuery(instance, self, self.rel_model).join(self.through_model).join(self.model).where(self.src_fk == src_id)
        return self.field

    def __set__(self, instance, value):
        src_id = getattr(instance, self.src_fk.rel_field.name)
        if src_id is None and self.field._prevent_unsaved:
            raise ValueError('Cannot set many-to-many "%s" for unsaved instance "%s".' % (self.field, instance))
        query = self.__get__(instance, force_query=True)
        query.add(value, clear_existing=True)

class ManyToManyField(MetaField):
    accessor_class = ManyToManyFieldAccessor

    def __init__(self, model, backref=None, through_model=None, on_delete=None, on_update=None, prevent_unsaved=True, _is_backref=False):
        if through_model is not None:
            if not (isinstance(through_model, DeferredThroughModel) or is_model(through_model)):
                raise TypeError('Unexpected value for through_model. Expected Model or DeferredThroughModel.')
            if not _is_backref and (on_delete is not None or on_update is not None):
                raise ValueError('Cannot specify on_delete or on_update when through_model is specified.')
        self.rel_model = model
        self.backref = backref
        self._through_model = through_model
        self._on_delete = on_delete
        self._on_update = on_update
        self._prevent_unsaved = prevent_unsaved
        self._is_backref = _is_backref

    def _get_descriptor(self):
        pass

    def bind(self, model, name, set_attribute=True):
        pass

    def get_models(self):
        pass

    @property
    def through_model(self):
        pass

    @through_model.setter
    def through_model(self, value):
        pass

    def _create_through_model(self):
        pass

    def get_through_model(self):
        pass

class VirtualField(MetaField):
    field_class = None

    def __init__(self, field_class=None, *args, **kwargs):
        Field = field_class if field_class is not None else self.field_class
        self.field_instance = Field() if Field is not None else None
        super(VirtualField, self).__init__(*args, **kwargs)

    def db_value(self, value):
        pass

    def python_value(self, value):
        pass

    def bind(self, model, name, set_attribute=True):
        pass

class CompositeKey(MetaField):
    sequence = None

    def __init__(self, *field_names):
        self.field_names = field_names
        self._safe_field_names = None

    @property
    def safe_field_names(self):
        pass

    def __get__(self, instance, instance_type=None):
        if instance is not None:
            return tuple([getattr(instance, f) for f in self.safe_field_names])
        return self

    def __set__(self, instance, value):
        if not isinstance(value, (list, tuple)):
            raise TypeError('A list or tuple must be used to set the value of a composite primary key.')
        if len(value) != len(self.field_names):
            raise ValueError('The length of the value must equal the number of columns of the composite primary key.')
        for idx, field_value in enumerate(value):
            setattr(instance, self.field_names[idx], field_value)

    def __eq__(self, other):
        expressions = [self.model._meta.fields[field] == value for field, value in zip(self.field_names, other)]
        return reduce(operator.and_, expressions)

    def __ne__(self, other):
        return ~(self == other)

    def __hash__(self):
        return hash((self.model.__name__, self.field_names))

    def __sql__(self, ctx):
        parens = ctx.scope != SCOPE_SOURCE
        return ctx.sql(NodeList([self.model._meta.fields[field] for field in self.field_names], ', ', parens))

    def bind(self, model, name, set_attribute=True):
        pass

class _SortedFieldList(object):
    __slots__ = ('_keys', '_items')

    def __init__(self):
        self._keys = []
        self._items = []

    def __getitem__(self, i):
        return self._items[i]

    def __iter__(self):
        return iter(self._items)

    def __contains__(self, item):
        k = item._sort_key
        i = bisect_left(self._keys, k)
        j = bisect_right(self._keys, k)
        return item in self._items[i:j]

    def index(self, field):
        pass

    def insert(self, item):
        pass

    def remove(self, item):
        pass

class SchemaManager(object):

    def __init__(self, model, database=None, **context_options):
        self.model = model
        self._database = database
        context_options.setdefault('scope', SCOPE_VALUES)
        self.context_options = context_options

    @property
    def database(self):
        pass

    @database.setter
    def database(self, value):
        pass

    def _create_context(self):
        pass

    def _create_table(self, safe=True, **options):
        pass

    def _create_table_option_sql(self, options):
        pass

    def create_table(self, safe=True, **options):
        pass

    def _create_table_as(self, table_name, query, safe=True, **meta):
        pass

    def create_table_as(self, table_name, query, safe=True, **meta):
        pass

    def _drop_table(self, safe=True, **options):
        pass

    def drop_table(self, safe=True, **options):
        pass

    def _truncate_table(self, restart_identity=False, cascade=False):
        pass

    def truncate_table(self, restart_identity=False, cascade=False):
        pass

    def _create_indexes(self, safe=True):
        pass

    def _create_index(self, index, safe=True):
        pass

    def create_indexes(self, safe=True):
        pass

    def _drop_indexes(self, safe=True):
        pass

    def _drop_index(self, index, safe):
        pass

    def drop_indexes(self, safe=True):
        pass

    def _check_sequences(self, field):
        pass

    def _sequence_for_field(self, field):
        pass

    def _create_sequence(self, field):
        pass

    def create_sequence(self, field):
        pass

    def _drop_sequence(self, field):
        pass

    def drop_sequence(self, field):
        pass

    def _create_foreign_key(self, field):
        pass

    def create_foreign_key(self, field):
        pass

    def create_sequences(self):
        pass

    def create_all(self, safe=True, **table_options):
        pass

    def drop_sequences(self):
        pass

    def drop_all(self, safe=True, drop_sequences=True, **options):
        pass

class Metadata(object):

    def __init__(self, model, database=None, table_name=None, indexes=None, primary_key=None, constraints=None, schema=None, only_save_dirty=False, depends_on=None, options=None, db_table=None, table_function=None, table_settings=None, without_rowid=False, temporary=False, strict_tables=None, legacy_table_names=True, **kwargs):
        if db_table is not None:
            __deprecated__('"db_table" has been deprecated in favor of "table_name" for Models.')
            table_name = db_table
        self.model = model
        self.database = database
        self.fields = {}
        self.columns = {}
        self.combined = {}
        self._sorted_field_list = _SortedFieldList()
        self.sorted_fields = []
        self.sorted_field_names = []
        self.defaults = {}
        self._default_by_name = {}
        self._default_dict = {}
        self._default_callables = {}
        self._default_callable_list = []
        self.name = model.__name__.lower()
        self.table_function = table_function
        self.legacy_table_names = legacy_table_names
        if not table_name:
            table_name = self.table_function(model) if self.table_function else self.make_table_name()
        self.table_name = table_name
        self._table = None
        self.indexes = list(indexes) if indexes else []
        self.constraints = constraints
        self._schema = schema
        self.primary_key = primary_key
        self.composite_key = self.auto_increment = None
        self.only_save_dirty = only_save_dirty
        self.depends_on = depends_on
        self.table_settings = table_settings
        self.without_rowid = without_rowid
        self.strict_tables = strict_tables
        self.temporary = temporary
        self.refs = {}
        self.backrefs = {}
        self.model_refs = collections.defaultdict(list)
        self.model_backrefs = collections.defaultdict(list)
        self.manytomany = {}
        self.options = options or {}
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._additional_keys = set(kwargs.keys())
        self._db_hooks = []

    def make_table_name(self):
        pass

    def model_graph(self, refs=True, backrefs=True, depth_first=True):
        pass

    def add_ref(self, field):
        pass

    def remove_ref(self, field):
        pass

    def add_manytomany(self, field):
        pass

    def remove_manytomany(self, field):
        pass

    @property
    def table(self):
        pass

    @table.setter
    def table(self, value):
        pass

    @table.deleter
    def table(self):
        pass

    @property
    def schema(self):
        pass

    @schema.setter
    def schema(self, value):
        pass

    @property
    def entity(self):
        pass

    def _update_sorted_fields(self):
        pass

    def get_rel_for_model(self, model):
        pass

    def add_field(self, field_name, field, set_attribute=True):
        pass

    def remove_field(self, field_name):
        pass

    def set_primary_key(self, name, field):
        pass

    def get_primary_keys(self):
        pass

    def get_default_dict(self):
        pass

    def fields_to_index(self):
        pass

    def set_database(self, database):
        pass

    def set_table_name(self, table_name):
        pass

class SubclassAwareMetadata(Metadata):
    models = []

    def __init__(self, model, *args, **kwargs):
        super(SubclassAwareMetadata, self).__init__(model, *args, **kwargs)
        self.models.append(model)

    def map_models(self, fn):
        pass

class DoesNotExist(Exception):
    pass

class ModelBase(type):
    inheritable = set(['constraints', 'database', 'indexes', 'primary_key', 'options', 'schema', 'table_function', 'temporary', 'only_save_dirty', 'legacy_table_names', 'table_settings', 'strict_tables'])

    def __new__(cls, name, bases, attrs, **kwargs):
        if name == MODEL_BASE or bases[0].__name__ == MODEL_BASE:
            return super(ModelBase, cls).__new__(cls, name, bases, attrs, **kwargs)
        meta_options = {}
        meta = attrs.pop('Meta', None)
        if meta:
            for k, v in meta.__dict__.items():
                if not k.startswith('_'):
                    meta_options[k] = v
        pk = getattr(meta, 'primary_key', None)
        pk_name = parent_pk = None
        for b in bases:
            if not hasattr(b, '_meta'):
                continue
            base_meta = b._meta
            if parent_pk is None:
                parent_pk = deepcopy(base_meta.primary_key)
            all_inheritable = cls.inheritable | base_meta._additional_keys
            for k in base_meta.__dict__:
                if k in all_inheritable and k not in meta_options:
                    meta_options[k] = base_meta.__dict__[k]
            meta_options.setdefault('database', base_meta.database)
            meta_options.setdefault('schema', base_meta.schema)
            for k, v in b.__dict__.items():
                if k in attrs:
                    continue
                if isinstance(v, FieldAccessor) and (not v.field.primary_key):
                    attrs[k] = deepcopy(v.field)
        sopts = meta_options.pop('schema_options', None) or {}
        Meta = meta_options.get('model_metadata_class', Metadata)
        Schema = meta_options.get('schema_manager_class', SchemaManager)
        cls = super(ModelBase, cls).__new__(cls, name, bases, attrs, **kwargs)
        cls.__data__ = cls.__rel__ = None
        cls._meta = Meta(cls, **meta_options)
        cls._schema = Schema(cls, **sopts)
        fields = []
        for key, value in cls.__dict__.items():
            if isinstance(value, Field):
                if value.primary_key and pk:
                    raise ValueError('over-determined primary key %s.' % name)
                elif value.primary_key:
                    pk, pk_name = (value, key)
                else:
                    fields.append((key, value))
        if pk is None:
            if parent_pk is not False:
                pk, pk_name = (parent_pk, parent_pk.name) if parent_pk is not None else (AutoField(), 'id')
            else:
                pk = False
        elif isinstance(pk, CompositeKey):
            pk_name = '__composite_key__'
            cls._meta.composite_key = True
        if pk is not False:
            cls._meta.set_primary_key(pk_name, pk)
        for name, field in fields:
            cls._meta.add_field(name, field)
        if hasattr(cls, '__str__') and '__repr__' not in attrs:
            setattr(cls, '__repr__', lambda self: '<%s: %s>' % (cls.__name__, self.__str__()))
        exc_name = '%sDoesNotExist' % cls.__name__
        exc_attrs = {'__module__': cls.__module__}
        exception_class = type(exc_name, (DoesNotExist,), exc_attrs)
        cls.DoesNotExist = exception_class
        cls.validate_model()
        DeferredForeignKey.resolve(cls)
        return cls

    def __repr__(self):
        return '<Model: %s>' % self.__name__

    def __iter__(self):
        return iter(self.select())

    def __getitem__(self, key):
        return self.get_by_id(key)

    def __setitem__(self, key, value):
        self.set_by_id(key, value)

    def __delitem__(self, key):
        self.delete_by_id(key)

    def __contains__(self, key):
        try:
            self.get_by_id(key)
        except self.DoesNotExist:
            return False
        else:
            return True

    def __len__(self):
        return self.select().count()

    def __bool__(self):
        return True
    __nonzero__ = __bool__

    def __sql__(self, ctx):
        return ctx.sql(self._meta.table)

class _BoundModelsContext(object):

    def __init__(self, models, database, bind_refs, bind_backrefs):
        self.models = models
        self.database = database
        self.bind_refs = bind_refs
        self.bind_backrefs = bind_backrefs

    def __enter__(self):
        self._orig_database = []
        for model in self.models:
            self._orig_database.append(model._meta.database)
            model.bind(self.database, self.bind_refs, self.bind_backrefs, _exclude=set(self.models))
        return self.models

    def __exit__(self, exc_type, exc_val, exc_tb):
        for model, db in zip(self.models, self._orig_database):
            model.bind(db, self.bind_refs, self.bind_backrefs, _exclude=set(self.models))

class Model(with_metaclass(ModelBase, Node)):

    def __init__(self, *args, **kwargs):
        if kwargs.pop('__no_default__', None):
            self.__data__ = {}
        else:
            self.__data__ = self._meta.get_default_dict()
        self._dirty = set(self.__data__)
        self.__rel__ = {}
        for k in kwargs:
            setattr(self, k, kwargs[k])

    def __str__(self):
        return str(self._pk) if self._meta.primary_key is not False else 'n/a'

    @classmethod
    def validate_model(cls):
        pass

    @classmethod
    def alias(cls, alias=None):
        pass

    @classmethod
    def select(cls, *fields):
        pass

    @classmethod
    def _normalize_data(cls, data, kwargs):
        pass

    @classmethod
    def update(cls, __data=None, **update):
        pass

    @classmethod
    def insert(cls, __data=None, **insert):
        pass

    @classmethod
    def insert_many(cls, rows, fields=None):
        pass

    @classmethod
    def insert_from(cls, query, fields):
        pass

    @classmethod
    def replace(cls, __data=None, **insert):
        pass

    @classmethod
    def replace_many(cls, rows, fields=None):
        pass

    @classmethod
    def raw(cls, sql, *params):
        pass

    @classmethod
    def delete(cls):
        pass

    @classmethod
    def create(cls, **query):
        pass

    @classmethod
    def bulk_create(cls, model_list, batch_size=None):
        pass

    @classmethod
    def bulk_update(cls, model_list, fields, batch_size=None):
        pass

    @classmethod
    def noop(cls):
        pass

    @classmethod
    def get(cls, *query, **filters):
        pass

    @classmethod
    def get_or_none(cls, *query, **filters):
        pass

    @classmethod
    def get_by_id(cls, pk):
        pass

    @classmethod
    def set_by_id(cls, key, value):
        pass

    @classmethod
    def delete_by_id(cls, pk):
        pass

    @classmethod
    def get_or_create(cls, **kwargs):
        pass

    @classmethod
    def filter(cls, *dq_nodes, **filters):
        pass

    def get_id(self):
        pass
    _pk = property(get_id)

    @_pk.setter
    def _pk(self, value):
        pass

    def _pk_expr(self):
        pass

    def _prune_fields(self, field_dict, only):
        pass

    def _populate_unsaved_relations(self, field_dict):
        pass

    def save(self, force_insert=False, only=None):
        pass

    def is_dirty(self):
        pass

    @property
    def dirty_fields(self):
        pass

    @property
    def dirty_field_names(self):
        pass

    def dependencies(self, search_nullable=True, exclude_null_children=False):
        pass

    def delete_instance(self, recursive=False, delete_nullable=False):
        pass

    def __hash__(self):
        return hash((self.__class__, self._pk))

    def __eq__(self, other):
        return other.__class__ == self.__class__ and self._pk is not None and (self._pk == other._pk)

    def __ne__(self, other):
        return not self == other

    def __sql__(self, ctx):
        if ctx.state.converter is not None and ctx.state.is_fk_expr:
            try:
                return ctx.sql(Value(self, converter=ctx.state.converter))
            except (TypeError, ValueError):
                pass
        return ctx.sql(Value(getattr(self, self._meta.primary_key.name), converter=self._meta.primary_key.db_value))

    @classmethod
    def bind(cls, database, bind_refs=True, bind_backrefs=True, _exclude=None):
        pass

    @classmethod
    def bind_ctx(cls, database, bind_refs=True, bind_backrefs=True):
        pass

    @classmethod
    def table_exists(cls):
        pass

    @classmethod
    def create_table(cls, safe=True, **options):
        pass

    @classmethod
    def drop_table(cls, safe=True, drop_sequences=True, **options):
        pass

    @classmethod
    def truncate_table(cls, **options):
        pass

    @classmethod
    def index(cls, *fields, **kwargs):
        pass

    @classmethod
    def add_index(cls, *fields, **kwargs):
        pass

class ModelAlias(Node):
    """Provide a separate reference to a model in a query."""

    def __init__(self, model, alias=None):
        self.__dict__['model'] = model
        self.__dict__['alias'] = alias

    def __getattr__(self, attr):
        for b in (self.model,) + self.model.__bases__:
            try:
                obj = b.__dict__[attr]
                if isinstance(obj, ModelDescriptor):
                    return obj.__get__(None, self)
            except KeyError:
                continue
        model_attr = getattr(self.model, attr)
        if isinstance(model_attr, Field):
            self.__dict__[attr] = FieldAlias.create(self, model_attr)
            return self.__dict__[attr]
        return model_attr

    def __setattr__(self, attr, value):
        raise AttributeError('Cannot set attributes on model aliases.')

    def get_field_aliases(self):
        pass

    def select(self, *selection):
        pass

    def __call__(self, **kwargs):
        return self.model(**kwargs)

    def __sql__(self, ctx):
        if ctx.scope == SCOPE_VALUES:
            return ctx.sql(self.model)
        if self.alias:
            ctx.alias_manager[self] = self.alias
        if ctx.scope == SCOPE_SOURCE:
            return ctx.sql(self.model._meta.entity).literal(' AS ').sql(Entity(ctx.alias_manager[self]))
        else:
            return ctx.sql(Entity(ctx.alias_manager[self]))

class FieldAlias(Field):

    def __init__(self, source, field):
        self.source = source
        self.model = source.model
        self.field = field

    @classmethod
    def create(cls, source, field):
        pass

    def clone(self):
        pass

    def adapt(self, value):
        pass

    def python_value(self, value):
        pass

    def db_value(self, value):
        pass

    def __getattr__(self, attr):
        return self.source if attr == 'model' else getattr(self.field, attr)

    def __sql__(self, ctx):
        return ctx.sql(Column(self.source, self.field.column_name))

def sort_models(models):
    pass

class _ModelQueryHelper(object):
    default_row_type = ROW.MODEL

    def __init__(self, *args, **kwargs):
        super(_ModelQueryHelper, self).__init__(*args, **kwargs)
        if not self._database:
            self._database = self.model._meta.database

    @Node.copy
    def objects(self, constructor=None):
        pass

    def _get_cursor_wrapper(self, cursor):
        pass

    def _get_model_cursor_wrapper(self, cursor):
        pass

class ModelRaw(_ModelQueryHelper, RawQuery):

    def __init__(self, model, sql, params, **kwargs):
        self.model = model
        self._returning = ()
        super(ModelRaw, self).__init__(sql=sql, params=params, **kwargs)

    def get(self):
        pass

class BaseModelSelect(_ModelQueryHelper):

    def union_all(self, rhs):
        pass
    __add__ = union_all

    def union(self, rhs):
        pass
    __or__ = union

    def intersect(self, rhs):
        pass
    __and__ = intersect

    def except_(self, rhs):
        pass
    __sub__ = except_

    def __iter__(self):
        if not self._cursor_wrapper:
            self.execute()
        return iter(self._cursor_wrapper)

    def prefetch(self, *subqueries, **kwargs):
        pass

    def get(self, database=None):
        pass

    def get_or_none(self, database=None):
        pass

    @Node.copy
    def group_by(self, *columns):
        pass

class ModelCompoundSelectQuery(BaseModelSelect, CompoundSelectQuery):

    def __init__(self, model, *args, **kwargs):
        self.model = model
        super(ModelCompoundSelectQuery, self).__init__(*args, **kwargs)

    def _get_model_cursor_wrapper(self, cursor):
        pass

def _normalize_model_select(fields_or_models):
    pass

class ModelSelect(BaseModelSelect, Select):

    def __init__(self, model, fields_or_models, is_default=False):
        self.model = self._join_ctx = model
        self._joins = {}
        self._is_default = is_default
        fields = _normalize_model_select(fields_or_models)
        super(ModelSelect, self).__init__([model], fields)

    def clone(self):
        pass

    def select(self, *fields_or_models):
        pass

    def select_extend(self, *columns):
        pass

    def switch(self, ctx=None):
        pass

    def _get_model(self, src):
        pass

    def _normalize_join(self, src, dest, on, attr):
        pass

    def _generate_on_clause(self, src, dest, to_field=None, on=None):
        pass

    @Node.copy
    def join(self, dest, join_type=JOIN.INNER, on=None, src=None, attr=None):
        pass

    def left_outer_join(self, dest, on=None, src=None, attr=None):
        pass

    def join_from(self, src, dest, join_type=JOIN.INNER, on=None, attr=None):
        pass

    def _get_model_cursor_wrapper(self, cursor):
        pass

    def ensure_join(self, lm, rm, on=None, **join_kwargs):
        pass

    def convert_dict_to_node(self, qdict):
        pass

    def filter(self, *args, **kwargs):
        pass

    def create_table(self, name, safe=True, **meta):
        pass

    def __sql_selection__(self, ctx, is_subquery=False):
        if self._is_default and is_subquery and (len(self._returning) > 1) and (self.model._meta.primary_key is not False):
            return ctx.sql(self.model._meta.primary_key)
        return ctx.sql(CommaNodeList(self._returning))

class NoopModelSelect(ModelSelect):

    def __sql__(self, ctx):
        return self.model._meta.database.get_noop_select(ctx)

    def _get_cursor_wrapper(self, cursor):
        pass

class _ModelWriteQueryHelper(_ModelQueryHelper):

    def __init__(self, model, *args, **kwargs):
        self.model = model
        super(_ModelWriteQueryHelper, self).__init__(model, *args, **kwargs)

    def returning(self, *returning):
        pass

    def _set_table_alias(self, ctx):
        pass

class ModelUpdate(_ModelWriteQueryHelper, Update):
    pass

class ModelInsert(_ModelWriteQueryHelper, Insert):
    default_row_type = ROW.TUPLE

    def __init__(self, *args, **kwargs):
        super(ModelInsert, self).__init__(*args, **kwargs)
        if self._returning is None and self.model._meta.database is not None:
            if self.model._meta.database.returning_clause:
                self._returning = self.model._meta.get_primary_keys()

    def returning(self, *returning):
        pass

    def get_default_data(self):
        pass

    def get_default_columns(self):
        pass

class ModelDelete(_ModelWriteQueryHelper, Delete):
    pass

class ManyToManyQuery(ModelSelect):

    def __init__(self, instance, accessor, rel, *args, **kwargs):
        self._instance = instance
        self._accessor = accessor
        self._src_attr = accessor.src_fk.rel_field.name
        self._dest_attr = accessor.dest_fk.rel_field.name
        super(ManyToManyQuery, self).__init__(rel, (rel,), *args, **kwargs)

    def _id_list(self, model_or_id_list):
        pass

    def add(self, value, clear_existing=False):
        pass

    def remove(self, value):
        pass

    def clear(self):
        pass

def safe_python_value(conv_func):
    pass

class BaseModelCursorWrapper(DictCursorWrapper):

    def __init__(self, cursor, model, columns):
        super(BaseModelCursorWrapper, self).__init__(cursor)
        self.model = model
        self.select = columns or []

    def _initialize_columns(self):
        pass
    initialize = _initialize_columns

    def process_row(self, row):
        pass

class ModelDictCursorWrapper(BaseModelCursorWrapper):

    def process_row(self, row):
        pass

class ModelTupleCursorWrapper(ModelDictCursorWrapper):
    constructor = tuple

    def process_row(self, row):
        pass

class ModelNamedTupleCursorWrapper(ModelTupleCursorWrapper):

    def initialize(self):
        pass

class ModelObjectCursorWrapper(ModelDictCursorWrapper):

    def __init__(self, cursor, model, select, constructor):
        self.constructor = constructor
        self.is_model = is_model(constructor)
        super(ModelObjectCursorWrapper, self).__init__(cursor, model, select)

    def process_row(self, row):
        pass

class ModelCursorWrapper(BaseModelCursorWrapper):

    def __init__(self, cursor, model, select, from_list, joins):
        super(ModelCursorWrapper, self).__init__(cursor, model, select)
        self.from_list = from_list
        self.joins = joins

    def initialize(self):
        pass

    def process_row(self, row):
        pass

class PrefetchQuery(collections.namedtuple('_PrefetchQuery', ('query', 'fields', 'is_backref', 'rel_models', 'field_to_name', 'model'))):

    def __new__(cls, query, fields=None, is_backref=None, rel_models=None, field_to_name=None, model=None):
        if fields:
            if is_backref:
                if rel_models is None:
                    rel_models = [field.model for field in fields]
                foreign_key_attrs = [field.rel_field.name for field in fields]
            else:
                if rel_models is None:
                    rel_models = [field.rel_model for field in fields]
                foreign_key_attrs = [field.name for field in fields]
            field_to_name = list(zip(fields, foreign_key_attrs))
        model = query.model
        return super(PrefetchQuery, cls).__new__(cls, query, fields, is_backref, rel_models, field_to_name, model)

    def populate_instance(self, instance, id_map):
        pass

    def store_instance(self, instance, id_map):
        pass

def prefetch_add_subquery(sq, subqueries, prefetch_type):
    pass

def prefetch(sq, *subqueries, **kwargs):
    pass