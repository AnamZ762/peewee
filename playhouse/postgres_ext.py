import json
import logging
import uuid
from peewee import *
from peewee import ColumnBase
from peewee import Expression
from peewee import FieldDatabaseHook
from peewee import Node
from peewee import NodeList
from peewee import Psycopg2Adapter
from peewee import Psycopg3Adapter
from peewee import __exception_wrapper__
from playhouse.pool import _PooledPostgresqlDatabase
try:
    from psycopg2cffi import compat
    compat.register()
except ImportError:
    pass
try:
    from psycopg2.extras import register_hstore
except ImportError:

    def register_hstore(*args):
        pass
try:
    from psycopg.types import TypeInfo
    from psycopg.types.hstore import register_hstore as register_hstore_pg3
except ImportError:

    def register_hstore_pg3(*args):
        pass
logger = logging.getLogger('peewee')
HCONTAINS_DICT = '@>'
HCONTAINS_KEYS = '?&'
HCONTAINS_KEY = '?'
HCONTAINS_ANY_KEY = '?|'
HKEY = '->'
HUPDATE = '||'
ACONTAINS = '@>'
ACONTAINED_BY = '<@'
ACONTAINS_ANY = '&&'
TS_MATCH = '@@'
JSONB_CONTAINS = '@>'
JSONB_CONTAINED_BY = '<@'
JSONB_CONTAINS_KEY = '?'
JSONB_CONTAINS_ANY_KEY = '?|'
JSONB_CONTAINS_ALL_KEYS = '?&'
JSONB_EXISTS = '?'
JSONB_REMOVE = '-'
JSONB_PATH_REMOVE = '#-'
JSONB_PATH = '#>'

class Json(Node):
    __slots__ = ('value',)

    def __init__(self, value, dumps=None):
        self.value = value
        self.dumps = dumps or json.dumps

    def __sql__(self, ctx):
        return ctx.value(self.value, self.dumps)

class _LookupNode(ColumnBase):

    def __init__(self, node, parts):
        self.node = node
        self.parts = parts
        super(_LookupNode, self).__init__()

    def clone(self):
        pass

    def __hash__(self):
        return hash((self.__class__.__name__, id(self)))

class ObjectSlice(_LookupNode):

    @classmethod
    def create(cls, node, value):
        pass

    def __sql__(self, ctx):
        ctx.sql(self.node)
        if isinstance(self.parts, Node):
            ctx.literal('[').sql(self.parts).literal(']')
        else:
            ctx.literal('[%s]' % ':'.join([str(p + 1) if p is not None else '' for p in self.parts]))
        return ctx

    def __getitem__(self, value):
        return ObjectSlice.create(self, value)

class IndexedFieldMixin(object):
    default_index_type = 'GIN'

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('index', True)
        super(IndexedFieldMixin, self).__init__(*args, **kwargs)

class ArrayField(IndexedFieldMixin, Field):
    passthrough = True

    def __init__(self, field_class=IntegerField, field_kwargs=None, dimensions=1, convert_values=False, *args, **kwargs):
        self.__field = field_class(**field_kwargs or {})
        self.dimensions = dimensions
        self.convert_values = convert_values
        self.field_type = self.__field.field_type
        super(ArrayField, self).__init__(*args, **kwargs)

    def bind(self, model, name, set_attribute=True):
        pass

    def ddl_datatype(self, ctx):
        pass

    def db_value(self, value):
        pass

    def python_value(self, value):
        pass

    def _process(self, conv, value, dimensions):
        pass

    def __getitem__(self, value):
        return ObjectSlice.create(self, value)

    def _e(op):
        pass
    __eq__ = _e(OP.EQ)
    __ne__ = _e(OP.NE)
    __gt__ = _e(OP.GT)
    __ge__ = _e(OP.GTE)
    __lt__ = _e(OP.LT)
    __le__ = _e(OP.LTE)
    __hash__ = Field.__hash__

    def contains(self, *items):
        pass

    def contains_any(self, *items):
        pass

    def contained_by(self, *items):
        pass

class ArrayValue(Node):

    def __init__(self, field, value):
        self.field = field
        self.value = value

    def __sql__(self, ctx):
        return ctx.sql(AsIs(self.value)).literal('::').sql(self.field.ddl_datatype(ctx))

class DateTimeTZField(DateTimeField):
    field_type = 'TIMESTAMPTZ'

class HStoreField(IndexedFieldMixin, Field):
    field_type = 'HSTORE'
    __hash__ = Field.__hash__

    def __getitem__(self, key):
        return Expression(self, HKEY, Value(key))

    def keys(self):
        pass

    def values(self):
        pass

    def items(self):
        pass

    def slice(self, *args):
        pass

    def exists(self, key):
        pass

    def defined(self, key):
        pass

    def update(self, __data=None, **data):
        pass

    def delete(self, *keys):
        pass

    def contains(self, value):
        pass

    def contains_any(self, *keys):
        pass

class _JsonLookupBase(_LookupNode):

    def __init__(self, node, parts, as_json=False):
        super(_JsonLookupBase, self).__init__(node, parts)
        self._jsonb = getattr(node, '_json_type', 'jsonb') == 'jsonb'
        self._as_json = as_json

    def clone(self):
        pass

    @Node.copy
    def as_json(self, as_json=True):
        pass

    def concat(self, rhs):
        pass

    def contains(self, other):
        pass

    def contained_by(self, other):
        pass

    def contains_any(self, *keys):
        pass

    def contains_all(self, *keys):
        pass

    def has_key(self, key):
        pass

    def remove(self):
        pass

    def length(self):
        pass

    def extract(self, *path):
        pass

    def path(self, *keys):
        pass

class JsonLookup(_JsonLookupBase):

    def __getitem__(self, value):
        return JsonLookup(self.node, self.parts + [value], self._as_json)

    def __sql__(self, ctx):
        ctx.sql(self.node)
        for part in self.parts[:-1]:
            ctx.literal('->').sql(part)
        if self.parts:
            ctx.literal('->' if self._as_json else '->>').sql(self.parts[-1])
        return ctx

class JsonPath(_JsonLookupBase):

    def __sql__(self, ctx):
        return ctx.sql(self.node).literal('#>' if self._as_json else '#>>').sql(Value('{%s}' % ','.join(map(str, self.parts))))

class JSONField(FieldDatabaseHook, Field):
    field_type = 'JSON'
    _json_datatype = 'json'

    def __init__(self, dumps=None, **kwargs):
        self._dumps = dumps
        super(JSONField, self).__init__(**kwargs)

    def _db_hook(self, database):
        pass

    def db_value(self, value):
        pass

    def to_value(self, value, case=False):
        pass

    def __getitem__(self, value):
        return JsonLookup(self, [value])

    def path(self, *keys):
        pass

    def concat(self, value):
        pass

    def length(self):
        pass

    def extract(self, *path):
        pass

class BinaryJSONField(IndexedFieldMixin, JSONField):
    field_type = 'JSONB'
    _json_datatype = 'jsonb'
    __hash__ = Field.__hash__

    def _db_hook(self, database):
        pass

    def contains(self, other):
        pass

    def contained_by(self, other):
        pass

    def contains_any(self, *items):
        pass

    def contains_all(self, *items):
        pass

    def has_key(self, key):
        pass

    def remove(self, *items):
        pass

    def length(self):
        pass

    def extract(self, *path):
        pass

class TSVectorField(IndexedFieldMixin, TextField):
    field_type = 'TSVECTOR'
    __hash__ = Field.__hash__

    def match(self, query, language=None, plain=False):
        pass

def Match(field, query, language=None):
    pass

class IntervalField(Field):
    field_type = 'INTERVAL'

class FetchManyCursor(object):
    __slots__ = ('cursor', 'array_size', 'exhausted', 'iterable')

    def __init__(self, cursor, array_size=None):
        self.cursor = cursor
        self.array_size = array_size or cursor.itersize
        self.exhausted = False
        self.iterable = self.row_gen()

    def __del__(self):
        if self.cursor and (not self.cursor.closed):
            try:
                self.cursor.close()
            except Exception:
                pass

    @property
    def description(self):
        pass

    def close(self):
        pass

    def row_gen(self):
        pass

    def fetchone(self):
        pass

class ServerSideQuery(Node):

    def __init__(self, query, array_size=None):
        self.query = query
        self.array_size = array_size
        self._cursor_wrapper = None

    def __sql__(self, ctx):
        return self.query.__sql__(ctx)

    def __iter__(self):
        if self._cursor_wrapper is None:
            self._execute(self.query._database)
        return iter(self._cursor_wrapper.iterator())

    def close(self):
        pass

    def iterator(self):
        pass

    def _execute(self, database):
        pass

def ServerSide(query, array_size=None):
    pass

class _empty_object(object):
    __slots__ = ()

    def __nonzero__(self):
        return False
    __bool__ = __nonzero__

class Psycopg2ExtAdapter(Psycopg2Adapter):

    def register_hstore(self, conn):
        pass

    def server_side_cursor(self, conn):
        pass

class Psycopg3ExtAdapter(Psycopg3Adapter):

    def register_hstore(self, conn):
        pass

    def server_side_cursor(self, conn):
        pass

class PostgresqlExtDatabase(PostgresqlDatabase):
    psycopg2_adapter = Psycopg2ExtAdapter
    psycopg3_adapter = Psycopg3ExtAdapter

    def __init__(self, *args, **kwargs):
        self._register_hstore = kwargs.pop('register_hstore', False)
        self._server_side_cursors = kwargs.pop('server_side_cursors', False)
        super(PostgresqlExtDatabase, self).__init__(*args, **kwargs)

    def _connect(self):
        pass

    def cursor(self, named_cursor=None):
        pass

    def execute(self, query, named_cursor=False, array_size=None, **context_options):
        pass

    def execute_sql(self, sql, params=None, named_cursor=None):
        pass

class PooledPostgresqlExtDatabase(_PooledPostgresqlDatabase, PostgresqlExtDatabase):
    pass

class Psycopg3Database(PostgresqlExtDatabase):

    def __init__(self, *args, **kwargs):
        kwargs['prefer_psycopg3'] = True
        super(Psycopg3Database, self).__init__(*args, **kwargs)

class PooledPsycopg3Database(_PooledPostgresqlDatabase, Psycopg3Database):
    pass