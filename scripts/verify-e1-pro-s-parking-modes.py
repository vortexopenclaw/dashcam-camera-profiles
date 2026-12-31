#!/usr/bin/env python3
"""Regression for the E1 Pro S parking-mode update, with negative controls."""
from copy import deepcopy
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import e1_pro_s_parking_modes as e  # noqa: E402

old = json.loads(subprocess.check_output(['git', 'show', f'{e.BASELINE}:{e.PROFILE}'], cwd=ROOT))
profile = json.loads((ROOT / e.PROFILE).read_text())
assert profile == e.apply(old) and e.restore_profile(profile) == old
index = json.loads((ROOT / 'docs/data/cameras.json').read_text())
assert next(c for c in index['cameras'] if c['id'] == e.ID) == profile

patterns = [re.compile(p['pattern']) for p in profile['filename_patterns']]
for token in 'NPETBM':
    assert sum(bool(p.fullmatch(f'20300101_120000_00001_{token}_A.MP4')) for p in patterns) == 1, token
for name in ('20300101_120000_00001_X_A.MP4', '20300101_120000_00001_B_B.MP4', '20300101_120000_00001_B_A.JPG',
             '20300101_120000_00001_M_A.MP4.extra', '20300101_120000_00001_B_AxMP4'):
    assert not any(p.fullmatch(name) for p in patterns), name

raw = (ROOT / e.DOSSIER).read_text()
assert not re.search(r'\d{8}_\d{6}', raw)
cohorts = {c['cohort']: c for c in json.loads(raw)['cohorts']}
assert sum(c['clip_count'] for k, c in cohorts.items() if k != 'aov-1s') == 470
# The published rules separate every published cohort.
for name, cohort in cohorts.items():
    low, high = cohort['recorded_minus_playback_seconds']
    if name == 'aov-1s':
        assert all(c['playback_seconds'] + 30 <= c['recorded_seconds'] <= c['playback_seconds'] * 60 + 10 for c in cohort['clips'])
    elif cohort['folder'] == 'Parking':
        assert -8 <= low <= high <= -2, name
    else:
        assert high < 30, name

for target in ('video_samples', 'notes', 'sources', 'filename_patterns', 'technical_facts'):
    bad = deepcopy(profile)
    bad[target].pop(0)
    assert e.restore_profile(bad) != old, target
    bad = deepcopy(profile)
    bad[target][-1] = '__changed__'
    assert e.restore_profile(bad) != old, target
bad = deepcopy(profile)
bad['model'] = 'E1 Pro'
assert e.restore_profile(bad) != old
print('E1 Pro S parking modes passed: additions only, 470 card videos and 2 AOV clips, rules separate every cohort')
