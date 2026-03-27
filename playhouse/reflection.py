import datetime
import decimal
import re
import uuid
import warnings
from collections import OrderedDict
from collections import namedtuple
from inspect import isclass
from peewee import *
from peewee import _StringField
from peewee import _query_val_transform
from peewee import CommaNodeList
from peewee import SCOPE_VALUES
from peewee import make_snake_case
try:
    from pymysql.constants import FIELD_TYPE
except ImportError:
    try:
        from MySQLdb.constants import FIELD_TYPE
    except ImportError:
        FIELD_TYPE = None
try:
    from playhouse import postgres_ext
except ImportError:
    postgres_ext = None
try:
    from playhouse.cockroachdb import CockroachDatabase
except ImportError:
    CockroachDatabase = None
RESERVED_WORDS = set(['and', 'as', 'assert', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'exec', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'not', 'or', 'pass', 'print', 'raise', 'return', 'try', 'while', 'with', 'yield'])
FieldTypeMap = {'AUTO': int, 'BIGAUTO': int, 'BIGINT': int, 'BLOB': bytes, 'BOOL': bool, 'CHAR': str, 'DATE': datetime.date, 'DATETIME': datetime.datetime, 'DECIMAL': decimal.Decimal, 'DOUBLE': float, 'FLOAT': float, 'INT': int, 'SMALLINT': int, 'TEXT': str, 'TIME': datetime.time, 'UUID': uuid.UUID, 'UUIDB': bytes, 'VARCHAR': str, 'JSON': dict, 'JSONB': dict, 'TIMESTAMPTZ': datetime.datetime, 'INTERVAL': datetime.timedelta}

class UnknownField(object):
    pass

class Column(object):
    """
    Store metadata about a database column.
    """
    primary_key_types = (IntegerField, AutoField)

    def __init__(self, name, field_class, raw_column_type, nullable, primary_key=False, column_name=None, index=False, unique=False, default=None, extra_parameters=None):
        self.name = name
        self.field_class = field_class
        self.raw_column_type = raw_column_type
        self.nullable = nullable
        self.primary_key = primary_key
        self.column_name = column_name
        self.index = index
        self.unique = unique
        self.default = default
        self.extra_parameters = extra_parameters
        self.rel_model = None
        self.related_name = None
        self.to_field = None

    def __repr__(self):
        attrs = ['field_class', 'raw_column_type', 'nullable', 'primary_key', 'column_name']
        keyword_args = ', '.join(('%s=%s' % (attr, getattr(self, attr)) for attr in attrs))
        return 'Column(%s, %s)' % (self.name, keyword_args)

    def get_field_parameters(self):
        pass

    def is_primary_key(self):
        pass

    def is_foreign_key(self):
        pass

    def is_self_referential_fk(self):
        pass

    def set_foreign_key(self, foreign_key, model_names, dest=None, related_name=None):
        pass

    def get_field(self):
        pass

class Metadata(object):
    column_map = {}
    extension_import = ''

    def __init__(self, database):
        self.database = database
        self.requires_extension = False

    def execute(self, sql, *params):
        pass

    def get_columns(self, table, schema=None):
        pass

    def get_column_types(self, table, schema=None):
        pass

    def _clean_default(self, field_class, default):
        pass

    def get_foreign_keys(self, table, schema=None):
        pass

    def get_primary_keys(self, table, schema=None):
        pass

    def get_indexes(self, table, schema=None):
        pass

class PostgresqlMetadata(Metadata):
    column_map = {16: BooleanField, 17: BlobField, 20: BigIntegerField, 21: SmallIntegerField, 23: IntegerField, 25: TextField, 700: FloatField, 701: DoubleField, 1042: CharField, 1043: CharField, 1082: DateField, 1114: DateTimeField, 1184: DateTimeField, 1083: TimeField, 1266: TimeField, 1700: DecimalField, 2950: UUIDField}
    array_types = {1000: BooleanField, 1001: BlobField, 1005: SmallIntegerField, 1007: IntegerField, 1009: TextField, 1014: CharField, 1015: CharField, 1016: BigIntegerField, 1115: DateTimeField, 1182: DateField, 1183: TimeField, 2951: UUIDField}
    extension_import = 'from playhouse.postgres_ext import *'

    def __init__(self, database):
        super(PostgresqlMetadata, self).__init__(database)
        if postgres_ext is not None:
            cursor = self.execute('select oid, typname, format_type(oid, NULL) from pg_type;')
            results = cursor.fetchall()
            for oid, typname, formatted_type in results:
                if typname == 'json':
                    self.column_map[oid] = postgres_ext.JSONField
                elif typname == 'jsonb':
                    self.column_map[oid] = postgres_ext.BinaryJSONField
                elif typname == 'hstore':
                    self.column_map[oid] = postgres_ext.HStoreField
                elif typname == 'tsvector':
                    self.column_map[oid] = postgres_ext.TSVectorField
            for oid in self.array_types:
                self.column_map[oid] = postgres_ext.ArrayField

    def get_column_types(self, table, schema):
        pass

    def get_columns(self, table, schema=None):
        pass

    def get_foreign_keys(self, table, schema=None):
        pass

    def get_primary_keys(self, table, schema=None):
        pass

    def get_indexes(self, table, schema=None):
        pass

class CockroachDBMetadata(PostgresqlMetadata):
    column_map = PostgresqlMetadata.column_map.copy()
    column_map[20] = IntegerField
    array_types = PostgresqlMetadata.array_types.copy()
    array_types[1016] = IntegerField
    extension_import = 'from playhouse.cockroachdb import *'

    def __init__(self, database):
        Metadata.__init__(self, database)
        self.requires_extension = True
        if postgres_ext is not None:
            cursor = self.execute('select oid, typname, format_type(oid, NULL) from pg_type;')
            results = cursor.fetchall()
            for oid, typname, formatted_type in results:
                if typname == 'jsonb':
                    self.column_map[oid] = postgres_ext.BinaryJSONField
            for oid in self.array_types:
                self.column_map[oid] = postgres_ext.ArrayField

class MySQLMetadata(Metadata):
    if FIELD_TYPE is None:
        column_map = {}
    else:
        column_map = {FIELD_TYPE.BLOB: TextField, FIELD_TYPE.CHAR: CharField, FIELD_TYPE.DATE: DateField, FIELD_TYPE.DATETIME: DateTimeField, FIELD_TYPE.DECIMAL: DecimalField, FIELD_TYPE.DOUBLE: FloatField, FIELD_TYPE.FLOAT: FloatField, FIELD_TYPE.INT24: IntegerField, FIELD_TYPE.LONG_BLOB: TextField, FIELD_TYPE.LONG: IntegerField, FIELD_TYPE.LONGLONG: BigIntegerField, FIELD_TYPE.MEDIUM_BLOB: TextField, FIELD_TYPE.NEWDECIMAL: DecimalField, FIELD_TYPE.SHORT: IntegerField, FIELD_TYPE.STRING: CharField, FIELD_TYPE.TIMESTAMP: DateTimeField, FIELD_TYPE.TIME: TimeField, FIELD_TYPE.TINY_BLOB: TextField, FIELD_TYPE.TINY: IntegerField, FIELD_TYPE.VAR_STRING: CharField}

    def __init__(self, database, **kwargs):
        if 'password' in kwargs:
            kwargs['passwd'] = kwargs.pop('password')
        super(MySQLMetadata, self).__init__(database, **kwargs)

    def get_column_types(self, table, schema=None):
        pass

class SqliteMetadata(Metadata):
    column_map = {'bigint': BigIntegerField, 'blob': BlobField, 'bool': BooleanField, 'boolean': BooleanField, 'char': CharField, 'date': DateField, 'datetime': DateTimeField, 'decimal': DecimalField, 'float': FloatField, 'integer': IntegerField, 'integer unsigned': IntegerField, 'int': IntegerField, 'long': BigIntegerField, 'numeric': DecimalField, 'real': FloatField, 'smallinteger': IntegerField, 'smallint': IntegerField, 'smallint unsigned': IntegerField, 'text': TextField, 'time': TimeField, 'varchar': CharField}
    begin = '(?:["\\[\\(]+)?'
    end = '(?:["\\]\\)]+)?'
    re_foreign_key = '(?:FOREIGN KEY\\s*)?{begin}(.+?){end}\\s+(?:.+\\s+)?references\\s+{begin}(.+?){end}\\s*\\(["|\\[]?(.+?)["|\\]]?\\)'.format(begin=begin, end=end)
    re_varchar = '^\\s*(?:var)?char\\s*\\(\\s*(\\d+)\\s*\\)\\s*$'

    def _map_col(self, column_type):
        pass

    def get_column_types(self, table, schema=None):
        pass
_DatabaseMetadata = namedtuple('_DatabaseMetadata', ('columns', 'primary_keys', 'foreign_keys', 'model_names', 'indexes'))

class DatabaseMetadata(_DatabaseMetadata):

    def multi_column_indexes(self, table):
        pass

    def column_indexes(self, table):
        pass

class Introspector(object):
    pk_classes = [AutoField, IntegerField]

    def __init__(self, metadata, schema=None):
        self.metadata = metadata
        self.schema = schema

    def __repr__(self):
        return '<Introspector: %s>' % self.metadata.database

    @classmethod
    def from_database(cls, database, schema=None):
        pass

    def get_database_class(self):
        pass

    def get_database_name(self):
        pass

    def get_database_kwargs(self):
        pass

    def get_additional_imports(self):
        pass

    def make_model_name(self, table, snake_case=True):
        pass

    def make_column_name(self, column, is_foreign_key=False, snake_case=True):
        pass

    def introspect(self, table_names=None, literal_column_names=False, include_views=False, snake_case=True):
        pass

    def generate_models(self, skip_invalid=False, table_names=None, literal_column_names=False, bare_fields=False, include_views=False):
        pass

def introspect(database, schema=None):
    pass

def generate_models(database, schema=None, **options):
    pass

def print_model(model, indexes=True, inline_indexes=False):
    pass

def get_table_sql(model):
    pass

def print_table_sql(model):
    pass