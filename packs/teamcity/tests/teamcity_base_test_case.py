import yaml
import json

import requests_mock

from st2tests.base import BaseActionTestCase


class TeamCityBaseActionTestCase(BaseActionTestCase):
    __test__ = False

    def setUp(self):
        super(TeamCityBaseActionTestCase, self).setUp()

        self._blank_config = self.load_yaml('blank.yaml')
        self._full_config = self.load_yaml('full.yaml')

    def load_yaml(self, filename):
        return yaml.safe_load(self.get_fixture_content(filename))

    def load_json(self, filename):
        return json.loads(self.get_fixture_content(filename))

    @property
    def blank_config(self):
        return self._blank_config

    @property
    def full_config(self):
        return self._full_config

    def test_run_no_config(self):
        self.assertRaises(ValueError,
                          self.action_cls,
                          self.blank_config)

    def test_run_is_instance(self):
        action = self.get_action_instance(self.full_config)
        self.assertIsInstance(action, self.action_cls)
        self.assertEqual(action.url, "http://example.teamcityagent.com:8080")
        self.assertEqual(action.username, "testuser")
        self.assertEqual(action.password, "testpassword")

    def _get_mocked_action(self):
        action = self.get_action_instance(self.full_config)
        action.url = "mock://example.teamcityagent.com:8080"

        adapter = requests_mock.Adapter()
        action.session.mount('mock', adapter)

        return action, adapter

     def _get_action_status_code(self, method, url, status_code):
        action, adapter = self._get_mocked_action()
        action.url = "mock://example.teamcityagent.com:8080/"

        adapter.register_uri(method,
                             url,
                             status_code=status_code)
        return action, adapter
