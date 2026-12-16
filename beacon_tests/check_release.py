# SPDX-License-Identifier: MPL-2.0
"""Offline Beacon publication gate. Run from a full clone with jsonschema installed."""
from datetime import date
import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
REPO = 'TrivianTechnologies/syzygy-rosetta-sdk'
RAW = 'https://raw.githubusercontent.com/' + REPO + '/'
WEB = 'https://github.com/' + REPO + '/blob/'
HISTORY = 'a69870204c4c4fb6f3f5194d15780d04232fcf73'
PATHS = dict(guide='docs/BEACON_INTEGRATION.md', schema='discovery/schema.json',
             security='SECURITY.md', lock='deploy/beacon/linux-py312.lock',
             openapi='discovery/openapi-candidate.json', listing_source='discovery/listing.md',
             handoff='docs/BEACON_HANDOFF.md', cli='docs/BEACON_AGENT_CLI.json',
             mcp='docs/BEACON_AGENT_MCP.json', replay='docs/BEACON_REPLAY.json')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), 'duplicate JSON member')
    return dict(pairs)


def load(path):
    return json.loads(read(path), object_pairs_hook=unique)


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def claims(text):
    rows = re.findall(r'<!-- claim:(C\d+) -->\n([^\n]+)', text)
    require(len(rows) == text.count('<!-- claim:') == 8, 'T2 missing or extra claim')
    return dict(rows)


def check_copy(m, guide, listing):
    a, b = claims(guide), claims(listing)
    require(a == b and a.keys() == m['claim_map'].keys(), 'T2 claim drift')
    for paths in m['claim_map'].values():
        for path in paths:
            node = m
            for key in path.split('.'):
                node = node[int(key)] if isinstance(node, list) else node[key]
    anchors = {
        'C1': ['authorizes_execution: false', 'grants no permission', 'never executes'],
        'C2': ['synthetic: true', 'verify no real identity', 'Errors yield no assessment'],
        'C3': ['An agent can supply both', 'Neither check identifies', 'consent: true'],
        'C4': ['stops startup', 'if the runtime allows', 'Both MCP checks are required',
               'Enablement grants no authority'],
        'C5': ['neither human identity nor consent provenance', 'human-controlled trust boundary'],
        'C6': ['neither enforces nor attests', 'outside the agent’s control'],
        'C7': [m['evidence_summary']['as_of'], 'commissioned testing and controlled discovery are documented',
               'Independent third-party execution and organic adoption remain unknown'],
        'C8': ['no hosted assessment endpoint or remote MCP server', 'Never send Beacon requests',
               'TRIA Conversational Sandbox'],
    }
    for scenario, outcome in m['assessment_semantics']['scenarios'].items():
        anchors['C2'].append(f'`{scenario}` returns `{outcome}`')
    for k, words in anchors.items():
        require(all(w in a[k] for w in words), f'T2 meaning changed in {k}')
    for gate in m['gates']:
        env = gate['id'] == 'mcp_enablement_env'
        block = a['C4' if env else 'C3']
        require(gate['id'] in block and gate['parameter'] in block.replace(': ', ':')
                and gate['agent_suppliable'] == ('depends_on_runtime' if env else 'yes'),
                'T3 gate mismatch')
    require(m['gate_combination']['mcp'] == 'all_of', 'T3 both checks required')
    risky = (r'\b(verified consent|human-approved|authorized by Beacon|independently|'
             r'Beacon (?:grants|verifies|enforces) (?:permission|approval|authorization)|'
             r'organic adoption (?:confirmed|established)|Render|disk|provider credentials|'
             r'bandwidth|billing)\b|authorizes_execution["`]?\s*:\s*true|\{\{[A-Z_]+\}\}')
    for surface in [guide, listing, json.dumps(m, ensure_ascii=False)]:
        require(not re.search(risky, surface, re.I), 'T5 unsafe or unresolved wording')
    for surface in [guide, listing]:
        require(surface.startswith('# ' + m['name'] + '\n'), 'T6 name mismatch')
        runtime = m['reviewed_revision']
        require('/commit/' + runtime in surface and f'`{runtime}`' in surface, 'T7 review link')
        require(set(re.findall(r'/commit/([a-f0-9]{40})', surface)) == {runtime}, 'T7 other pin')
    require(re.findall(r'git checkout --detach (\S+)', guide) == [runtime] and
            'test "$(git rev-parse HEAD)" = '+runtime in guide, 'T7 checkout mismatch')


def check_evidence(m):
    summary = m['evidence_summary']
    date.fromisoformat(summary['as_of'])
    entries = m['evidence']
    require(sorted(e['id'] for e in entries) == ['cli', 'mcp', 'replay'], 'T4 scope changed')
    for item in entries:
        p = item['properties']
        trial = item['id'] != 'replay'
        require(p['commissioned_testing'] is True and item['commissioned_by'] == m['publisher']
                and p['independent_execution'] is False and p['organic_adoption'] is False
                and p['controlled_discovery'] is trial and item['separately_configured'] is trial,
                'T4 unsupported attribution')
        require(item['evaluator_given'] == ('discovery_url' if trial else 'instructions'), 'T4 seed')
        record = load(PATHS[item['id']])
        if trial:
            require(record.get('discovery_start', record.get('starting_url')) == m['landing_page'],
                    'T4 unrecorded start')
            tested = record.get('source_revision', record.get('revision'))
        else:
            tested = m['reviewed_revision']
            require(tested == record['reviewed_revision'] and record['as_of'] == summary['as_of'],
                    'T4 replay pin')
        require(tested == item['reviewed_revision'], 'T4 historical revision')
    for axis in m['evidence_definitions']:
        positive = any(e['properties'][axis] is True for e in entries)
        require(summary[axis] == ('present' if positive else 'unknown'), 'T4 evidence mismatch')


def check_pins(m, history):
    runtime, docs = m['reviewed_revision'], m['artifact_revision']
    require(runtime == m['installation']['checkout'] and runtime != docs, 'T7 runtime scope')
    require(m['documentation'] == WEB + docs + '/' + PATHS['guide'], 'T7 guide URL')
    require(m['openapi_candidate'] == RAW + docs + '/' + PATHS['openapi'], 'T7 candidate URL')
    for name, item in list(m['resources'].items()) + [(e['id'], e) for e in m['evidence']]:
        rev = runtime if name == 'lock' else HISTORY if name in ('cli', 'mcp') else docs
        path = PATHS[name]
        require(item['revision'] == rev and item['path'] == path and
                item['url'] == RAW + rev + '/' + path, 'T7 mismatched resource ' + name)
        body = (ROOT / path).read_bytes()
        require(hashlib.sha256(body).hexdigest() == item['sha256'], 'T7 digest ' + name)
        if history:
            require(git('show', rev + ':' + path) == body, 'T7 Git mismatch ' + name)
    if history:
        require(git('rev-parse', '--is-shallow-repository').strip() == b'false', 'full clone required')
        for left, right in [(HISTORY, runtime), (runtime, docs), (docs, 'HEAD')]:
            git('merge-base', '--is-ancestor', left, right)
        def dependencies(data):
            spec = tomllib.loads(data)
            project = spec['project']
            extras = project['optional-dependencies']
            return (spec['build-system'], project['name'], project['version'], project['requires-python'],
                    project['dependencies'], extras['beacon'], extras['beacon-client'])
        require(dependencies(read('pyproject.toml')) ==
                dependencies(git('show', runtime + ':pyproject.toml').decode()), 'T7 packaging drift')
        for path in ('src/open_rosetta/beacon', 'src/open_rosetta/assessment.py', 'src/open_rosetta/__init__.py'):
            require(not git('diff', '--name-only', runtime, '--', path), 'T7 runtime drift ' + path)


def check_openapi(o):
    require(o['x-deployment-status'] == 'undeployed' and o['x-invocable'] is False and
            o['info']['title'].startswith('UNDEPLOYED') and
            [s['url'] for s in o['servers']] == ['https://rosetta-beacon.invalid'], 'HTTP candidate')
    require(set(o['paths']) == {'/.well-known/rosetta-beacon.json', '/v1/assess'}, 'unexpected path')
    for path, method in [('/v1/assess', 'post'), ('/.well-known/rosetta-beacon.json', 'get')]:
        group = o['paths'][path]
        require(set(group) == {method} and 'servers' not in group[method] and
                group[method]['x-invocable'] is False, 'HTTP override')
    post = o['paths']['/v1/assess']['post']
    require(post['security'] == [{'HTTPBearer': []}], 'missing bearer')


def verify(history=True):
    m = load('discovery/beacon.json')
    schema = load(PATHS['schema'])
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(m)
    check_copy(m, read(PATHS['guide']), read(PATHS['listing_source']))
    check_evidence(m)
    check_openapi(load(PATHS['openapi']))
    check_pins(m, history)


if __name__ == '__main__':
    if len(sys.argv) != 1:
        sys.exit('Run without arguments from a full Git clone.')
    verify()
    print('T1-T7 passed for repository sources and Git history. Live directory unchecked.')
