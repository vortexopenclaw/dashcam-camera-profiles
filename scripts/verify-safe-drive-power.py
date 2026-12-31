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
        key = r['id'].removeprefix(s.PREFIX)
        volts, reported = s.VOLTS.get(x[0]), s.REPORTED_WATTS.get(key)
        assert r['voltage_v'] == volts and r['active_channels'] is None
        assert r['installed_channels'] == (2 if x[0] == 'comparison' else s.CHANNELS.get(key[-3:]))
        assert r['power_is_derived'] is bool(volts)
        assert (Decimal(str(r['power_w'])) == Decimal(str(volts)) * x[7] / 1000) if volts else r['power_w'] == reported
        assert r['review_status'] == ('needs-review' if key in s.NEEDS_REVIEW else 'verified')
        assert r['test_status'] == ('prototype' if x[0] == 'a329s-wake' else 'unknown')
    assert s.restore_rows(rows) == json.loads(old('parking/measurements.json'))


rows = load('parking/measurements.json')
verify(rows)
for path in ('parking/sources.json', 'docs/data/parking-measurements.json', *sorted(s.TOUCHED)):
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
print('Safe Drive Solutions verified: 26 credited rows source-exact, unknowns left blank, all prior data exact')
