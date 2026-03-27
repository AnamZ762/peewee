"""
Example "Analytics" app. To start using this on your site, do the following:

* Create a postgresql database:

    createdb analytics

* Create an account for each domain you intend to collect analytics for, e.g.

    Account.create(domain='charlesleifer.com')

* Update configuration values marked "TODO", e.g. DOMAIN.

* Run this app using the WSGI server of your choice.

* Using the appropriate account id, add a `<script>` tag to each site you want
  to collect analytics data from. I place mine at the bottom of the <body>:

    <script src="http://yourdomain.com/a.js?id=<your account id>"></script>

Take a look at `reports.py` for some interesting queries you can perform
on your pageview data.
"""
import datetime
import os
from urllib.parse import parse_qsl, urlparse
import binascii
from flask import Flask, Response, abort, g, request
from peewee import *
from playhouse.postgres_ext import BinaryJSONField, PostgresqlExtDatabase
BEACON = binascii.unhexlify('47494638396101000100800000dbdfef00000021f90401000000002c00000000010001000002024401003b')
DATABASE_NAME = 'analytics'
DOMAIN = 'http://analytics.yourdomain.com'
JAVASCRIPT = "(function(id){\n    var d=document,i=new Image,e=encodeURIComponent;\n    i.src='%s/a.gif?id='+id+'&url='+e(d.location.href)+'&ref='+e(d.referrer)+'&t='+e(d.title);\n    })(%s)".replace('\n', '')
DEBUG = bool(os.environ.get('DEBUG'))
SECRET_KEY = 'secret - change me'
app = Flask(__name__)
app.config.from_object(__name__)
database = PostgresqlExtDatabase(DATABASE_NAME, user='postgres')

class BaseModel(Model):

    class Meta:
        database = database

class Account(BaseModel):
    domain = CharField()

    def verify_url(self, url):
        pass

class PageView(BaseModel):
    account = ForeignKeyField(Account, backref='pageviews')
    url = TextField()
    timestamp = DateTimeField(default=datetime.datetime.now)
    title = TextField(default='')
    ip = CharField(default='')
    referrer = TextField(default='')
    headers = BinaryJSONField()
    params = BinaryJSONField()

    @classmethod
    def create_from_request(cls, account, request):
        pass

@app.route('/a.gif')
def analyze():
    pass

@app.route('/a.js')
def script():
    pass

@app.errorhandler(404)
def not_found(e):
    pass

@app.before_request
def before_request():
    pass

@app.after_request
def after_request(response):
    pass
if __name__ == '__main__':
    database.create_tables([Account, PageView], safe=True)
    app.run(debug=True)