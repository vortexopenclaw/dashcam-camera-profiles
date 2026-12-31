"""Exact allowlist for the 2026-12-30 E1 Pro S parking-mode and VT-EFK061 card update.

The update only appends: one filename pattern, five video samples, one parking mode, one fact,
one source and two notes. Everything recorded earlier must remain exact.
"""
from copy import deepcopy

BASELINE = '07b6ee4'
ID = 'vantrue-e1-pro-s'
PROFILE = 'profiles/vantrue-e1-pro-s.json'
DOSSIER = 'docs/data/e1-pro-s-parking-mode-evidence.json'
ADDITIONS = {'filename_patterns': [{'pattern': '^(\\d{8})_(\\d{6})_(\\d{5})_([BM])_(A)\\.MP4$',
                        'applies_to': ['Normal', 'Event'],
                        'modes': {'B': 'Startup clip (TurboBoot), observed in Normal', 'M': 'Observed once in Event; manual recording assumed'},
                        'channels': {'A': 'front'},
                        'timestamp_format': 'YYYYMMDD_HHMMSS'}],
 'video_samples': [{'channel': 'front',
                    'mode': 'driving',
                    'codec': 'H.264',
                    'resolution': '3840x2160',
                    'fps': '30',
                    'bitrate': '31.944-35.744 Mbps',
                    'container': 'MP4',
                    'source': 'read-only card header review',
                    'recording_configuration': 'vt-efk061-platepix',
                    'settings_note': 'Firmware VT-EFK061 and PlatePix, owner-reported; HDR unspecified. 107 full 60-second Normal clips.'},
                   {'channel': 'front',
                    'mode': 'startup (TurboBoot)',
                    'codec': 'H.264',
                    'resolution': '3840x2160',
                    'fps': '30',
                    'bitrate': '17.166-23.809 Mbps',
                    'container': 'MP4',
                    'source': 'read-only card header review',
                    'recording_configuration': 'vt-efk061-platepix',
                    'settings_note': 'Firmware VT-EFK061 and PlatePix, owner-reported; HDR unspecified. 8 Normal-folder B clips, 6.7-15.0 seconds.'},
                   {'channel': 'front',
                    'mode': 'parking / motion detection',
                    'codec': 'H.264',
                    'resolution': '3840x2160',
                    'fps': '30',
                    'bitrate': '20.038-20.870 Mbps',
                    'container': 'MP4',
                    'source': 'read-only card header review',
                    'recording_configuration': 'vt-efk061-platepix-motion',
                    'settings_note': 'Firmware VT-EFK061 and PlatePix, owner-reported; HDR unspecified. 316 Parking-folder P clips, 10.7-36.0 '
                                     'seconds, with audio.'},
                   {'channel': 'front',
                    'mode': 'parking / collision detection',
                    'codec': 'H.264',
                    'resolution': '3840x2160',
                    'fps': '30',
                    'bitrate': '20.505-20.974 Mbps',
                    'container': 'MP4',
                    'source': 'read-only card header review',
                    'recording_configuration': 'vt-efk061-platepix-collision',
                    'settings_note': 'Firmware VT-EFK061 and PlatePix, owner-reported; HDR unspecified. 6 Parking-folder E clips, 30.0 seconds, with '
                                     'audio.'},
                   {'channel': 'front',
                    'mode': 'parking / always on video with impact',
                    'codec': 'H.264',
                    'resolution': '3840x2160',
                    'fps': '30',
                    'bitrate': '20.465-20.532 Mbps',
                    'container': 'MP4',
                    'source': 'read-only card header review',
                    'recording_configuration': 'aov-1s-impact',
                    'settings_note': 'Two owner-labeled E clips at 1 second per frame; firmware and quality not recorded. Playback 30.0 and 25.8 '
                                     'seconds covers 900 and 171 seconds of recording. No audio track.'}],
 'technical_facts': [{'label': 'Telling parking modes apart',
                      'value': 'AOV and Collision Detection both save E_A files, so compare recorded time (modified date minus filename start) with '
                               'playback time. AOV records much longer than it plays: a 30-second clip at 1 second per frame covers 15 minutes. '
                               'Motion (P_A) and Collision (E_A) clips play about 4-5 seconds longer than the recorded time because they start '
                               'before the filename time.'}],
 'sources': [{'kind': 'source',
              'label': 'Parking mode recognition and VT-EFK061 card measurements',
              'url': 'https://github.com/vortexopenclaw/dashcam-camera-profiles/blob/main/docs/data/e1-pro-s-parking-mode-evidence.json'}],
 'notes': ['A later card on VT-EFK061 adds separate motion, collision, startup and driving cohorts, and two owner-labeled clips confirm that one AOV '
           'file can switch from time-lapse to normal speed after an impact. Earlier VT-EFI242 observations and their limits are unchanged.',
           'On the later card, the Event folder held three videos and B and M filename tokens were observed. Earlier empty-Event and N/P/E/T '
           'statements describe the earlier reviews.']}
PARKING_MODES = ['Motion detection']
TOUCHED = {PROFILE, 'docs/data/cameras.json'}


def lists(profile):
    """Yield each appended-to list with its exact additions."""
    for key, added in ADDITIONS.items():
        yield profile[key], added
    yield profile['recording']['parking_modes'], PARKING_MODES


def apply(profile):
    """Build the reviewed profile from the exact baseline profile."""
    profile = deepcopy(profile)
    assert profile['id'] == ID
    for target, added in lists(profile):
        target.extend(deepcopy(added))
    return profile


def restore_profile(profile):
    """Undo only the exact additions; any other change survives and fails equality."""
    profile = deepcopy(profile)
    if profile.get('id') == ID:
        for target, added in lists(profile):
            if target[-len(added):] == added:
                del target[-len(added):]
    return profile


def restore_loaded(path, value):
    if path == PROFILE:
        return restore_profile(value)
    if path == 'docs/data/cameras.json':
        value = deepcopy(value)
        value['cameras'] = [restore_profile(c) for c in value['cameras']]
    return value
