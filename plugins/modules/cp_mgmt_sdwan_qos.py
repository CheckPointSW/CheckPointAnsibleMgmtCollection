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
module: cp_mgmt_sdwan_qos
short_description: Manages sdwan-qos objects on Checkpoint over Web Services API
description:
  - Manages sdwan-qos objects on Checkpoint devices including creating, updating and removing objects.
  - All operations are performed over Web Services API.
  - Available from R82.20 JHF management version.
version_added: "7.1.0"
author: "Dor Berenstein (@chkp-dorbe)"
options:
  name:
    description:
      - Object name.
    type: str
    required: True
  priority:
    description:
      - Priority assigned to network traffic.
    type: str
    choices: ['low', 'medium', 'high', 'critical']
  bandwidth_guarantee:
    description:
      - Minimum guaranteed bandwidth.
    type: dict
    suboptions:
      enabled:
        description:
          - Enable bandwidth configuration.
        type: bool
      unit:
        description:
          - Bandwidth unit type.
        type: str
        choices: ['percentage of total bandwidth', 'mbps']
      value:
        description:
          - Bandwidth value. Range, 1-100 for percentage, at least 1 for mbps. Required when enabled is true.
        type: int
  bandwidth_limit:
    description:
      - Maximum bandwidth allocation.
    type: dict
    suboptions:
      enabled:
        description:
          - Enable bandwidth configuration.
        type: bool
      unit:
        description:
          - Bandwidth unit type.
        type: str
        choices: ['percentage of total bandwidth', 'mbps']
      value:
        description:
          - Bandwidth value. Range, 1-100 for percentage, at least 1 for mbps. Required when enabled is true.
        type: int
  dscp_tagging:
    description:
      - DSCP tagging configuration.
    type: dict
    suboptions:
      enabled:
        description:
          - Enable dscp tagging.
        type: bool
      dscp:
        description:
          - UID or name of DSCP Traffic Class object. Required when enabled=true.
        type: str
  color:
    description:
      - Color of the object. Should be one of existing colors.
    type: str
    choices: ['aquamarine', 'black', 'blue', 'crete blue', 'burlywood', 'cyan', 'dark green', 'khaki', 'orchid', 'dark orange', 'dark sea green',
             'pink', 'turquoise', 'dark blue', 'firebrick', 'brown', 'forest green', 'gold', 'dark gold', 'gray', 'dark gray', 'light green', 'lemon chiffon',
             'coral', 'sea green', 'sky blue', 'magenta', 'purple', 'slate blue', 'violet red', 'navy blue', 'olive', 'orange', 'red', 'sienna', 'yellow']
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
  domains_to_process:
    description:
      - Indicates which domains to process the commands on. It cannot be used with the details-level full, must be run from the System Domain only and
        with ignore-warnings true. Valid values are, CURRENT_DOMAIN, ALL_DOMAINS_ON_THIS_SERVER.
    type: list
    elements: str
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
- name: add-sdwan-qos
  cp_mgmt_sdwan_qos:
    comments: QoS policy for business-critical traffic
    name: High-Priority-QoS
    priority: high
    state: present

- name: set-sdwan-qos
  cp_mgmt_sdwan_qos:
    comments: Updated to critical priority
    name: High-Priority-QoS
    priority: critical
    state: present

- name: delete-sdwan-qos
  cp_mgmt_sdwan_qos:
    name: Limited-Bandwidth-QoS
    state: absent
"""

RETURN = """
cp_mgmt_sdwan_qos:
  description: The checkpoint object created or updated.
  returned: always, except when deleting the object.
  type: dict
"""

from ansible.module_utils.basic import AnsibleModule
from ansible_collections.check_point.mgmt.plugins.module_utils.checkpoint import checkpoint_argument_spec_for_objects, api_call


def main():
    argument_spec = dict(
        name=dict(type='str', required=True),
        priority=dict(type='str', choices=['low', 'medium', 'high', 'critical']),
        bandwidth_guarantee=dict(type='dict', options=dict(
            enabled=dict(type='bool'),
            unit=dict(type='str', choices=['percentage of total bandwidth', 'mbps']),
            value=dict(type='int')
        )),
        bandwidth_limit=dict(type='dict', options=dict(
            enabled=dict(type='bool'),
            unit=dict(type='str', choices=['percentage of total bandwidth', 'mbps']),
            value=dict(type='int')
        )),
        dscp_tagging=dict(type='dict', options=dict(
            enabled=dict(type='bool'),
            dscp=dict(type='str')
        )),
        color=dict(type='str', choices=['aquamarine', 'black', 'blue', 'crete blue', 'burlywood', 'cyan', 'dark green',
                                        'khaki', 'orchid', 'dark orange', 'dark sea green', 'pink', 'turquoise', 'dark blue', 'firebrick', 'brown',
                                        'forest green', 'gold', 'dark gold', 'gray', 'dark gray', 'light green', 'lemon chiffon', 'coral', 'sea green',
                                        'sky blue', 'magenta', 'purple', 'slate blue', 'violet red', 'navy blue', 'olive', 'orange', 'red', 'sienna',
                                        'yellow']),
        comments=dict(type='str'),
        details_level=dict(type='str', choices=['uid', 'standard', 'full']),
        domains_to_process=dict(type='list', elements='str'),
        tags=dict(type='list', elements='str'),
        ignore_warnings=dict(type='bool'),
        ignore_errors=dict(type='bool')
    )
    argument_spec.update(checkpoint_argument_spec_for_objects)

    module = AnsibleModule(argument_spec=argument_spec, supports_check_mode=True)
    api_call_object = 'sdwan-qos'

    result = api_call(module, api_call_object)
    module.exit_json(**result)


if __name__ == '__main__':
    main()
