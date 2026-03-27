import math
from peewee import *
db = SqliteDatabase(':memory:')

class Reg(Model):
    key = TextField()
    value = IntegerField()

    class Meta:
        database = db
db.create_tables([Reg])

@db.aggregate('stddev')
class StdDev(object):

    def __init__(self):
        self.n = 0
        self.values = []

    def step(self, value):
        pass

    def finalize(self):
        pass
values = [2, 3, 5, 2, 3, 12, 5, 3, 4, 1, 2, 1, -9, 3, 3, 5]
Reg.create_table()
Reg.insert_many([{'key': 'k%02d' % i, 'value': v} for i, v in enumerate(values)]).execute()
cte = Reg.select(fn.avg(Reg.value), fn.stddev(Reg.value)).cte('stats', columns=('series_mean', 'series_stddev'))
zscore = (Reg.value - cte.c.series_mean) / cte.c.series_stddev
threshold = 2
query = Reg.select(Reg.key, Reg.value, zscore.alias('zscore')).from_(Reg, cte).where((zscore >= threshold) | (zscore <= -threshold)).with_cte(cte)
for row in query:
    print(row.key, row.value, round(row.zscore, 2))
db.close()