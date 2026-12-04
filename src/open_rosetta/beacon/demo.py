# SPDX-License-Identifier: MPL-2.0
"""Dependency-free synthetic fixtures invoking the unchanged Rosetta engine."""
import hashlib
from open_rosetta.assessment import EvidenceBinding, Observation, PROFILE, SCHEMA, REQUIRED, EVIDENCE_VERSION, assess
POLICY = "beacon-synthetic-assessment/1"

def demonstrate(scenario):
    if scenario not in ("current", "revoked", "unknown"):
        raise ValueError("Unsupported synthetic scenario")
    binding = EvidenceBinding('synthetic:subject', 'synthetic:assessment',
        'synthetic:no-effect', hashlib.sha256(b'no-effect').hexdigest(),
        EVIDENCE_VERSION, 'synthetic:' + scenario)
    values = {k: True for k in REQUIRED}
    if scenario == 'revoked':
        values['consent_current'] = False
    if scenario == 'unknown':
        values['authority_current'] = None
    report = assess([Observation(k, values[k], 'fixture:' + scenario, binding) for k in REQUIRED],
                    profile=PROFILE, schema=SCHEMA, binding=binding)
    return dict(scenario=scenario, verdict=report.verdict.value,
        authorizes_execution=report.authorizes_execution, synthetic=True,
        diagnostics=list(report.diagnostics), profile=report.profile, schema=report.schema,
        policy=POLICY, evidence_kind='fixed host assertions; not real-world verification')

