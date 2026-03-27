"""
Provide django-style hooks for model events.
"""
from peewee import Model as _Model

class Signal(object):

    def __init__(self):
        self._flush()

    def _flush(self):
        pass

    def connect(self, receiver, name=None, sender=None):
        pass

    def disconnect(self, receiver=None, name=None, sender=None):
        pass

    def __call__(self, name=None, sender=None):

        def decorator(fn):
            self.connect(fn, name, sender)
            return fn
        return decorator

    def send(self, instance, *args, **kwargs):
        pass
pre_save = Signal()
post_save = Signal()
pre_delete = Signal()
post_delete = Signal()
pre_init = Signal()

class Model(_Model):

    def __init__(self, *args, **kwargs):
        super(Model, self).__init__(*args, **kwargs)
        pre_init.send(self)

    def save(self, *args, **kwargs):
        pass

    def delete_instance(self, *args, **kwargs):
        pass