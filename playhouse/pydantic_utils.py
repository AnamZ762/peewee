from __future__ import annotations
from typing import Any
from typing import Literal
from typing import Optional
from typing import get_origin
from peewee import AutoField
from peewee import ForeignKeyField
from peewee import Model
from playhouse.reflection import FieldTypeMap
from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field
from pydantic import create_model

def choices_to_literal(choices):
    pass

def choices_description(choices):
    pass

def get_field_type(field):
    pass

def to_pydantic(model_cls, exclude=None, include=None, exclude_autofield=True, model_name=None, relationships=None):
    pass