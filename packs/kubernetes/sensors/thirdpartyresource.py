#!/usr/bin/env python
import base64
import sys
from swagger_client import *
from swagger_client_beta1 import *
# from git@github.com:mward29/python-k8sclient.git

from st2reactor.sensor.base import PollingSensor


class KubernetesSensorApi(PollingSensor):
    def __init__(self, sensor_service, config=None, poll_interval=None):
        super(KubernetesSensorApi, self).__init__(sensor_service=sensor_service,
                                                  config=config,
                                                  poll_interval=poll_interval)
#        kvps = self._sensor_service.list_values(local=False)
#        print(kvps)
    def setup(self):
        KUBERNETES_API_URL = self._config['kubernetes_api_url']
        auth = self._config['auth']
        encoded_auth = base64.b64encode(auth)
        Configuration().verify_ssl = False
        self.client = api_client.ApiClient(KUBERNETES_API_URL, 'Authorization', "Basic %s" % encoded_auth)
        pass

    def poll(self):
        client = self.client
        api_beta1 = apis.ApisextensionsvbetaApi(client)
        j = api_beta1.list_third_party_resource()

        # Get a list of names from thirdpartyresource and populate them into the local datastore
        for i in xrange(len(j.items)):
            data_object = j.items[i].metadata.name
            self._sensor_service.set_value(name=('db' + str(i)), value=str(data_object))
            kvps = self._sensor_service.list_values()
            print(kvps)
        pass

    def cleanup(self):
        pass

    def add_trigger(self, trigger):
        pass

    def update_trigger(self, trigger):
        pass

    def remove_trigger(self, trigger):
        pass

    def _process_message(self, message):
        pass
