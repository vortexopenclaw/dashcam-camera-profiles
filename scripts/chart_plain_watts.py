"""Exact later chart edit: calculated watts are labeled like entered watts, to two decimals."""
EDITS = {
    'docs/assets/parking-charts.js': [
        ("    const show = n => metric === 'watts' && row.power_is_derived ? String(Number(n.toFixed(2))) : number(n, metric);\n"
         "    const text = value.range ? `${show(value.min)}–${show(value.max)}` : show(value.max);\n"
         "    return `${text} ${metrics[metric].unit}`;\n",
         "    const text = value.range ? `${number(value.min, metric)}–${number(value.max, metric)}` : number(value.max, metric);\n"
         "    return `${metric === 'watts' && row.power_is_derived ? '≈ ' : ''}${text} ${metrics[metric].unit}`;\n"),
        ("claim}.` : '',\n      hasRanges",
         "claim}.` : '',\n      state.metric === 'watts' && plotted.some(item=>item.row.power_is_derived) ? '≈ marks calculated power.' : '',\n      hasRanges"),
    ],
    'docs/parking-charts.html': [('v=19-plain-watts', 'v=18-reference-label')],
}


def restore_chart_bytes(path, data):
    """Undo only the exact edits above; any other change still fails its preservation check."""
    path = str(path)
    for new, old in EDITS.get(path, []):
        new, old = new.replace('claim}', 'referenceClaim}').encode(), old.replace('claim}', 'referenceClaim}').encode()
        assert data.count(new) == 1, path
        data = data.replace(new, old, 1)
    return data
