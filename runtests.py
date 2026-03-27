import optparse
import os
import shutil
import sys
import unittest
USER = os.environ.get('USER') or 'root'

def runtests(suite, verbosity=1, failfast=False):
    pass

def get_option_parser():
    pass

def collect_tests(args):
    pass

def collect_asyncio_tests():
    pass
if __name__ == '__main__':
    parser = get_option_parser()
    options, args = parser.parse_args()
    if options.engine:
        os.environ['PEEWEE_TEST_BACKEND'] = options.engine
    for db in ('mysql', 'psql', 'crdb'):
        for key in ('host', 'port', 'user', 'password'):
            att_name = '_'.join((db, key))
            value = getattr(options, att_name, None)
            if value:
                os.environ['PEEWEE_%s' % att_name.upper()] = value
    os.environ['PEEWEE_TEST_VERBOSITY'] = str(options.verbosity)
    if options.slow_tests:
        os.environ['PEEWEE_SLOW_TESTS'] = '1'
    if options.asyncio_tests:
        suite = collect_asyncio_tests()
    elif options.asyncio_stress_test:
        try:
            import asyncio
            from tests.pwasyncio_stress import main
        except ImportError as exc:
            print('Error: could not import asyncio stress test: %s' % exc)
            sys.exit(2)
        sys.exit(asyncio.run(main()))
    else:
        suite = collect_tests(args)
    failures, errors = runtests(suite, options.verbosity, options.failfast)
    files_to_delete = ['peewee_test.db', 'peewee_test', 'tmp.db', 'peewee_test.bdb.db', 'peewee_test.cipher.db']
    paths_to_delete = ['peewee_test.bdb.db-journal']
    for filename in files_to_delete:
        if os.path.exists(filename):
            os.unlink(filename)
    for path in paths_to_delete:
        if os.path.exists(path):
            shutil.rmtree(path)
    if errors:
        sys.exit(2)
    elif failures:
        sys.exit(1)
    sys.exit(0)