#!/usr/bin/env python3
"""Source-exact regression for the owner U3000 Pro power cohort plus full preservation."""
from copy import deepcopy
import csv
from decimal import Decimal
import json
from pathlib import Path
import subprocess
import u3000_pro_power as u

R = Path(__file__).resolve().parents[1]
def load(path): return json.loads((R/path).read_text())
def old(path): return subprocess.check_output(['git', 'show', f'{u.BASELINE}:{path}'], cwd=R)


def verify(rows):
    cohort = {r['id'].removeprefix(u.SID + '-'): r for r in rows if r['id'].startswith(u.SID)}
    assert set(cohort) == set(u.VALUES)
    for key, (ma, watts, category, state, mode) in u.VALUES.items():
        r = cohort[key]
        assert (r['current_ma'], r['power_w'], r['category'], r['state'], r['mode_name']) == (ma, watts, category, state, mode), key
        assert Decimal(str(watts)) == Decimal('12.6') * ma / 1000 and r['power_is_derived'] and r['voltage_v'] == 12.6
        assert (r['brand'], r['model'], r['firmware'], r['tester']) == ('Thinkware', 'U3000 Pro', '1.00.06', 'Vortex Radar')
        # Setup confirmed by the owner; views active in each parking state were not.
        assert r['installed_channels'] == 2 and r['connectivity'] == 'No LTE module'
        assert all(r[k] is None for k in ('active_channels', 'wake_seconds', 'reported_startup_seconds', 'prebuffer_s'))
    assert u.restore_rows(rows) == json.loads(old('parking/measurements.json'))


rows = load('parking/measurements.json')
verify(rows)
for path in sorted(u.TOUCHED):
    assert u.restore_loaded(path, load(path)) == json.loads(old(path)), path
assert u.restore_readme((R/'parking/README.md').read_bytes()) == old('parking/README.md')
dossier = load(u.DOSSIER)
assert dossier['measurements'] == [r for r in rows if r['id'].startswith(u.SID)]
assert dossier['pending'] == ['Motion Detection', 'Time Lapse']
new_csv = list(csv.DictReader((R/'docs/data/parking-measurements.csv').open()))
assert u.restore_rows(new_csv) == list(csv.DictReader(old('docs/data/parking-measurements.csv').decode().splitlines()))
for target in (u.SID + '-radar-idle', 'rcg530-666875-1', 'vortex-sheet-row-11'):
    bad = deepcopy(rows)
    next(r for r in bad if r['id'] == target)['current_ma'] += 1
    try:
        verify(bad)
    except AssertionError:
        continue
    raise AssertionError(f'mutation accepted: {target}')
print('U3000 Pro owner power verified: 4 source-exact rows, unknowns left unknown, all prior data exact')
