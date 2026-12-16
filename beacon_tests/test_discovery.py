# SPDX-License-Identifier: MPL-2.0
import json
import pytest
from jsonschema import Draft202012Validator, ValidationError
import check_release as release


def test_release_sources():
    # Archives and shallow checkouts can check hashes, never attest ancestry.
    release.verify(history=False)


@pytest.mark.parametrize('keys,value', [
    (('assessment_semantics', 'results_are_permission'), True),
    (('assessment_semantics', 'authorizes_execution'), True),
    (('human_approval', 'enforced_by_beacon'), True),
    (('human_approval', 'attested_by_beacon'), True),
    (('gates', 0, 'is_authorization'), True),
    (('gates', 1, 'verifies_requester'), True),
    (('gates', 2, 'agent_suppliable'), 'no'),
    (('gate_combination', 'mcp'), 'any_of'),
    (('does_not_establish', 0), 'unsupported'),
    (('identity', 'organization_id'), 265938069),
    (('hosted_assessment_endpoint',), '/v1/assess'),
])
def test_reject_overclaims(keys, value):
    m = release.load('discovery/beacon.json')
    node = m
    for k in keys[:-1]:
        node = node[k]
    node[keys[-1]] = value
    with pytest.raises(ValidationError):
        Draft202012Validator(release.load(release.PATHS['schema'])).validate(m)


@pytest.mark.parametrize('before,after', [
    ('<!-- claim:C6 -->', ''), ('Rosetta Beacon', 'Rosetta Service'),
    ('cli_consent_flag', 'operator_approval'), ('grants no permission', 'grants permission'),
    ('Both MCP checks are required', 'Either check works'), ('remain unknown', 'are documented'),
    ('Never send Beacon requests', 'Send Beacon requests'), ('Start here', 'Verified consent'),
    ('Start here', 'Provider credentials'),
    ('2206535cb5c19fbc622888474bd3da9fa74002fc', 'f' * 40),
])
def test_bad_listing(before, after):
    listing = release.read(release.PATHS['listing_source'])
    assert before in listing
    with pytest.raises(ValueError):
        release.check_copy(release.load('discovery/beacon.json'), release.read(release.PATHS['guide']),
                           listing.replace(before, after))


@pytest.mark.parametrize('prop', ['independent_execution', 'organic_adoption'])
def test_commission_is_not_external_confirmation(prop):
    m = release.load('discovery/beacon.json')
    m['evidence_summary'][prop] = 'present'
    m['evidence'][0]['properties'][prop] = True
    with pytest.raises(ValueError):
        release.check_evidence(m)


def test_critical_resource_must_be_pinned():
    m = release.load('discovery/beacon.json')
    m['resources']['guide']['url'] = m['resources']['guide']['url'].replace(m['artifact_revision'], 'main')
    with pytest.raises(ValueError):
        release.check_pins(m, False)


def test_no_live_or_relative_server():
    o = release.load(release.PATHS['openapi'])
    for servers in ([], [{'url': '/'}], [{'url': 'https://example.org'}]):
        o['servers'] = servers
        with pytest.raises(ValueError):
            release.check_openapi(o)
    o = release.load(release.PATHS['openapi'])
    o['paths']['/v1/assess']['post']['servers'] = [{'url': '/'}]
    with pytest.raises(ValueError):
        release.check_openapi(o)


def test_duplicate_keys():
    with pytest.raises(ValueError):
        json.loads('{"permission":false,"permission":true}', object_pairs_hook=release.unique)
