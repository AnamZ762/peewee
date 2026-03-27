from peewee import *
db = SqliteDatabase(':memory:')

class Base(Model):

    class Meta:
        database = db

class Register(Base):
    value = IntegerField()

class Collection(Base):
    name = TextField()

class Item(Base):
    collection = ForeignKeyField(Collection, backref='items')
    name = TextField()
import functools
import time

def timed(fn):
    pass

def populate_register(s, n):
    pass

def populate_collections(n, n_i):
    pass

@timed
def insert(i):
    pass

@timed
def batch_insert(i):
    pass

@timed
def bulk_insert(i):
    pass

@timed
def bulk_create(i):
    pass

@timed
def select(i):
    pass

@timed
def select_related_dbapi_raw(i):
    pass

@timed
def insert_related(i):
    pass

@timed
def select_related(i):
    pass

@timed
def select_related_left(i):
    pass

@timed
def select_related_dicts(i):
    pass

@timed
def select_related_objects(i):
    pass

@timed
def select_prefetch(i):
    pass

@timed
def select_prefetch_join(i):
    pass
if __name__ == '__main__':
    db.create_tables([Register, Collection, Item])
    insert()
    insert_related()
    Register.delete().execute()
    batch_insert()
    assert Register.select().count() == 20000
    Register.delete().execute()
    bulk_insert()
    assert Register.select().count() == 20000
    Register.delete().execute()
    bulk_create()
    assert Register.select().count() == 20000
    select()
    select_related()
    select_related_left()
    select_related_objects()
    select_related_dicts()
    select_related_dbapi_raw()
    select_prefetch()
    select_prefetch_join()
    db.drop_tables([Register, Collection, Item])