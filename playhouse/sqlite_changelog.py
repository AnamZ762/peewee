from peewee import *
from playhouse.sqlite_ext import JSONField

class BaseChangeLog(Model):
    timestamp = DateTimeField(constraints=[SQL('DEFAULT CURRENT_TIMESTAMP')])
    action = TextField()
    table = TextField()
    primary_key = IntegerField()
    changes = JSONField()

class ChangeLog(object):
    base_model = BaseChangeLog
    template = 'CREATE TRIGGER IF NOT EXISTS %(table)s_changes_%(action)s\n    AFTER %(action)s ON %(table)s\n    BEGIN\n        INSERT INTO %(change_table)s\n            ("action", "table", "primary_key", "changes")\n        SELECT\n            \'%(action)s\', \'%(table)s\', %(new_old)s."%(primary_key)s", "changes"\n        FROM (\n            SELECT json_group_object(\n                col,\n                json_array(\n                    case when json_valid("oldval") then json("oldval")\n                        else "oldval" end,\n                    case when json_valid("newval") then json("newval")\n                        else "newval" end)\n                ) AS "changes"\n            FROM (\n                SELECT json_extract(value, \'$[0]\') as "col",\n                       json_extract(value, \'$[1]\') as "oldval",\n                       json_extract(value, \'$[2]\') as "newval"\n                FROM json_each(json_array(%(column_array)s))\n                WHERE "oldval" IS NOT "newval"\n            )\n        );\n    END;'
    drop_template = 'DROP TRIGGER IF EXISTS %(table)s_changes_%(action)s'
    _actions = ('INSERT', 'UPDATE', 'DELETE')

    def __init__(self, db, table_name='changelog'):
        self.db = db
        self.table_name = table_name

    def _build_column_array(self, model, use_old, use_new, skip_fields=None):
        pass

    def trigger_sql(self, model, action, skip_fields=None):
        pass

    def drop_trigger_sql(self, model, action):
        pass

    @property
    def model(self):
        pass

    def install(self, model, skip_fields=None, drop=True, insert=True, update=True, delete=True, create_table=True):
        pass