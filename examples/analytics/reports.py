from peewee import *
from app import Account, PageView
DEFAULT_ACCOUNT_ID = 1

class Report(object):

    def __init__(self, account_id=DEFAULT_ACCOUNT_ID):
        self.account = Account.get(Account.id == account_id)
        self.date_range = None

    def get_query(self):
        pass

    def top_pages_by_time_period(self, interval='day'):
        """
        Get a breakdown of top pages per interval, i.e.

        day         url     count
        2014-01-01  /blog/  11
        2014-01-02  /blog/  14
        2014-01-03  /blog/  9
        """
        pass

    def cookies(self):
        """
        Retrieve the cookies header from all the users who visited.
        """
        pass

    def user_agents(self):
        """
        Retrieve user-agents, sorted by most common to least common.
        """
        pass

    def languages(self):
        """
        Retrieve languages, sorted by most common to least common. The
        Accept-Languages header sometimes looks weird, i.e.
        "en-US,en;q=0.8,is;q=0.6,da;q=0.4" We will split on the first semi-
        colon.
        """
        pass

    def trail(self):
        """
        Get all visitors by IP and then list the pages they visited in order.
        """
        pass

    def _referrer_clause(self, domain_only=True):
        pass

    def top_referrers(self, domain_only=True):
        """
        What domains send us the most traffic?
        """
        pass

    def referrers_for_url(self, domain_only=True):
        pass

    def referrers_to_url(self, domain_only=True):
        pass