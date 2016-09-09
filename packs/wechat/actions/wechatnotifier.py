from st2actions.runners.pythonrunner import Action
from lib.wechatutil.wechatclient import WechatClient


class WechatNotifierAction(Action):
    def run(self, corpID, corpSecret, agentid, message, touser=None, togroup=None, totag=None):
        receivers = dict()
        if touser:
            receivers = {"touser": touser}

        if togroup:
            receivers.update({"toparty": togroup})

        if totag:
            receivers.update({"totag": totag})

        if len(receivers) == 0:
            raise KeyError('touser, togroup, totag can not be empty at the same time')

        wechatClient = WechatClient(corpID, corpSecret)
        wechatClient.sendTextMessage(agentid, message, **receivers)
        return
