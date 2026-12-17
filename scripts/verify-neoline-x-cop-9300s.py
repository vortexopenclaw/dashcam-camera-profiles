#!/usr/bin/env python3
"""Source-exact regression for the 2026-12-17 Neoline X-COP 9300s card scan, with negative controls."""
from copy import deepcopy
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import neoline_x_cop_9300s as n  # noqa: E402


def load(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def before(path):
    return json.loads(subprocess.check_output(['git', 'show', f'{n.BASELINE}:{path}'], cwd=ROOT))


profile = load(n.PROFILE)
old = before(n.PROFILE)

# Exact reviewed profile, derived only from the pinned baseline.
assert profile == n.apply(old)
assert (ROOT / n.PROFILE).read_bytes() == (json.dumps(profile, indent=2, ensure_ascii=False) + '\n').encode()
assert profile['id'] == 'neoline-9300s' and profile['manufacturer'] == 'Neoline' and profile['model'] == 'X-COP 9300s'
assert n.restore_profile(profile) == old

# Archive cohort retained exactly; the new sample is appended, not merged.
assert profile['video_samples'][:2] == old['video_samples']
assert [s['bitrate'] for s in profile['video_samples']] == ['~16.8 Mbps', '~8.2 Mbps', '16.776213-16.966175 Mbps']

# Index: only this camera changed, and it matches the profile.
index = load('docs/data/cameras.json')
assert next(c for c in index['cameras'] if c['id'] == n.ID) == profile
assert n.restore_loaded('docs/data/cameras.json', index)['cameras'] == [
    n.restore_profile(c) for c in index['cameras']]

# Filename grammar: synthetic names only.
pattern = re.compile(profile['filename_patterns'][0]['pattern'])
assert pattern.fullmatch('INF_20300101_120000.MP4')
for name in ('INF_20300101_120000.JPG', 'INF_20300101_120000xMP4', 'INF_20300101_1200.MP4',
             'EVT_20300101_120000.MP4', 'INF_20300101_120000.MP4.extra', 'XINF_20300101_120000.MP4'):
    assert not pattern.fullmatch(name), name

# Dossier: exact paired measurements; no original filenames or private identifiers.
dossier = load(n.DOSSIER)
pairs = [(s['file_size_bytes'], s['duration_seconds'], s['video_bitrate_kbps']) for s in dossier['samples']]
assert pairs == [(5718765, 2.533333333333333, 16966.174736842106), (25652565, 11.933333333333334, 16776.21318435754)]
assert all((s['width'], s['height'], s['playback_fps'], s['codec']) == (1920, 1080, 30.0, 'H.264') for s in dossier['samples'])
assert dossier['inventory']['recordings'] == 2 and dossier['inventory']['excluded_mp4_named_entries_without_video_metadata'] == 2
raw = (ROOT / n.DOSSIER).read_text()
assert not re.search(r'INF_\d{8}_\d{6}', raw) and 'source-1' not in raw and 'sourceIdentifier' not in raw
# Historical archive dossier keeps its original label.
assert 'Neoline 9300s' in (ROOT / 'docs/data/archive-20261008-evidence.json').read_text()

# Negative controls: any non-allowlisted mutation must survive restoration.
for key, value in (('model', '9300s changed'), ('manufacturer', 'Other')):
    bad = deepcopy(profile)
    bad[key] = value
    assert n.restore_profile(bad) != old, key
for path in (('evidence', 'level'), ('recording', 'driving_folders'), ('filename_patterns',), ('notes',)):
    bad = deepcopy(profile)
    target = bad
    for k in path[:-1]:
        target = target[k]
    target[path[-1]] = '__mutated__'
    assert n.restore_profile(bad) != old, path
bad = deepcopy(profile)
bad['video_samples'][0]['bitrate'] = '~99 Mbps'
assert n.restore_profile(bad) != old
bad = deepcopy(profile)
bad['video_samples'][-1]['bitrate'] = '16.8 Mbps'
assert n.restore_profile(bad) != old
bad = deepcopy(profile)
bad['sources'].pop()
assert n.restore_profile(bad) != old

print('Neoline X-COP 9300s passed: official name, card folders, Driving grammar, 2 exact paired samples; archive cohort unchanged')
