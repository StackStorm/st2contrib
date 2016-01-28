#!/usr/bin/env python
import base64
from swagger_client import *
from swagger_client_beta1 import *
# from git@github.com:mward29/python-k8sclient.git

KUBERNETES_MASTER_URL='https://master.michael.prsn.io'
auth = 'admin:SOME_PASSWORD'
encoded_auth = base64.b64encode(auth)
Configuration().verify_ssl = False
client = api_client.ApiClient(KUBERNETES_MASTER_URL, 'Authorization', "Basic %s" % encoded_auth)
#api = apis.ApivApi(client)
#print(api.list_namespaced_namespace())
api_beta1 = apis.ApisextensionsvbetaApi(client)
print(api_beta1.watch_namespaced_third_party_resource('default', 'cron-tab.example.com'))
