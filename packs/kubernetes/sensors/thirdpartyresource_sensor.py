import time
from pykube import config
from pykube import http

from st2common.util import isotime
from st2reactor.sensor.base import PollingSensor

config = config.KubeConfig("/root/.kube/config")
#config.set_current_context("default")
con = http.HTTPClient(config)

con.request("endpoints", url="/")
