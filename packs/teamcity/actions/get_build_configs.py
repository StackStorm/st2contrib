from lib.action import TeamCityAction


class GetBuildConfigsAction(TeamCityAction):

    def run(self,):
        response = self._api_get('/buildTypes')

        return response
