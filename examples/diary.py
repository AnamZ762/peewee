from collections import OrderedDict
import datetime
from getpass import getpass
import sys
from peewee import *
from playhouse.sqlcipher_ext import SqlCipherDatabase
db = SqlCipherDatabase(None)

class Entry(Model):
    content = TextField()
    timestamp = DateTimeField(default=datetime.datetime.now)

    class Meta:
        database = db

def initialize(passphrase):
    pass

def menu_loop():
    pass

def add_entry():
    """Add entry"""
    pass

def view_entries(search_query=None):
    """View previous entries"""
    pass

def search_entries():
    """Search entries"""
    pass
menu = OrderedDict([('a', add_entry), ('v', view_entries), ('s', search_entries)])
if __name__ == '__main__':
    passphrase = getpass('Enter password: ')
    if not passphrase:
        sys.stderr.write('Passphrase required to access diary.\n')
        sys.stderr.flush()
        sys.exit(1)
    elif len(passphrase) < 8:
        sys.stderr.write('Passphrase must be at least 8 characters.\n')
        sys.stderr.flush()
        sys.exit(1)
    initialize(passphrase)
    menu_loop()