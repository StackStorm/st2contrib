# TeamCity Integration Pack

This package creates a basic integration with TeamCity

## Configuration

* `url` - FQDN to TeamCity Server (e.x.: http://teamcity.example.com)
* `username` - (optional) TeamCity Username
* `password` - (optional) TeamCity Password
* `version` - (optional) Version of API/Teamcity.  Defaults to latest version.

## Actions

* `build_job` - Initiates a configuration build within TeamCity
* `get_build_configs` - Lists all TeamCity build configurations
* `get_build_queue` - Lists all currently running TeamCity builds