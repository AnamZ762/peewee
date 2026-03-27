import datetime
import functools
import os
import re
import urllib
from flask import Flask, flash, redirect, render_template, request, Response, session, url_for
from markdown import markdown
from markdown.extensions.codehilite import CodeHiliteExtension
from markdown.extensions.extra import ExtraExtension
from markupsafe import Markup
from micawber import bootstrap_basic, parse_html
from micawber.cache import Cache as OEmbedCache
from peewee import *
from playhouse.flask_utils import FlaskDB, get_object_or_404, object_list
from playhouse.sqlite_ext import *
ADMIN_PASSWORD = 'secret'
APP_DIR = os.path.dirname(os.path.realpath(__file__))
DATABASE = 'sqlite:///%s?rank_functions=1' % os.path.join(APP_DIR, 'blog.db')
DEBUG = False
SECRET_KEY = 'shhh, secret!'
SITE_WIDTH = 800
app = Flask(__name__)
app.config.from_object(__name__)
flask_db = FlaskDB(app)
database = flask_db.database
oembed_providers = bootstrap_basic(OEmbedCache())

class Entry(flask_db.Model):
    title = CharField()
    slug = CharField(unique=True)
    content = TextField()
    published = BooleanField(index=True)
    timestamp = DateTimeField(default=datetime.datetime.now, index=True)

    @property
    def html_content(self):
        """
        Generate HTML representation of the markdown-formatted blog entry,
        and also convert any media URLs into rich media objects such as video
        players or images.
        """
        pass

    def save(self, *args, **kwargs):
        pass

    def update_search_index(self):
        pass

    @classmethod
    def public(cls):
        pass

    @classmethod
    def drafts(cls):
        pass

    @classmethod
    def search(cls, query):
        pass

class FTSEntry(FTSModel):
    content = TextField()

    class Meta:
        database = database

def login_required(fn):
    pass

@app.route('/login/', methods=['GET', 'POST'])
def login():
    pass

@app.route('/logout/', methods=['GET', 'POST'])
def logout():
    pass

@app.route('/')
def index():
    pass

def _create_or_edit(entry, template):
    pass

@app.route('/create/', methods=['GET', 'POST'])
@login_required
def create():
    pass

@app.route('/drafts/')
@login_required
def drafts():
    pass

@app.route('/<slug>/')
def detail(slug):
    pass

@app.route('/<slug>/edit/', methods=['GET', 'POST'])
@login_required
def edit(slug):
    pass

@app.template_filter('clean_querystring')
def clean_querystring(request_args, *keys_to_remove, **new_values):
    pass

@app.errorhandler(404)
def not_found(exc):
    pass

def main():
    pass
if __name__ == '__main__':
    print('To login, open:')
    print('http://127.0.0.1:5000/login/')
    print('password is: %s' % ADMIN_PASSWORD)
    main()