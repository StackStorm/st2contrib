from lib.wechatutil.appinfo import AppInfo

apiUrl = 'https://qyapi.weixin.qq.com/cgi-bin/agent/list'


def getapplist(factory):
    response = factory.get(apiUrl, None)
    if response['errcode'] != 0:
        factory.refreshtoken()
        response = factory.get(apiUrl, None)
    applist = [AppInfo(app) for app in response['agentlist']]
    return response['errcode'], applist, response['errmsg']
