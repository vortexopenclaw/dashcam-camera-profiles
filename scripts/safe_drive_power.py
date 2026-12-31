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
]
README_ADDITION = "[Safe Drive Solutions (@SafeDriveSolutions)](https://safedrivesolutions.com/blogs/resources/thinkware-u3000-pro-vs-vueroid-s1-4k-comparison) is credited for 13 current readings from four of its articles. The Thinkware U3000 Pro and Vueroid S1-4K comparison states 2CH front and rear at about 12.5 V, so watts for those seven rows are derived. The other six rows state no voltage or channel count, so watts stay blank. Firmware isn't stated for any of them.\n\n"


def row_id(row):
    return f'{PREFIX}{row[0]}-{row[1]}'


def restore_rows(values, source_index=False):
    known = {PREFIX + k for k in ARTICLES} if source_index else {row_id(r) for r in ROWS}
    return [v for v in deepcopy(values) if v['id'] not in known]


def restore_readme(data):
    addition = README_ADDITION.encode()
    assert data.count(addition) == 1
    return data.replace(addition, b'', 1)


def restore_loaded(path, value):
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
        for key in ('sources', 'source_reviews_completed'):
            value['coverage'][key] -= len(sources) - len(value['sources'])
    return value
