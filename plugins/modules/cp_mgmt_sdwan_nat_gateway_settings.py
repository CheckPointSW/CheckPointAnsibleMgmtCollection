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
module: cp_mgmt_sdwan_nat_gateway_settings
short_description: Manages sdwan-nat-gateway-settings objects on Checkpoint over Web Services API
description:
  - Manages sdwan-nat-gateway-settings objects on Checkpoint devices including creating, updating and removing objects.
  - All operations are performed over Web Services API.
  - Available from R82.20 JHF management version.
version_added: "7.1.0"
author: "Dor Berenstein (@chkp-dorbe)"
options:
  gateway:
    description:
      - UID or name of the gateway object.
    type: str
    required: True
  overlay:
    description:
      - NAT decision for overlay traffic.
    type: dict
    suboptions:
      nat_action:
        description:
          - NAT action type.
        type: str
        choices: ['according to access nat policy', 'hide behind gateway', 'address range']
      ipv4_address:
        description:
          - IPv4 address or range for NAT translation. Required when nat-action is "address range". Format, a single IP address (192.168.1.10) or a
            range (192.168.1.10-192.168.1.20).
        type: str
      ipv6_address:
        description:
          - IPv6 address or range for NAT translation. Required when nat-action is "address range". Format, a single IP address (2001,DB8,,1) or a
            range (2001,DB8,,1-2001,DB8,,FFFF).
        type: str
  wan_links:
    description:
      - NAT decision per WAN Link.
    type: list
    elements: dict
    suboptions:
      identifier:
        description:
          - WAN-Link identified by the name or UID.
        type: str
      nat_action:
        description:
          - NAT action type.
        type: str
        choices: ['according to access nat policy', 'hide behind gateway', 'address range']
      ipv4_address:
        description:
          - IPv4 address or range for NAT translation. Required when nat-action is "address range". Format, a single IP address (192.168.1.10) or a
            range (192.168.1.10-192.168.1.20).
        type: str
      ipv6_address:
        description:
          - IPv6 address or range for NAT translation. Required when nat-action is "address range". Format, a single IP address (2001,DB8,,1) or a
            range (2001,DB8,,1-2001,DB8,,FFFF).
        type: str
  sdwan_nat:
    description:
      - UID or name of the parent SD-WAN NAT object.
    type: str
    required: True
  domains_to_process:
    description:
      - Indicates which domains to process the commands on. It cannot be used with the details-level full, must be run from the System Domain only and
        with ignore-warnings true. Valid values are, CURRENT_DOMAIN, ALL_DOMAINS_ON_THIS_SERVER.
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
- name: add-sdwan-nat-gateway-settings
  cp_mgmt_sdwan_nat_gateway_settings:
    gateway: gw-1
    overlay:
      ipv4_address: 10.20.30.40
      nat_action: address range
    sdwan_nat: nat-1
    state: present

- name: set-sdwan-nat-gateway-settings
  cp_mgmt_sdwan_nat_gateway_settings:
    gateway: gw-1
    overlay:
      ipv6_address: fd00::1-fd00::ffff
      nat_action: address range
    sdwan_nat: nat-1
    state: present

- name: delete-sdwan-nat-gateway-settings
  cp_mgmt_sdwan_nat_gateway_settings:
    gateway: gw-1
    sdwan_nat: nat-1
    state: absent
"""

RETURN = """
cp_mgmt_sdwan_nat_gateway_settings:
  description: The checkpoint object created or updated.
  returned: always, except when deleting the object.
  type: dict
"""

from ansible.module_utils.basic import AnsibleModule
from ansible_collections.check_point.mgmt.plugins.module_utils.checkpoint import checkpoint_argument_spec_for_objects, api_call


def main():
    argument_spec = dict(
        gateway=dict(type='str', required=True),
        overlay=dict(type='dict', options=dict(
            nat_action=dict(type='str', choices=['according to access nat policy', 'hide behind gateway', 'address range']),
            ipv4_address=dict(type='str'),
            ipv6_address=dict(type='str')
        )),
        wan_links=dict(type='list', elements='dict', options=dict(
            identifier=dict(type='str'),
            nat_action=dict(type='str', choices=['according to access nat policy', 'hide behind gateway', 'address range']),
            ipv4_address=dict(type='str'),
            ipv6_address=dict(type='str')
        )),
        sdwan_nat=dict(type='str', required=True),
        domains_to_process=dict(type='list', elements='str'),
        ignore_warnings=dict(type='bool'),
        ignore_errors=dict(type='bool')
    )
    argument_spec.update(checkpoint_argument_spec_for_objects)

    module = AnsibleModule(argument_spec=argument_spec, supports_check_mode=True)
    api_call_object = 'sdwan-nat-gateway-settings'

    result = api_call(module, api_call_object)
    module.exit_json(**result)


if __name__ == '__main__':
    main()
