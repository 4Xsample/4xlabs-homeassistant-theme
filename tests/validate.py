"""Validació determinista del paquet; no certifica el frontend real."""
import json
import re
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parents[1]
class UniqueLoader(yaml.SafeLoader):
    pass
def mapping(loader, node, deep=False):
    out = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        assert key not in out, f'Clau duplicada: {key}'
        out[key] = loader.construct_object(value_node, deep=deep)
    return out
UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)
files = list((ROOT / 'themes').glob('*.yaml'))
assert len(files) == 1
content = files[0].read_text()
data = yaml.load(content, Loader=UniqueLoader)
assert list(data) == ['4Xlabs']
theme = data['4Xlabs']
assert theme['modes'] == {'dark': {}}
assert all(isinstance(v, str) for k, v in theme.items() if k != 'modes')
for key in ['primary-color', 'primary-text-color', 'ha-card-background', 'ha-font-family-heading', 'error-color']:
    assert key in theme
assert not re.search(r'https?://|card_mod|card-mod|javascript|!include', json.dumps(theme), re.I)
manifest = json.loads((ROOT / 'hacs.json').read_text())
assert manifest['filename'] == files[0].name
assert manifest['homeassistant'] == '2026.12.0'
def luminance(color):
    rgb = [int(color[i:i+2], 16) / 255 for i in [1, 3, 5]]
    rgb = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in rgb]
    return sum(a * b for a, b in zip(rgb, [.2126, .7152, .0722]))
def ratio(a, b):
    hi, lo = sorted([luminance(a), luminance(b)], reverse=True)
    return (hi + .05) / (lo + .05)
pairs = [('principal', '#CBE2CB', '#061008', 4.5), ('secundari', '#90AB91', '#102116', 4.5), ('botó primari', '#061008', '#8CF486', 4.5), ('contorn', '#648A69', '#102116', 3), ('error', '#F28B82', '#0C1D10', 4.5), ('avís', '#E1BD75', '#0C1D10', 4.5)]
for name, foreground, background, minimum in pairs:
    value = ratio(foreground, background)
    assert value >= minimum, (name, value)
    print(f'Contrast {name}: {value:.2f}:1 (mínim {minimum}:1)')
links = 0
for md in [ROOT / 'README.md', *sorted((ROOT / 'docs').rglob('*.md'))]:
    for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', md.read_text()):
        if '://' in link or link.startswith('#'):
            continue
        assert (md.parent / link.split('#')[0]).exists(), f'Enllaç trencat: {md.name}: {link}'
        links += 1
print(f'OK: 1 tema, {len(theme) - 1} variables, manifest i {links} referències locals; sense dependències remotes.')
