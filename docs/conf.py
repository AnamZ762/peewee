import sys, os
templates_path = ['_templates']
source_suffix = '.rst'
master_doc = 'index'
project = 'peewee'
copyright = 'charles leifer'
src_dir = os.path.realpath(os.path.dirname(os.path.dirname(__file__)))
sys.path.insert(0, src_dir)
from peewee import __version__
version = __version__
release = __version__
exclude_patterns = ['_build']
add_module_names = False
html_theme = 'alabaster'
html_theme_options = {'github_user': 'coleifer', 'github_repo': 'peewee', 'page_width': '1000px', 'sidebar_width': '240px', 'font_size': '15px'}
html_static_path = ['_static']
htmlhelp_basename = 'peeweedoc'
latex_documents = [('index', 'peewee.tex', u'peewee Documentation', u'charles leifer', 'manual')]
autodoc_default_flags = ['members', 'show-inheritance']
autodoc_member_order = 'bysource'
man_pages = [('index', 'peewee', u'peewee Documentation', [u'charles leifer'], 1)]