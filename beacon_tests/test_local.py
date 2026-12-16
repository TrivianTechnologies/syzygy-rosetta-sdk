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
    assert r['verdict']==verdict and r['authorizes_execution'] is False and r['synthetic'] is True


@pytest.mark.parametrize('flags', [[], ['--c'], ['--cons']])
def test_no_consent(flags):
    p=subprocess.run([sys.executable,'-m','open_rosetta.beacon.local','--scenario','current',*flags],capture_output=True,text=True)
    assert p.returncode==2 and p.stdout==''


@pytest.mark.parametrize('setting', [None, '', 'Enabled', 'true', 'enabled '])
def test_no_operator_enable(setting):
    env=dict(os.environ);env.pop('ROSETTA_LOCAL_ASSESSMENT',None)
    if setting is not None:
        env['ROSETTA_LOCAL_ASSESSMENT'] = setting
    p=subprocess.run([sys.executable,'-m','open_rosetta.beacon.local_mcp'],env=env,capture_output=True,text=True,input='',timeout=15)
    assert p.stdout == ''
    assert p.returncode!=0 and 'explicitly set' in p.stderr


def test_unknown_scenario():
    with pytest.raises(ValueError):demonstrate('execute')


def test_no_assessment_before_acknowledgement(monkeypatch):
    from open_rosetta.beacon import local
    monkeypatch.setattr(local, 'demonstrate', lambda *_: pytest.fail('assessment attempted'))
    monkeypatch.setattr(sys, 'argv', ['local', '--scenario', 'current'])
    with pytest.raises(SystemExit) as exc:
        local.main()
    assert exc.value.code == 2
