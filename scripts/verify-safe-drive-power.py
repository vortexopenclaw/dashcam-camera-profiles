#!/usr/bin/env python3
"""Source-exact regression for Safe Drive Solutions readings, credit and full preservation."""
from copy import deepcopy
import csv
from decimal import Decimal
import json
from pathlib import Path
import subprocess
import safe_drive_power as s

R = Path(__file__).resolve().parents[1]
def load(path): return json.loads((R/path).read_text())
def old(path): return subprocess.check_output(['git', 'show', f'{s.BASELINE}:{path}'], cwd=R)


def verify(rows):
    by_id = {r['id']: r for r in rows if r['id'].startswith(s.PREFIX)}
    assert set(by_id) == {s.row_id(x) for x in s.ROWS}
    for x in s.ROWS:
        r = by_id[s.row_id(x)]
        assert (r['brand'], r['model'], r['mode_name'], r['category'], r['state'], r['current_ma']) == x[2:8], r['id']
        assert r['tester'] == s.TESTER and '@SafeDriveSolutions' in r['tester'] and r['source_url'] == s.BLOG + s.ARTICLES[x[0]][0]
        assert r['firmware'] is None and r['source_is_private'] is False
        if x[0] == 'comparison':
            assert (r['voltage_v'], r['installed_channels'], r['active_channels'], r['power_is_derived']) == (12.5, 2, None, True)
            assert Decimal(str(r['power_w'])) == Decimal('12.5') * x[7] / 1000
        else:
            assert r['voltage_v'] is r['power_w'] is r['installed_channels'] is None and not r['power_is_derived']
    assert s.restore_rows(rows) == json.loads(old('parking/measurements.json'))


rows = load('parking/measurements.json')
verify(rows)
for path in ('parking/sources.json', 'docs/data/parking-measurements.json'):
    assert s.restore_loaded(path, load(path)) == json.loads(old(path)), path
assert s.restore_readme((R/'parking/README.md').read_bytes()) == old('parking/README.md')
new_csv = list(csv.DictReader((R/'docs/data/parking-measurements.csv').open()))
assert s.restore_rows(new_csv) == list(csv.DictReader(old('docs/data/parking-measurements.csv').decode().splitlines()))
for target, key, value in ((s.row_id(s.ROWS[0]), 'tester', 'Vortex Radar'), (s.row_id(s.ROWS[8]), 'power_w', 0.02), ('vortex-sheet-row-9', 'current_ma', 2)):
    bad = deepcopy(rows)
    next(r for r in bad if r['id'] == target)[key] = value
    try:
        verify(bad)
    except AssertionError:
        continue
    raise AssertionError(f'mutation accepted: {target}')
print('Safe Drive Solutions verified: 13 credited rows source-exact, unknowns left blank, all prior data exact')
