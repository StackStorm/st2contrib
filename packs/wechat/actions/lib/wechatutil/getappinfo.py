from lib.wechatutil.wechatapp import WechatApplication
apiUrl = 'https://qyapi.weixin.qq.com/cgi-bin/agent/get'

def getappinfo(id, factory):
    payload = {"agentid": id}
    response = factory.get(apiUrl, payload)
    if response['errcode'] != '0':
        factory.refreshtoken();
        response = factory.get(apiUrl, payload)
    if response['errcode'] == '0':
        return 0, WechatApplication(response), None
    else:
        return int(response['errcode']), None, response['errmsg']

