import collections
import datetime
import heapq
import json
import math
import os
import random
import re
import struct
import sys
import threading
import zlib
try:
    from urllib.parse import urlparse
except ImportError:
    from urlparse import urlparse
SQLITE_DATETIME_FORMATS = ('%Y-%m-%d %H:%M:%S.%f', '%Y-%m-%d %H:%M:%S.%f%z', '%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M:%S%z', '%Y-%m-%d', '%H:%M:%S', '%H:%M:%S.%f', '%H:%M')
from peewee import format_date_time

def format_date_time_sqlite(date_value):
    pass
try:
    from playhouse import _sqlite_udf as cython_udf
except ImportError:
    cython_udf = None
CONTROL_FLOW = 'control_flow'
DATE = 'date'
FILE = 'file'
HELPER = 'helpers'
JSON = 'json'
MATH = 'math'
RANK = 'rank'
STRING = 'string'
AGGREGATE_COLLECTION = {}
UDF_COLLECTION = {}

class synchronized_dict(dict):

    def __init__(self, *args, **kwargs):
        super(synchronized_dict, self).__init__(*args, **kwargs)
        self._lock = threading.Lock()

    def __getitem__(self, key):
        with self._lock:
            return super(synchronized_dict, self).__getitem__(key)

    def __setitem__(self, key, value):
        with self._lock:
            return super(synchronized_dict, self).__setitem__(key, value)

    def __delitem__(self, key):
        with self._lock:
            return super(synchronized_dict, self).__delitem__(key)
STATE = synchronized_dict()
SETTINGS = synchronized_dict()

def aggregate(*groups):
    pass

def udf(group, name=None):
    pass

def register_aggregate_groups(db, *groups):
    pass

def register_udf_groups(db, *groups):
    pass

def register_groups(db, *groups):
    pass

def register_all(db):
    pass

@udf(CONTROL_FLOW)
def if_then_else(cond, truthy, falsey=None):
    pass

@udf(DATE)
def strip_tz(date_str):
    pass

@udf(DATE)
def human_delta(nseconds, glue=', '):
    pass

@udf(FILE)
def file_ext(filename):
    pass

@udf(FILE)
def file_read(filename):
    pass

@udf(HELPER)
def gzip(data, compression=9):
    pass

@udf(HELPER)
def gunzip(data):
    pass

@udf(HELPER)
def hostname(url):
    pass

@udf(HELPER)
def toggle(key):
    pass

@udf(HELPER)
def setting(key, value=None):
    pass

@udf(HELPER)
def clear_settings():
    pass

@udf(HELPER)
def clear_toggles():
    pass

@udf(MATH)
def randomrange(start, end=None, step=None):
    pass

@udf(MATH)
def gauss_distribution(mean, sigma):
    pass

@udf(MATH)
def sqrt(n):
    pass

@udf(MATH)
def tonumber(s):
    pass

@udf(STRING)
def substr_count(haystack, needle):
    pass

@udf(STRING)
def strip_chars(haystack, chars):
    pass

@udf(JSON)
def json_contains(src_json, obj_json):
    pass

class _heap_agg(object):

    def __init__(self):
        self.heap = []
        self.ct = 0

    def process(self, value):
        pass

    def step(self, value):
        pass

class _datetime_heap_agg(_heap_agg):

    def process(self, value):
        pass

@aggregate(DATE)
class mintdiff(_datetime_heap_agg):

    def finalize(self):
        pass

@aggregate(DATE)
class avgtdiff(_datetime_heap_agg):

    def finalize(self):
        pass

@aggregate(DATE)
class duration(object):

    def __init__(self):
        self._min = self._max = None

    def step(self, value):
        pass

    def finalize(self):
        pass

@aggregate(MATH)
class mode(object):

    def __init__(self):
        self.items = collections.Counter()

    def step(self, *args):
        pass

    def finalize(self):
        pass

@aggregate(MATH)
class minrange(_heap_agg):

    def finalize(self):
        pass

@aggregate(MATH)
class avgrange(_heap_agg):

    def finalize(self):
        pass

@aggregate(MATH)
class _range(object):
    name = 'range'

    def __init__(self):
        self._min = self._max = None

    def step(self, value):
        pass

    def finalize(self):
        pass

@aggregate(MATH)
class stddev(object):

    def __init__(self):
        self.n = 0
        self.values = []

    def step(self, v):
        pass

    def finalize(self):
        pass

def _parse_match_info(buf):
    pass

def get_weights(ncol, raw_weights):
    pass

def rank(raw_match_info, *raw_weights):
    pass

def bm25(raw_match_info, *args):
    """
    Usage:

        # Format string *must* be pcnalx
        # Second parameter to bm25 specifies the index of the column, on
        # the table being queries.
        bm25(matchinfo(document_tbl, 'pcnalx'), 1) AS rank
    """
    pass
if cython_udf is not None:
    rank = udf(RANK, 'fts_rank')(cython_udf.peewee_rank)
    lucene = udf(RANK, 'fts_lucene')(cython_udf.peewee_lucene)
    bm25 = udf(RANK, 'fts_bm25')(cython_udf.peewee_bm25)
    bm25f = udf(RANK, 'fts_bm25f')(cython_udf.peewee_bm25f)
    damerau_levenshtein_dist = udf(STRING)(cython_udf.damerau_levenshtein_dist)
    levenshtein_dist = udf(STRING)(cython_udf.levenshtein_dist)
    str_dist = udf(STRING)(cython_udf.str_dist)
    median = aggregate(MATH)(cython_udf.median)
else:
    rank = udf(RANK, 'fts_rank')(rank)
    bm25 = udf(RANK, 'fts_bm25')(bm25)