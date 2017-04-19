import json
apiUrl = 'https://qyapi.weixin.qq.com/cgi-bin/message/send'


def send_msg(message, factory):
    response = factory.post(apiUrl, data=json.dumps(message.args))
    if response['errcode'] != 0:
        factory.refreshtoken()
        response = factory.post(apiUrl, data=json.dumps(message.args))
    return response['errcode'], response['errmsg']



