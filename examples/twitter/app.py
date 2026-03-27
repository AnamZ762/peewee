import datetime
from flask import Flask
from flask import g
from flask import redirect
from flask import request
from flask import session
from flask import url_for, abort, render_template, flash
from functools import wraps
from hashlib import md5
from peewee import *
DATABASE = 'tweepee.db'
DEBUG = True
SECRET_KEY = 'hin6bab8ge25*r=x&amp;+5$0kn=-#log$pt^#@vrqjld!^2ci@g*b'
app = Flask(__name__)
app.config.from_object(__name__)
database = SqliteDatabase(DATABASE)

class BaseModel(Model):

    class Meta:
        database = database

class User(BaseModel):
    username = CharField(unique=True)
    password = CharField()
    email = CharField()
    join_date = DateTimeField()

    def following(self):
        pass

    def followers(self):
        pass

    def is_following(self, user):
        pass

    def gravatar_url(self, size=80):
        pass

class Relationship(BaseModel):
    from_user = ForeignKeyField(User, backref='relationships')
    to_user = ForeignKeyField(User, backref='related_to')

    class Meta:
        indexes = ((('from_user', 'to_user'), True),)

class Message(BaseModel):
    user = ForeignKeyField(User, backref='messages')
    content = TextField()
    pub_date = DateTimeField()

def create_tables():
    pass

def auth_user(user):
    pass

def get_current_user():
    pass

def login_required(f):
    pass

def object_list(template_name, qr, var_name='object_list', **kwargs):
    pass

def get_object_or_404(model, *expressions):
    pass

@app.template_filter('is_following')
def is_following(from_user, to_user):
    pass

@app.before_request
def before_request():
    pass

@app.teardown_request
def teardown_request(exc=None):
    pass

@app.route('/')
def homepage():
    pass

@app.route('/private/')
def private_timeline():
    pass

@app.route('/public/')
def public_timeline():
    pass

@app.route('/join/', methods=['GET', 'POST'])
def join():
    pass

@app.route('/login/', methods=['GET', 'POST'])
def login():
    pass

@app.route('/logout/')
def logout():
    pass

@app.route('/following/')
@login_required
def following():
    pass

@app.route('/followers/')
@login_required
def followers():
    pass

@app.route('/users/')
def user_list():
    pass

@app.route('/users/<username>/')
def user_detail(username):
    pass

@app.route('/users/<username>/follow/', methods=['POST'])
@login_required
def user_follow(username):
    pass

@app.route('/users/<username>/unfollow/', methods=['POST'])
@login_required
def user_unfollow(username):
    pass

@app.route('/create/', methods=['GET', 'POST'])
@login_required
def create():
    pass

@app.context_processor
def _inject_user():
    pass
if __name__ == '__main__':
    create_tables()
    app.run()