from peewee import *
db = SqliteDatabase(':memory:')

class Base(Model):

    class Meta:
        database = db

class Node(Base):
    name = TextField(primary_key=True)

    def outgoing(self):
        pass

    def incoming(self):
        pass

class Edge(Base):
    src = ForeignKeyField(Node, backref='outgoing_edges')
    dest = ForeignKeyField(Node, backref='incoming_edges')
    weight = FloatField()
db.create_tables([Node, Edge])
nodes = [Node.create(name=c) for c in 'abcde']
g = (('a', 'b', -1), ('a', 'c', 4), ('b', 'c', 3), ('b', 'd', 2), ('b', 'e', 2), ('d', 'b', 1), ('d', 'c', 5), ('e', 'd', -3))
for src, dest, wt in g:
    src_n, dest_n = (nodes[ord(src) - ord('a')], nodes[ord(dest) - ord('a')])
    Edge.create(src=src_n, dest=dest_n, weight=wt)

def bellman_ford(s):
    pass

def print_path(s, e):
    pass
print_path(Node['a'], Node['c'])
print_path(Node['a'], Node['d'])
print_path(Node['b'], Node['d'])