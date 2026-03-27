import datetime
import os
import sys
from getpass import getpass
from optparse import OptionParser
from peewee import *
from peewee import __version__ as peewee_version
from playhouse.cockroachdb import CockroachDatabase
from playhouse.reflection import *
HEADER = "from peewee import *%s\n\ndatabase = %s('%s'%s)\n"
BASE_MODEL = 'class BaseModel(Model):\n    class Meta:\n        database = database\n'
UNKNOWN_FIELD = 'class UnknownField(object):\n    def __init__(self, *_, **__): pass\n'
DATABASE_ALIASES = {CockroachDatabase: ['cockroach', 'cockroachdb', 'crdb'], MySQLDatabase: ['mysql', 'mysqldb'], PostgresqlDatabase: ['postgres', 'postgresql'], SqliteDatabase: ['sqlite', 'sqlite3']}
DATABASE_MAP = dict(((value, key) for key in DATABASE_ALIASES for value in DATABASE_ALIASES[key]))

def make_introspector(database_type, database_name, **kwargs):
    pass

def print_models(introspector, tables=None, preserve_order=False, include_views=False, ignore_unknown=False, snake_case=True):
    pass

def print_header(cmd_line, introspector):
    pass

def err(msg):
    pass

def get_option_parser():
    pass

def get_connect_kwargs(options):
    pass

def main():
    pass
if __name__ == '__main__':
    main()