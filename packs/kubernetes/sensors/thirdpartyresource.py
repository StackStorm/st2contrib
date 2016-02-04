#!/usr/bin/env python
import base64
import sys
import json
import ast
from StringIO import StringIO
from swagger_client import *
from swagger_client_beta1 import *
# from git@github.com:mward29/python-k8sclient.git

from st2reactor.sensor.base import PollingSensor


class KubernetesSensorApi(PollingSensor):
    def __init__(self, sensor_service, config=None, poll_interval=None):
        super(KubernetesSensorApi, self).__init__(sensor_service=sensor_service,
                                                  config=config,
                                                  poll_interval=poll_interval)
    def setup(self):
        KUBERNETES_API_URL = self._config['kubernetes_api_url']
        auth = self._config['auth']
        encoded_auth = base64.b64encode(auth)
        Configuration().verify_ssl = False
        self.client = api_client.ApiClient(KUBERNETES_API_URL, 'Authorization', "Basic %s" % encoded_auth)
        pass

    def poll(self):
        global labels
        client = self.client
        api_beta1 = apis.ApisextensionsvbetaApi(client)
        j = api_beta1.list_third_party_resource()
    #    print(j)
        # Get a list of names from thirdpartyresource and populate them into the local datastore
        for i in xrange(len(j.items)):
            data = j.items[i].metadata
        #    print(data)
            data_object = j.items[i].metadata.name
            resource_version = j.items[i].metadata.resource_version
            labels = j.items[i].metadata.labels
            annotations = j.items[i].metadata.annotations
        #    print(labels_raw)
            if labels is not None:
                io = json.dumps(labels)
                n = json.loads(io)
                l = ast.literal_eval(n)
                print(type(l))
                print l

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

        #    print(data_str)
        #    newstr = data_str.replace("u\'", "\'")
    #        for x in data_dict:
    #            print x

        #    print(data_dict + "&&&&&&&&&&&&&&&&&&&&&&&")
    #        labels = list(j.items[i].metadata.labels)
    #        print(labels + "---------------------------------------")
            #    for l in xrange(len(j.items.metadata)):
            #        label_object = j.items[i].metadata.labels[l]
            #        print(label_object + "-------------------------------------")
                #print(j.items[i].metadata.labels + " -----------------------------------")
                #print(data)
                #        app = SwaggerApp._create_('https://master.michael.prsn.io/swaggerapi/api/v1')



                #print n['object']
            #labels_object = json.load(n)
        #    data_str = str(j.items[i].metadata.labels)
        #    self._sensor_service.set_value(name=('db' + str(resource_version)), value=str(data_object + "_" + resource_version))
        #    kvps = self._sensor_service.list_values()
        #    print(resource_version)
        #    print(kvps)
