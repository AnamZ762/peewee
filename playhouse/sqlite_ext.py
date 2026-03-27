import json
import re
import sys
import warnings
from peewee import *
from peewee import ColumnBase
from peewee import EnclosedNodeList
from peewee import Entity
from peewee import Expression
from peewee import Insert
from peewee import Node
from peewee import NodeList
from peewee import OP
from peewee import VirtualField
from peewee import merge_dict
from peewee import sqlite3
from playhouse.sqlite_udf import JSON
from playhouse.sqlite_udf import RANK
from playhouse.sqlite_udf import register_udf_groups
FTS3_MATCHINFO = 'pcx'
FTS4_MATCHINFO = 'pcnalx'
if sqlite3 is not None:
    FTS_VERSION = 4 if sqlite3.sqlite_version_info[:3] >= (3, 7, 4) else 3
else:
    FTS_VERSION = 3
FTS5_MIN_SQLITE_VERSION = (3, 9, 0)

class RowIDField(AutoField):
    auto_increment = True
    column_name = name = required_name = 'rowid'

    def bind(self, model, name, *args):
        pass

class DocIDField(RowIDField):
    column_name = name = required_name = 'docid'

class AutoIncrementField(AutoField):

    def ddl(self, ctx):
        pass

class TDecimalField(DecimalField):
    field_type = 'TEXT'

    def get_modifiers(self):
        pass

class ISODateTimeField(DateTimeField):
    formats = ['%Y-%m-%dT%H:%M:%S.%f%z', '%Y-%m-%dT%H:%M:%S%z', '%Y-%m-%dT%H:%M:%S.%f', '%Y-%m-%dT%H:%M:%S', '%Y-%m-%d']

    def db_value(self, value):
        pass

class JSONPath(ColumnBase):

    def __init__(self, field, path=None):
        super(JSONPath, self).__init__()
        self._field = field
        self._path = path or ()

    def _converter(self, value):
        pass

    @property
    def path(self):
        pass

    def __getitem__(self, idx):
        if isinstance(idx, int) or idx == '#':
            item = '[%s]' % idx
        else:
            item = '.%s' % idx
        return type(self)(self._field, self._path + (item,))

    def append(self, value, as_json=None):
        pass

    def _json_operation(self, func, value, as_json=None):
        pass

    def insert(self, value, as_json=None):
        pass

    def set(self, value, as_json=None):
        pass

    def replace(self, value, as_json=None):
        pass

    def update(self, value):
        pass

    def remove(self):
        pass

    def json_type(self):
        pass

    def length(self):
        pass

    def children(self):
        pass

    def tree(self):
        pass

    def __sql__(self, ctx):
        return ctx.sql(fn.json_extract(self._field, self.path) if self._path else self._field)

class JSONBPath(JSONPath):

    def append(self, value, as_json=None):
        pass

    def _json_operation(self, func, value, as_json=None):
        pass

    def insert(self, value, as_json=None):
        pass

    def set(self, value, as_json=None):
        pass

    def replace(self, value, as_json=None):
        pass

    def update(self, value):
        pass

    def remove(self):
        pass

    def __sql__(self, ctx):
        return ctx.sql(fn.jsonb_extract(self._field, self.path) if self._path else self._field)

class JSONField(TextField):
    field_type = 'JSON'
    unpack = False
    Path = JSONPath

    def __init__(self, json_dumps=None, json_loads=None, **kwargs):
        self._json_dumps = json_dumps or json.dumps
        self._json_loads = json_loads or json.loads
        super(JSONField, self).__init__(**kwargs)

    def python_value(self, value):
        pass

    def db_value(self, value):
        pass

    def _e(op):
        pass
    __eq__ = _e(OP.EQ)
    __ne__ = _e(OP.NE)
    __gt__ = _e(OP.GT)
    __ge__ = _e(OP.GTE)
    __lt__ = _e(OP.LT)
    __le__ = _e(OP.LTE)
    __hash__ = Field.__hash__

    def __getitem__(self, item):
        return self.Path(self)[item]

    def extract(self, *paths):
        pass

    def extract_json(self, path):
        pass

    def extract_text(self, path):
        pass

    def append(self, value, as_json=None):
        pass

    def insert(self, value, as_json=None):
        pass

    def set(self, value, as_json=None):
        pass

    def replace(self, value, as_json=None):
        pass

    def update(self, data):
        pass

    def remove(self, *paths):
        pass

    def json_type(self):
        pass

    def length(self, path=None):
        pass

    def children(self):
        """
        Schema of `json_each` and `json_tree`:

        key,
        value,
        type TEXT (object, array, string, etc),
        atom (value for primitive/scalar types, NULL for array and object)
        id INTEGER (unique identifier for element)
        parent INTEGER (unique identifier of parent element or NULL)
        fullkey TEXT (full path describing element)
        path TEXT (path to the container of the current element)
        json JSON hidden (1st input parameter to function)
        root TEXT hidden (2nd input parameter, path at which to start)
        """
        pass

    def tree(self):
        pass

class JSONBField(JSONField):
    field_type = 'JSONB'
    Path = JSONBPath

    def db_value(self, value):
        pass

    def json(self):
        pass

    def extract(self, *paths):
        pass

    def remove(self, *paths):
        pass

class SearchField(Field):

    def __init__(self, unindexed=False, column_name=None, **k):
        if k:
            raise ValueError('SearchField does not accept these keyword arguments: %s.' % sorted(k))
        super(SearchField, self).__init__(unindexed=unindexed, column_name=column_name, null=True)

    def match(self, term):
        pass

    @property
    def fts_column_index(self):
        pass

    def highlight(self, left, right):
        pass

    def snippet(self, left, right, over_length='...', max_tokens=16):
        pass

class VirtualTableSchemaManager(SchemaManager):

    def _create_virtual_table(self, safe=True, **options):
        pass

    def _create_table(self, safe=True, **options):
        pass

class VirtualModel(Model):

    class Meta:
        arguments = None
        extension_module = None
        prefix_arguments = None
        primary_key = False
        schema_manager_class = VirtualTableSchemaManager

    @classmethod
    def clean_options(cls, options):
        pass

class BaseFTSModel(VirtualModel):

    @classmethod
    def clean_options(cls, options):
        pass

class FTSModel(BaseFTSModel):
    """
    VirtualModel class for creating tables that use either the FTS3 or FTS4
    search extensions. Peewee automatically determines which version of the
    FTS extension is supported and will use FTS4 if possible.
    """
    docid = DocIDField()

    class Meta:
        extension_module = 'FTS%s' % FTS_VERSION

    @classmethod
    def _fts_cmd(cls, cmd):
        pass

    @classmethod
    def optimize(cls):
        pass

    @classmethod
    def rebuild(cls):
        pass

    @classmethod
    def integrity_check(cls):
        pass

    @classmethod
    def merge(cls, blocks=200, segments=8):
        pass

    @classmethod
    def automerge(cls, state=True):
        pass

    @classmethod
    def match(cls, term):
        """
        Generate a `MATCH` expression appropriate for searching this table.
        """
        pass

    @classmethod
    def rank(cls, *weights):
        pass

    @classmethod
    def bm25(cls, *weights):
        pass

    @classmethod
    def bm25f(cls, *weights):
        pass

    @classmethod
    def lucene(cls, *weights):
        pass

    @classmethod
    def _search(cls, term, weights, with_score, score_alias, score_fn, explicit_ordering):
        pass

    @classmethod
    def search(cls, term, weights=None, with_score=False, score_alias='score', explicit_ordering=False):
        """Full-text search using selected `term`."""
        pass

    @classmethod
    def search_bm25(cls, term, weights=None, with_score=False, score_alias='score', explicit_ordering=False):
        """Full-text search for selected `term` using BM25 algorithm."""
        pass

    @classmethod
    def search_bm25f(cls, term, weights=None, with_score=False, score_alias='score', explicit_ordering=False):
        """Full-text search for selected `term` using BM25 algorithm."""
        pass

    @classmethod
    def search_lucene(cls, term, weights=None, with_score=False, score_alias='score', explicit_ordering=False):
        """Full-text search for selected `term` using BM25 algorithm."""
        pass
_alphabet = 'abcdefghijklmnopqrstuvwxyz'
_alphanum = set('\t ,"(){}*:_+0123456789') | set(_alphabet) | set(_alphabet.upper()) | set((chr(26),))
_invalid_ascii = set((chr(p) for p in range(128) if chr(p) not in _alphanum))
del _alphabet
del _alphanum
_quote_re = re.compile('[^\\s"]+|"[^"\\\\]*(?:\\\\.[^"\\\\]*)*"')

class FTS5Model(BaseFTSModel):
    """
    Requires SQLite >= 3.9.0.

    Table options:

    content: table name of external content, or empty string for "contentless"
    content_rowid: column name of external content primary key
    prefix: integer(s). Ex: '2' or '2 3 4'
    tokenize: porter, unicode61, ascii. Ex: 'porter unicode61'

    The unicode tokenizer supports the following parameters:

    * remove_diacritics (1 or 0, default is 1)
    * tokenchars (string of characters, e.g. '-_'
    * separators (string of characters)

    Parameters are passed as alternating parameter name and value, so:

    {'tokenize': "unicode61 remove_diacritics 0 tokenchars '-_'"}

    Content-less tables:

    If you don't need the full-text content in it's original form, you can
    specify a content-less table. Searches and auxiliary functions will work
    as usual, but the only values returned when SELECT-ing can be rowid. Also
    content-less tables do not support UPDATE or DELETE.

    External content tables:

    You can set up triggers to sync these, e.g.

    -- Create a table. And an external content fts5 table to index it.
    CREATE TABLE tbl(a INTEGER PRIMARY KEY, b);
    CREATE VIRTUAL TABLE ft USING fts5(b, content='tbl', content_rowid='a');

    -- Triggers to keep the FTS index up to date.
    CREATE TRIGGER tbl_ai AFTER INSERT ON tbl BEGIN
      INSERT INTO ft(rowid, b) VALUES (new.a, new.b);
    END;
    CREATE TRIGGER tbl_ad AFTER DELETE ON tbl BEGIN
      INSERT INTO ft(fts_idx, rowid, b) VALUES('delete', old.a, old.b);
    END;
    CREATE TRIGGER tbl_au AFTER UPDATE ON tbl BEGIN
      INSERT INTO ft(fts_idx, rowid, b) VALUES('delete', old.a, old.b);
      INSERT INTO ft(rowid, b) VALUES (new.a, new.b);
    END;

    Built-in auxiliary functions:

    * bm25(tbl[, weight_0, ... weight_n])
    * highlight(tbl, col_idx, prefix, suffix)
    * snippet(tbl, col_idx, prefix, suffix, ?, max_tokens)
    """
    rowid = RowIDField()

    class Meta:
        extension_module = 'fts5'
    _error_messages = {'field_type': 'Besides the implicit `rowid` column, all columns must be instances of SearchField', 'index': 'Secondary indexes are not supported for FTS5 models', 'pk': 'FTS5 models must use the default `rowid` primary key'}

    @classmethod
    def validate_model(cls):
        pass

    @classmethod
    def fts5_installed(cls):
        pass

    @staticmethod
    def validate_query(query):
        """
        Simple helper function to indicate whether a search query is a
        valid FTS5 query. Note: this simply looks at the characters being
        used, and is not guaranteed to catch all problematic queries.
        """
        pass

    @staticmethod
    def clean_query(query, replace=chr(26)):
        """
        Clean a query of invalid tokens.
        """
        pass

    @classmethod
    def match(cls, term):
        """
        Generate a `MATCH` expression appropriate for searching this table.
        """
        pass

    @classmethod
    def rank(cls, *args):
        pass

    @classmethod
    def bm25(cls, *weights):
        pass

    @classmethod
    def search(cls, term, weights=None, with_score=False, score_alias='score', explicit_ordering=False):
        """Full-text search using selected `term`."""
        pass

    @classmethod
    def search_bm25(cls, term, weights=None, with_score=False, score_alias='score', explicit_ordering=False):
        """Full-text search using selected `term`."""
        pass

    @classmethod
    def _fts_cmd_sql(cls, cmd, **extra_params):
        pass

    @classmethod
    def _fts_cmd(cls, cmd, **extra_params):
        pass

    @classmethod
    def automerge(cls, level):
        pass

    @classmethod
    def merge(cls, npages):
        pass

    @classmethod
    def optimize(cls):
        pass

    @classmethod
    def rebuild(cls):
        pass

    @classmethod
    def set_pgsz(cls, pgsz):
        pass

    @classmethod
    def set_rank(cls, rank_expression):
        pass

    @classmethod
    def delete_all(cls):
        pass

    @classmethod
    def integrity_check(cls, rank=0):
        pass

    @classmethod
    def VocabModel(cls, table_type='row', table=None):
        pass
OP.MATCH = 'MATCH'

def match(lhs, rhs):
    pass