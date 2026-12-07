#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Ansible module to manage CheckPoint Firewall (c) 2019
#
# Ansible is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# Ansible is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with Ansible.  If not, see <http://www.gnu.org/licenses/>.
#

from __future__ import (absolute_import, division, print_function)

__metaclass__ = type

ANSIBLE_METADATA = {'metadata_version': '1.1',
                    'status': ['preview'],
                    'supported_by': 'community'}

DOCUMENTATION = """
---
module: cp_mgmt_sdwan_rule
short_description: Manages sdwan-rule objects on Checkpoint over Web Services API
description:
  - Manages sdwan-rule objects on Checkpoint devices including creating, updating and removing objects.
  - All operations are performed over Web Services API.
  - Available from R82.20 JHF management version.
version_added: "7.1.0"
author: "Dor Berenstein (@chkp-dorbe)"
options:
  position:
    description:
      - Position in the rulebase. The use of values "top" and "bottom" may not be idempotent.
    type: str
  name:
    description:
      - Rule name.
    type: str
    required: True
  destination:
    description:
      - Collection of Network or Updatable objects identified by the name or UID.
    type: list
    elements: str
  destination_negate:
    description:
      - True if negate is set for destination.
    type: bool
  enabled:
    description:
      - Enable/Disable the rule.
    type: bool
  install_on:
    description:
      - Which Gateways identified by the name or UID to install the policy on.
    type: list
    elements: str
  qos:
    description:
      - Quality of Service parameter for the SD-WAN rule identified by name or UID.
    type: str
  service:
    description:
      - Collection of Service or Applications objects identified by the name or UID.
    type: list
    elements: str
  service_negate:
    description:
      - True if negate is set for service.
    type: bool
  source:
    description:
      - Collection of Network or Updatable objects identified by the name or UID.
    type: list
    elements: str
  source_negate:
    description:
      - True if negate is set for source.
    type: bool
  steering:
    description:
      - Traffic steering behavior for the SD-WAN rule identified by name or UID.
    type: str
  translated_source:
    description:
      - Translated Source for the SD-WAN rule identified by name or UID.
    type: str
  comments:
    description:
      - Comments string.
    type: str
  details_level:
    description:
      - The level of detail for some of the fields in the response can vary from showing only the UID value of the object to a fully detailed
        representation of the object.
    type: str
    choices: ['uid', 'standard', 'full']
  tags:
    description:
      - Collection of tag identifiers.
    type: list
    elements: str
  ignore_warnings:
    description:
      - Apply changes ignoring warnings.
    type: bool
  ignore_errors:
    description:
      - Apply changes ignoring errors. You won't be able to publish such a changes. If ignore-warnings flag was omitted - warnings will also be ignored.
    type: bool
extends_documentation_fragment: check_point.mgmt.checkpoint_objects
"""

EXAMPLES = """
- name: add-sdwan-rule
  cp_mgmt_sdwan_rule:
    comments: Example SD-WAN rule with all fields
    destination: Any
    enabled: true
    install_on: SD-WAN_GW
    name: SD-WAN Rule 1
    position: 1
    qos: Basic-QOS
    service:
      - http
      - https
    source:
      - host1
      - host2
    state: present
    steering: Bypass
    translated_source: According To Access Nat Policy

- name: set-sdwan-rule
  cp_mgmt_sdwan_rule:
    name: SD-WAN Rule 1
    enabled: false
    steering: Bypass
    state: present

- name: delete-sdwan-rule
  cp_mgmt_sdwan_rule:
    name: SD-WAN Rule 1
    state: absent
"""

RETURN = """
cp_mgmt_sdwan_rule:
  description: The checkpoint object created or updated.
  returned: always, except when deleting the object.
  type: dict
"""

from ansible.module_utils.basic import AnsibleModule
from ansible_collections.check_point.mgmt.plugins.module_utils.checkpoint import checkpoint_argument_spec_for_objects, api_call, api_call_for_rule


def main():
    argument_spec = dict(
        position=dict(type='str'),
        name=dict(type='str', required=True),
        destination=dict(type='list', elements='str'),
        destination_negate=dict(type='bool'),
        enabled=dict(type='bool'),
        install_on=dict(type='list', elements='str'),
        qos=dict(type='str'),
        service=dict(type='list', elements='str'),
        service_negate=dict(type='bool'),
        source=dict(type='list', elements='str'),
        source_negate=dict(type='bool'),
        steering=dict(type='str'),
        translated_source=dict(type='str'),
        comments=dict(type='str'),
        details_level=dict(type='str', choices=['uid', 'standard', 'full']),
        tags=dict(type='list', elements='str'),
        ignore_warnings=dict(type='bool'),
        ignore_errors=dict(type='bool')
    )
    argument_spec.update(checkpoint_argument_spec_for_objects)

    module = AnsibleModule(argument_spec=argument_spec, supports_check_mode=True)
    api_call_object = 'sdwan-rule'

    if module.params["position"] is None:
        result = api_call(module, api_call_object)
    else:
        result = api_call_for_rule(module, api_call_object)
    module.exit_json(**result)


if __name__ == '__main__':
    main()
