from lib.wechatutil.appinfo import AppInfo


class WechatApplication:
    def __init__(self, **kwargs):
        self.appinfo = AppInfo(kwargs)
        self.description = kwargs['description']
        self.allow_userinfos = kwargs['allow_userinfos']['user']
        self.allow_partys = kwargs['allow_partys']['partyid']
        self.allow_tags = kwargs['allow_tags']['tagid']
        self.close = kwargs['close']
        self.redirect_domain = kwargs['redirect_domain']
        self.report_location_flag = kwargs['report_location_flag']
        self.isreportuser = kwargs['isreportuser']
        self.isreportenter = kwargs['isreportenter']
        self.chat_extension_url = kwargs['chat_extension_url']
        self.type = kwargs['type']

    def getagentid(self):
        return self.appinfo.getagentid()

    def getallow_userinfos(self):
        return self.getallow_userinfos()

    def getallow_partys(self):
        return self.allow_partys

    def getallow_tags(self):
        return self.allow_tags
