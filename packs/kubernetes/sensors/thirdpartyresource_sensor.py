import base64
from swagger_client import *
from st2common.util import isotime
from st2reactor.sensor.base import PollingSensor

KUBERNETES_MASTER_URL='https://master.dev.prsn.io'
auth = 'admin:Bahvau9wHFhqzgqB'
#token = 'admin'
encoded_auth = base64.b64encode(auth)
Configuration.ssl_verify = False
#Configuration.cert_file = "/root/keys/ca.pem"
Configuration.key_file = "/root/keys/ca.pem"
client = api_client.ApiClient(KUBERNETES_MASTER_URL, 'Authorization', "Basic %s" % encoded_auth)
api = apis.ApivApi(client)
api.list_namespaced_node()
