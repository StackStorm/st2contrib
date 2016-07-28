import json
class AppInfo:
    def __init__(self, **kwargs):
        self.agentid = kwargs['agentid']
        self.name = kwargs['name']
        self.square_logo_url = kwargs['square_logo_url']
        self.round_logo_url = kwargs['round_logo_url']

    def setagentid(self, id):
        self.agentid = id

    def setname(self, name):
        self.name = name

    def setsquare_logo_url(self, url):
        self.square_logo_url = url

    def setround_logo_url(self, url):
        self.round_logo_url = url

    def getagentid(self):
        return self.agentid

    def getname(self):
        return self.name

    def getsquare_logo_url(self):
        return self.square_logo_url

    def getround_logo_url(self):
        return self.round_logo_url
