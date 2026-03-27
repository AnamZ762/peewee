import math
import sys
from flask import abort
from flask import render_template
from flask import request
from peewee import Database
from peewee import DoesNotExist
from peewee import Model
from peewee import Proxy
from peewee import SelectQuery
from playhouse.db_url import connect as db_url_connect

class PaginatedQuery(object):

    def __init__(self, query_or_model, paginate_by, page_var='page', page=None, check_bounds=False):
        self.paginate_by = paginate_by
        self.page_var = page_var
        self.page = page or None
        self.check_bounds = check_bounds
        if isinstance(query_or_model, SelectQuery):
            self.query = query_or_model
            self.model = self.query.model
        else:
            self.model = query_or_model
            self.query = self.model.select()

    def get_page(self):
        pass

    def get_page_count(self):
        pass

    def get_object_list(self):
        pass

    def get_page_range(self, page, total, show=5):
        pass

def get_object_or_404(query_or_model, *query):
    pass

def object_list(template_name, query, context_variable='object_list', paginate_by=20, page_var='page', page=None, check_bounds=True, **kwargs):
    pass

def get_current_url():
    pass

def get_next_url(default='/'):
    pass

class FlaskDB(object):
    """
    Convenience wrapper for configuring a Peewee database for use with a Flask
    application. Provides a base `Model` class and registers handlers to manage
    the database connection during the request/response cycle.

    Usage::

        from flask import Flask
        from peewee import *
        from playhouse.flask_utils import FlaskDB


        # The database can be specified using a database URL, or you can pass a
        # Peewee database instance directly:
        DATABASE = 'postgresql:///my_app'
        DATABASE = PostgresqlDatabase('my_app')

        # If we do not want connection-management on any views, we can specify
        # the view names using FLASKDB_EXCLUDED_ROUTES. The db connection will
        # not be opened/closed automatically when these views are requested:
        FLASKDB_EXCLUDED_ROUTES = ('logout',)

        app = Flask(__name__)
        app.config.from_object(__name__)

        # Now we can configure our FlaskDB:
        flask_db = FlaskDB(app)

        # Or use the "deferred initialization" pattern:
        flask_db = FlaskDB()
        flask_db.init_app(app)

        # The `flask_db` provides a base Model-class for easily binding models
        # to the configured database:
        class User(flask_db.Model):
            email = CharField()

    """

    def __init__(self, app=None, database=None, model_class=Model, excluded_routes=None):
        self.database = None
        self.base_model_class = model_class
        self._app = app
        self._db = database
        self._excluded_routes = excluded_routes or ()
        if app is not None:
            self.init_app(app)

    def init_app(self, app):
        pass

    def _load_database(self, app, config_value):
        pass

    def _load_from_config_dict(self, config_dict):
        pass

    def _register_handlers(self, app):
        pass

    def get_model_class(self):
        pass

    @property
    def Model(self):
        pass

    def connect_db(self):
        pass

    def close_db(self, exc):
        pass