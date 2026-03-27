import base64
import csv
import datetime
import json
import operator
import uuid
from decimal import Decimal
from functools import reduce
from urllib.parse import urlparse
from peewee import *
from playhouse.db_url import connect
from playhouse.migrate import migrate
from playhouse.migrate import SchemaMigrator
from playhouse.reflection import Introspector

class DataSet(object):

    def __init__(self, url, include_views=False, **kwargs):
        if isinstance(url, Database):
            self._url = None
            self._database = url
            self._database_path = self._database.database
        else:
            self._url = url
            parse_result = urlparse(url)
            self._database_path = parse_result.path[1:]
            self._database = connect(url)
        self._database.connect(reuse_if_open=True)
        self._introspector = Introspector.from_database(self._database)
        self._include_views = include_views
        self._models = self._introspector.generate_models(skip_invalid=True, literal_column_names=True, include_views=self._include_views, **kwargs)
        self._migrator = SchemaMigrator.from_database(self._database)

        class BaseModel(Model):

            class Meta:
                database = self._database
        self._base_model = BaseModel
        self._export_formats = self.get_export_formats()
        self._import_formats = self.get_import_formats()

    def __repr__(self):
        return '<DataSet: %s>' % self._database_path

    def get_export_formats(self):
        pass

    def get_import_formats(self):
        pass

    def __getitem__(self, table):
        if table not in self._models and table in self.tables:
            self.update_cache(table)
        return Table(self, table, self._models.get(table))

    @property
    def tables(self):
        pass

    @property
    def views(self):
        pass

    def __contains__(self, table):
        return table in self.tables

    def connect(self, reuse_if_open=False):
        pass

    def close(self):
        pass

    def update_cache(self, table=None):
        pass

    def get_table_dependencies(self, table):
        pass

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if not self._database.is_closed():
            self.close()

    def query(self, sql, params=None):
        pass

    def transaction(self):
        pass

    def _check_arguments(self, filename, file_obj, format, format_dict):
        pass

    def freeze(self, query, format='csv', filename=None, file_obj=None, encoding='utf8', iso8601_datetimes=False, base64_bytes=False, **kwargs):
        pass

    def thaw(self, table, format='csv', filename=None, file_obj=None, strict=False, encoding='utf8', iso8601_datetimes=False, base64_bytes=False, **kwargs):
        pass

class Table(object):

    def __init__(self, dataset, name, model_class):
        self.dataset = dataset
        self.name = name
        if model_class is None:
            model_class = self._create_model()
            model_class.create_table()
            self.dataset._models[name] = model_class

    @property
    def model_class(self):
        pass

    def __repr__(self):
        return '<Table: %s>' % self.name

    def __len__(self):
        return self.find().count()

    def __iter__(self):
        return iter(self.find().iterator())

    def _create_model(self):
        pass

    def create_index(self, columns, unique=False):
        pass

    def _guess_field_type(self, value):
        pass

    @property
    def columns(self):
        pass

    def _migrate_new_columns(self, data):
        pass

    def __getitem__(self, item):
        try:
            return self.model_class[item]
        except self.model_class.DoesNotExist:
            pass

    def __setitem__(self, item, value):
        if not isinstance(value, dict):
            raise ValueError('Table.__setitem__() value must be a dict')
        pk = self.model_class._meta.primary_key
        value[pk.name] = item
        try:
            with self.dataset.transaction() as txn:
                self.insert(**value)
        except IntegrityError:
            self.dataset.update_cache(self.name)
            self.update(columns=[pk.name], **value)

    def __delitem__(self, item):
        del self.model_class[item]

    def insert(self, **data):
        pass

    def _apply_where(self, query, filters, conjunction=None):
        pass

    def update(self, columns=None, conjunction=None, **data):
        pass

    def _query(self, **query):
        pass

    def find(self, **query):
        pass

    def find_one(self, **query):
        pass

    def all(self):
        pass

    def delete(self, **query):
        pass

    def freeze(self, *args, **kwargs):
        pass

    def thaw(self, *args, **kwargs):
        pass

class Exporter(object):

    def __init__(self, query, iso8601_datetimes=False, base64_bytes=False):
        self.query = query
        self.iso8601_datetimes = iso8601_datetimes
        self.base64_bytes = base64_bytes

    def export(self, file_obj):
        pass
_datetime_types = (datetime.datetime, datetime.date, datetime.time)

class JSONExporter(Exporter):

    def _make_default(self):
        pass

    def export(self, file_obj, **kwargs):
        pass

class CSVExporter(Exporter):

    def export(self, file_obj, header=True, **kwargs):
        pass

class TSVExporter(CSVExporter):

    def export(self, file_obj, header=True, **kwargs):
        pass

class Importer(object):

    def __init__(self, table, strict=False, iso8601_datetimes=False, base64_bytes=False):
        self.table = table
        self.strict = strict
        self.iso8601_datetimes = iso8601_datetimes
        self.base64_bytes = base64_bytes
        model = self.table.model_class
        self.columns = model._meta.columns
        self.columns.update(model._meta.fields)

    def load(self, file_obj):
        pass

class JSONImporter(Importer):

    def load(self, file_obj, **kwargs):
        pass

class CSVImporter(Importer):

    def load(self, file_obj, header=True, **kwargs):
        pass

class TSVImporter(CSVImporter):

    def load(self, file_obj, header=True, **kwargs):
        pass