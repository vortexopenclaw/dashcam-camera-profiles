"""Exact allowlist for current readings published by Safe Drive Solutions (@SafeDriveSolutions)."""
from copy import deepcopy

BASELINE = 'c930303'
TESTER = 'Safe Drive Solutions (@SafeDriveSolutions)'
BLOG = 'https://safedrivesolutions.com/blogs/resources/'
PREFIX = 'web-safedrivesolutions-'
TABLE = 'https://cdn.shopify.com/s/files/1/0640/7998/6735/files/blog-thinkware-u3000-pro-vs-vueroid-s1-4k-com-8.webp?v=1797179866'
ARTICLES = {  # key: (slug, title)
    'comparison': ('thinkware-u3000-pro-vs-vueroid-s1-4k-comparison', 'Thinkware U3000 Pro vs Vueroid S1 4K'),
    'guide-2025': ('best-4k-dash-cams-2025-guide', 'Best 4K Dash Cams 2025 Guide'),
    'collision': ('collision-detection-parking-mode-dash-cameras', 'Collision Detection Parking Mode Dash Cameras'),
    'low-power': ('extend-car-battery-life-with-low-power-dash-cameras', 'Extend Car Battery Life with Low Power Dash Cameras'),
    'a329s-review': ('viofo-a329s-a329t-review-hybrid-parking-impact-telephoto', 'Viofo A329S / A329T Review'),
    'a329s-wake': ('viofo-a329s-fast-impact-detection-low-power-parking-mode', 'Viofo A329S Fast Impact Detection'),
    'motion-radar': ('understanding-motion-detection-on-dash-cameras', 'Understanding Motion Detection on Dash Cameras'),
    'impact': ('understanding_impact_detection_dash_cams', 'Understanding Impact Detection in Dash Cams'),
}
# article, id, brand, model, mode, category, state, mA, source wording kept as a note
ROWS = [
    ('comparison', 'u3000-pro-motion', 'Thinkware', 'U3000 Pro', 'Motion/Impact Detection', 'buffered-event', 'monitoring', 270, ''),
    ('comparison', 'u3000-pro-timelapse', 'Thinkware', 'U3000 Pro', 'Time Lapse', 'time-lapse', 'time-lapse', 245, 'Article states 2 fps. '),
    ('comparison', 'u3000-pro-energy-saving', 'Thinkware', 'U3000 Pro', 'Energy Saving Mode', 'impact-sleep', 'monitoring', 3, ''),
    ('comparison', 'u3000-pro-radar', 'Thinkware', 'U3000 Pro', 'Radar Parking Mode', 'radar', 'monitoring', 7, ''),
    ('comparison', 's1-4k-motion', 'Vueroid', 'S1-4K', 'Motion Detection', 'buffered-event', 'monitoring', 385, ''),
    ('comparison', 's1-4k-timelapse', 'Vueroid', 'S1-4K', 'Time Lapse', 'time-lapse', 'time-lapse', 385, 'Article states 1 fps. '),
    ('comparison', 's1-4k-extreme-low-power', 'Vueroid', 'S1-4K', 'Extreme Low Power Mode', 'impact-sleep', 'monitoring', 1, ''),
    ('guide-2025', 'u3000-pro-radar-recording', 'Thinkware', 'U3000 Pro', 'Radar Parking Mode (event recording)', 'radar', 'event-recording', 285, 'Reported as roughly 285 mA when movement is detected. '),
    ('collision', 'd21-low-power', 'Vueroid', 'D21-4K', 'Low Power Mode', 'impact-sleep', 'monitoring', 2, ''),
    ('collision', 'n4-pro-collision-slow', 'Vantrue', 'N4 Pro', 'Collision Detection, lower power', 'impact-sleep', 'monitoring', 10, 'Reported as about 10 mA. '),
    ('collision', 'n4-pro-collision-fast', 'Vantrue', 'N4 Pro', 'Collision Detection, faster wake', 'impact-sleep', 'monitoring', 110, 'Setting with a reported 6-second wake time. '),
    ('collision', 'a810-low-power', '70mai', '4K A810', 'Collision detection, low power', 'impact-sleep', 'monitoring', 121, ''),
    ('low-power', 'd20-q2-parking', 'Vueroid', 'D20 Q2', 'Low power parking mode', 'impact-sleep', 'monitoring', 2, ''),
    ('a329s-review', 'low-power-1ch', 'Viofo', 'A329S', 'Low Power Impact Detection', 'impact-sleep', 'monitoring', 33, ''),
    ('a329s-review', 'low-power-2ch', 'Viofo', 'A329S', 'Low Power Impact Detection', 'impact-sleep', 'monitoring', 39, ''),
    ('a329s-review', 'low-power-3ch', 'Viofo', 'A329S', 'Low Power Impact Detection', 'impact-sleep', 'monitoring', 42, ''),
    ('a329s-review', 'low-bitrate-1ch', 'Viofo', 'A329S', 'Low Bitrate Recording', 'low-bitrate', 'continuous', 230, ''),
    ('a329s-review', 'low-bitrate-2ch', 'Viofo', 'A329S', 'Low Bitrate Recording', 'low-bitrate', 'continuous', 350, ''),
    ('a329s-review', 'low-bitrate-3ch', 'Viofo', 'A329S', 'Low Bitrate Recording', 'low-bitrate', 'continuous', 570, ''),
    ('a329s-wake', 'low-power-1ch', 'Viofo', 'A329S', 'Low Power Impact Detection', 'impact-sleep', 'monitoring', 29, 'Pre-production unit. '),
    ('a329s-wake', 'low-power-2ch', 'Viofo', 'A329S', 'Low Power Impact Detection', 'impact-sleep', 'monitoring', 39, 'Pre-production unit. '),
    ('motion-radar', 'u3000-motion', 'Thinkware', 'U3000', 'Motion/Impact Detection', 'buffered-event', 'monitoring', 249, 'Read from the meter in the article photo; its caption says 241 mA. '),
    ('motion-radar', 'u3000-radar', 'Thinkware', 'U3000', 'Radar Parking Mode', 'radar', 'monitoring', 13, ''),
    ('motion-radar', 'a229-pro-motion', 'Viofo', 'A229 Pro', 'Auto Event Detection', 'buffered-event', 'monitoring', 284, 'Article calls this Motion Detection. '),
    ('impact', 'u3000-energy-saving', 'Thinkware', 'U3000', 'Energy Saving Mode', 'impact-sleep', 'monitoring', 7, 'Table rounds this to 0.1 W. '),
    ('impact', 'n4-pro-quick', 'Vantrue', 'N4 Pro', 'Collision Detection, Quick Start', 'impact-sleep', 'monitoring', 121, 'Table lists 121 mA / 1.5 W with a 6-second reaction time; the article text says around 110 mA. '),
]
# Only values printed by the source; everything else stays blank or is derived from a stated voltage.
REPORTED_WATTS = {'impact-n4-pro-quick': 1.5}
VOLTS = {'comparison': 12.5, 'a329s-review': 12.5}
CHANNELS = {'1ch': 1, '2ch': 2, '3ch': 3}
# The same article series gives 121 mA to the Vantrue N4 Pro, so this may be a mix-up.
NEEDS_REVIEW = {'collision-a810-low-power'}
PROFILE = 'viofo-a329s'
FACT = {'label': 'Safe Drive Solutions driving power', 'value': 'Reported by Safe Drive Solutions (@SafeDriveSolutions), approximate: 1CH 270 mA / 3.375 W, 2CH 400 mA / 5 W, 3CH 630 mA / 7.875 W.'}
SOURCE = {'kind': 'research', 'label': 'Safe Drive Solutions (@SafeDriveSolutions) A329S review', 'url': BLOG + ARTICLES['a329s-review'][0]}
TOUCHED = {f'profiles/{PROFILE}.json', 'docs/data/cameras.json'}
README_ADDITION = "[Safe Drive Solutions (@SafeDriveSolutions)](https://safedrivesolutions.com/blogs/resources/thinkware-u3000-pro-vs-vueroid-s1-4k-comparison) is credited for 26 current readings from eight of its articles. Two articles establish about 12.5 V: the U3000 Pro and S1-4K comparison states it, and the A329S review's own driving mA and watt pairs work out to it. Watts for those rows are derived. Other rows state no voltage, so watts stay blank unless the source printed a usable figure. Firmware isn't stated. The 70mai 4K A810 reading is marked for review because the same 121 mA figure appears elsewhere for the Vantrue N4 Pro. Its Vueroid S1 review repeats rcg530's measurements, so those aren't added twice.\n\n"


def row_id(row):
    return f'{PREFIX}{row[0]}-{row[1]}'


def restore_rows(values, source_index=False):
    known = {PREFIX + k for k in ARTICLES} if source_index else {row_id(r) for r in ROWS}
    return [v for v in deepcopy(values) if v['id'] not in known]


def restore_readme(data):
    addition = README_ADDITION.encode()
    assert data.count(addition) == 1
    return data.replace(addition, b'', 1)


def restore_profile(profile):
    profile = deepcopy(profile)
    if profile.get('id') == PROFILE and profile['technical_facts'][-1] == FACT:
        profile['technical_facts'].pop()
        assert profile['sources'].pop() == SOURCE
    return profile


def restore_loaded(path, value):
    if path == f'profiles/{PROFILE}.json':
        return restore_profile(value)
    if path == 'docs/data/cameras.json':
        value = deepcopy(value)
        value['cameras'] = [restore_profile(c) for c in value['cameras']]
    if path == 'parking/measurements.json':
        return restore_rows(value)
    if path == 'parking/sources.json':
        return restore_rows(value, True)
    if path == 'docs/data/parking-measurements.json':
        value = deepcopy(value)
        rows, sources = value['measurements'], value['sources']
        value['measurements'], value['sources'] = restore_rows(rows), restore_rows(sources, True)
        models = lambda items: len({(r['brand'], r['model']) for r in items})
        value['coverage']['measurements'] -= len(rows) - len(value['measurements'])
        value['coverage']['models'] -= models(rows) - models(value['measurements'])
        value['coverage']['provisional_measurements'] -= len(NEEDS_REVIEW)
        for key in ('sources', 'source_reviews_completed'):
            value['coverage'][key] -= len(sources) - len(value['sources'])
    return value
