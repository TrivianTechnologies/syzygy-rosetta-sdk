# SPDX-License-Identifier: MPL-2.0
import json
import os
import subprocess
import sys
import pytest
from open_rosetta.beacon.demo import demonstrate

@pytest.mark.parametrize('scenario,verdict',[('current','SURVIVES'),('revoked','FAILS'),('unknown','UNRESOLVED')])
def test_cli(scenario,verdict):
    p=subprocess.run([sys.executable,'-m','open_rosetta.beacon.local','--consent','--scenario',scenario],capture_output=True,text=True)
    assert p.returncode==0
    r=json.loads(p.stdout)
    assert r['verdict']==verdict and r['authorizes_execution'] is False


def test_no_consent():
    p=subprocess.run([sys.executable,'-m','open_rosetta.beacon.local','--scenario','current'],capture_output=True,text=True)
    assert p.returncode!=0 and p.stdout==''


def test_no_operator_enable():
    env=dict(os.environ);env.pop('ROSETTA_LOCAL_ASSESSMENT',None)
    p=subprocess.run([sys.executable,'-m','open_rosetta.beacon.local_mcp'],env=env,capture_output=True,text=True)
    assert p.returncode!=0 and 'explicitly set' in p.stderr


def test_unknown_scenario():
    with pytest.raises(ValueError):demonstrate('execute')
