"""Exact allowlist for the 2026-12-17 Neoline X-COP 9300s card-scan update.

The update renames the display model to the official "X-COP 9300s" (stable ID unchanged),
adds the observed card folder layout, Driving filename grammar, one card-scan video sample,
one technical fact, two sources and two notes. Everything else must remain byte-exact; the
historical archive dossier keeps its original "Neoline 9300s" label.
"""
from copy import deepcopy

BASELINE = '864f227'
ID = 'neoline-9300s'
PROFILE = 'profiles/neoline-9300s.json'
DOSSIER = 'docs/data/neoline-x-cop-9300s-card-scan-evidence.json'
DOSSIER_URL = 'https://vortexopenclaw.github.io/dashcam-camera-profiles/data/neoline-x-cop-9300s-card-scan-evidence.json'
OFFICIAL_URL = 'https://neoline.com/product-neoline-x-cop-9300s/'

OLD = {
    'model': '9300s',
    'evidence': {
        'level': 'technical-sample',
        'status': 'reference_only',
        'confidence': 'measured sample',
        'note': 'Measured owner-attributed archive clips, not a complete card scan. Original card folder layout remains unverified.',
    },
    'channel_variants': [],
    'recording': {'driving_folders': [], 'parking_folders': [], 'other_folders': [], 'parking_modes': []},
    'filename_patterns': [],
    'notes': [],
}

NEW = {
    'model': 'X-COP 9300s',
    'evidence': {
        'level': 'card-validated',
        'status': 'observed card folder structure and individual video headers',
        'confidence': 'Owner-submitted Card Scanner report; Vortex Radar test unit',
        'note': 'Folder layout and Driving filename grammar from one completed card scan with two short power-on clips. '
                'Earlier archive clips remain a separate cohort. Firmware and quality setting were not recorded.',
    },
    'channel_variants': [{
        'channels': 1,
        'roles': ['front'],
        'variant': None,
        'validation': 'official single-camera specification and owner-declared 1-channel scan',
    }],
    'recording': {
        'driving_folders': [{
            'path': 'Driving',
            'mode': 'driving',
            'importable': True,
            'validation': 'app_submission_card_inventory',
            'notes': ['Two short power-on clips observed. Two 4 KB MP4-named entries had no readable video metadata and are not counted as recordings.'],
        }],
        'parking_folders': [{
            'path': 'Parking',
            'mode': 'parking',
            'importable': True,
            'validation': 'app_submission_card_inventory',
            'notes': ['Present but empty on the scanned card; parking mode was off. Parking filename grammar not yet observed.'],
        }],
        'other_folders': [{
            'path': 'Event',
            'mode': 'event',
            'importable': True,
            'validation': 'app_submission_card_inventory',
            'notes': ['Present but empty on the scanned card. Event filename grammar not yet observed.'],
        }],
        'parking_modes': [],
    },
    'filename_patterns': [{
        'pattern': r'^INF_(\d{8})_(\d{6})\.MP4$',
        'applies_to': ['Driving'],
        'modes': {},
        'channels': {},
        'default_channel': 'front',
        'timestamp_format': 'YYYYMMDD_HHMMSS',
    }],
    'notes': [
        'Short power-on clips are valid size, duration and bitrate measurements; they do not establish the configured loop length.',
        'Observed filename dates reflected an unset camera clock and are not recording times.',
    ],
}

SAMPLE = {
    'channel': 'front',
    'mode': 'driving',
    'codec': 'H.264',
    'resolution': '1920x1080',
    'fps': '30',
    'bitrate': '16.776213-16.966175 Mbps',
    'container': 'MP4',
    'source': 'app_submission',
    'recording_configuration': '1-channel front',
    'settings_note': 'Card scan 2026-12-17: two short power-on clips (2.53 s and 11.93 s), video-track rates. Quality setting and firmware not recorded. '
                     'See docs/data/neoline-x-cop-9300s-card-scan-evidence.json.',
}
FACT = {
    'label': '2026-12-17 card scan',
    'value': 'Completed scan: Driving, Event and Parking folders at the card root. Driving held 2 MP4 recordings named INF_YYYYMMDD_HHMMSS.MP4; '
             'Event and Parking were empty with parking mode off. Root support files are not published.',
}
SOURCES = [
    {'kind': 'source', 'label': 'Official NEOLINE X-COP 9300s product page', 'url': OFFICIAL_URL},
    {'kind': 'source', 'label': 'Vortex Radar test unit; 2026-12-17 card scan measurements', 'url': DOSSIER_URL},
]
TOUCHED = {PROFILE, 'docs/data/cameras.json'}


def apply(profile):
    """Build the reviewed profile from the exact baseline profile."""
    profile = deepcopy(profile)
    assert profile['id'] == ID
    for key, old in OLD.items():
        assert profile[key] == old, key
        profile[key] = deepcopy(NEW[key])
    profile['video_samples'].append(deepcopy(SAMPLE))
    profile['technical_facts'].append(deepcopy(FACT))
    profile['sources'].extend(deepcopy(SOURCES))
    return profile


def restore_profile(profile):
    """Undo only the exact allowlisted additions; any other mutation survives and fails equality."""
    profile = deepcopy(profile)
    if profile.get('id') != ID or profile.get('model') != NEW['model']:
        return profile
    for key, new in NEW.items():
        if profile[key] == new:
            profile[key] = deepcopy(OLD[key])
    if profile['video_samples'] and profile['video_samples'][-1] == SAMPLE:
        profile['video_samples'].pop()
    if profile['technical_facts'] and profile['technical_facts'][-1] == FACT:
        profile['technical_facts'].pop()
    if profile['sources'][-len(SOURCES):] == SOURCES:
        del profile['sources'][-len(SOURCES):]
    return profile


def restore_loaded(path, value):
    if path == PROFILE:
        return restore_profile(value)
    if path == 'docs/data/cameras.json':
        value = deepcopy(value)
        value['cameras'] = [restore_profile(c) for c in value['cameras']]
        return value
    return value
