"""Exact allowlist for the owner Thinkware U3000 Pro bench power cohort.

Eight appended rows, one source entry, one profile fact/source, one README paragraph and the dataset
update date. Historical preservation guards strip exactly these; everything else stays byte-exact.
"""
from copy import deepcopy
import safe_drive_power  # exact later Safe Drive Solutions allowlist

BASELINE = '0b4c15d'
CAMERA = 'thinkware-u3000-pro'
SID = 'vortex-owner-u3000-pro-1.00.06-12v6'
DOSSIER = 'docs/data/thinkware-u3000-pro-power-evidence.json'
URL = 'https://vortexopenclaw.github.io/dashcam-camera-profiles/data/thinkware-u3000-pro-power-evidence.json'
VALUES = {  # id suffix: (mA, W at 12.6 V, category, state, mode)
    'energy-saving-idle': (8, 0.1008, 'impact-sleep', 'monitoring', 'Energy Saving Mode'),
    'energy-saving-recording': (294, 3.7044, 'impact-sleep', 'event-recording', 'Energy Saving Mode (event recording)'),
    'radar-idle': (13, 0.1638, 'radar', 'monitoring', 'Radar Parking Mode'),
    'radar-recording': (296, 3.7296, 'radar', 'event-recording', 'Radar Parking Mode (event recording)'),
    'motion-idle': (274, 3.4524, 'buffered-event', 'monitoring', 'Motion/Impact Detection'),
    'motion-recording': (275, 3.465, 'buffered-event', 'event-recording', 'Motion/Impact Detection (event recording)'),
    'timelapse-idle': (249, 3.1374, 'time-lapse', 'time-lapse', 'Time Lapse'),
    'timelapse-impact': (249, 3.1374, 'time-lapse', 'event-recording', 'Time Lapse (after impact)'),
}
METADATA_UPDATED = ('2026-11-24', '2026-12-31')
FACT = {'label': 'Vortex Radar parking power, firmware 1.00.06',
        'value': 'At 12.6 V with the 3-wire hardwire cable: Energy Saving 8 mA idle / 294 mA recording; Radar 13 mA idle / 296 mA recording. 2CH front and rear, no cabin camera or LTE module. Motion & Impact Detection 274 mA idle / 275 mA recording; Time Lapse 249 mA idle / 249 mA after impact.'}
SOURCE = {'kind': 'research', 'label': 'Vortex Radar U3000 Pro parking power readings', 'url': URL}
README_ADDITION = "The [owner Thinkware U3000 Pro power evidence](../docs/data/thinkware-u3000-pro-power-evidence.json) retains eight bench current readings on firmware 1.00.06 at 12.6 V through the 3-wire hardwire cable: Energy Saving 8 mA idle / 294 mA recording and Radar 13 mA idle / 296 mA recording, Motion & Impact Detection 274 mA idle / 275 mA recording, and Time Lapse 249 mA both idle and after impact. Watts are derived from the stated voltage and current. The setup is 2CH front and rear, with no cabin camera or LTE module connected. rcg530's separate U3000 Pro readings are unchanged.\n\n"
TOUCHED = {'parking/measurements.json', 'parking/sources.json', 'parking/metadata.json',
           f'profiles/{CAMERA}.json', 'docs/data/cameras.json', 'docs/data/parking-measurements.json'}
TOUCHED |= safe_drive_power.TOUCHED


def restore_rows(values, source_index=False):
    values = safe_drive_power.restore_rows(values, source_index)
    if source_index:
        return [v for v in deepcopy(values) if v['id'] != SID]
    return [v for v in deepcopy(values) if v['id'] not in {f'{SID}-{k}' for k in VALUES}]


def restore_profile(profile):
    profile = deepcopy(profile)
    if profile.get('id') == CAMERA and profile['technical_facts'][-1] == FACT:
        profile['technical_facts'].pop()
        assert profile['sources'].pop() == SOURCE
    return profile


def restore_metadata(value):
    value = deepcopy(value)
    if value.get('updated') == METADATA_UPDATED[1]:
        value['updated'] = METADATA_UPDATED[0]
    return value


def restore_readme(data):
    data = safe_drive_power.restore_readme(data)
    addition = README_ADDITION.encode()
    assert data.count(addition) == 1
    return data.replace(addition, b'', 1)


def restore_loaded(path, value):
    value = safe_drive_power.restore_loaded(path, value)
    if path == 'parking/measurements.json':
        return restore_rows(value)
    if path == 'parking/sources.json':
        return restore_rows(value, True)
    if path == 'parking/metadata.json':
        return restore_metadata(value)
    if path.startswith('profiles/'):
        return restore_profile(value)
    if path == 'docs/data/cameras.json':
        value = deepcopy(value)
        value['cameras'] = [restore_profile(c) for c in value['cameras']]
    if path == 'docs/data/parking-measurements.json':
        value = restore_metadata(value)
        rows, sources = len(value['measurements']), len(value['sources'])
        value['measurements'] = restore_rows(value['measurements'])
        value['sources'] = restore_rows(value['sources'], True)
        value['coverage']['measurements'] -= rows - len(value['measurements'])
        for key in ('sources', 'source_reviews_completed'):
            value['coverage'][key] -= sources - len(value['sources'])
    return value
