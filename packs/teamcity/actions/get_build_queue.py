from lib.action import TeamCityAction


class GetBuildQueueAction(TeamCityAction):

    def run(self):
        response = self._api_get('/buildQueue')
        return response
