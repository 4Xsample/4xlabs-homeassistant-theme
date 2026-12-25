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


def resolved_mode(theme_dict: dict, mode: str) -> dict:
    base = {k: v for k, v in theme_dict.items() if k != 'modes'}
    mode_vars = (theme_dict.get('modes') or {}).get(mode) or {}
    return {**base, **mode_vars}


def luminance(color: str) -> float:
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    rgb = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in rgb]
    return sum(a * b for a, b in zip(rgb, (0.2126, 0.7152, 0.0722)))


def ratio(a: str, b: str) -> float:
    hi, lo = sorted([luminance(a), luminance(b)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)


files = list((ROOT / 'themes').glob('*.yaml'))
assert len(files) == 1
content = files[0].read_text()
data = yaml.load(content, Loader=UniqueLoader)
expected_themes = ['4Xlabs', '4Xlabs Monochrome Cyberpunk', '4Xlabs Monochrome OLED']
assert list(data) == expected_themes, f'Temes inesperats: {list(data)}'

required_keys = [
    'primary-color',
    'primary-text-color',
    'secondary-text-color',
    'text-primary-color',
    'ha-card-background',
    'ha-card-border-radius',
    'ha-font-family-heading',
    'error-color',
    'mc-ink',
    'mc-paper',
    'mc-ink-inverted',
    'mc-rule',
    'mc-ghost',
    'mc-faint',
]

total_variants = 0
for tname, tdef in data.items():
    assert 'modes' in tdef and isinstance(tdef['modes'], dict) and tdef['modes'], f'Falten modes a {tname}'
    assert not re.search(r'https?://|card_mod|card-mod|javascript|!include', json.dumps(tdef), re.I)
    for mode_name in tdef['modes']:
        merged = resolved_mode(tdef, mode_name)
        assert all(isinstance(v, str) for v in merged.values()), f'Valor no string a {tname}/{mode_name}'
        for key in required_keys:
            assert key in merged, f'Falta {key} a {tname}/{mode_name}'
        # Contrast checks against actual resolved tokens
        checks = [
            (f'{tname}/{mode_name} text principal', merged['primary-text-color'], merged['ha-card-background'], 4.5),
            (f'{tname}/{mode_name} text secundari', merged['secondary-text-color'], merged['ha-card-background'], 4.5),
            (f'{tname}/{mode_name} bloc invertit', merged['mc-ink-inverted'], merged['mc-ink'], 4.5),
            (f'{tname}/{mode_name} contorn', merged['outline-color'], merged['ha-card-background'], 3.0),
            (f'{tname}/{mode_name} error', merged['error-color'], merged['ha-card-background'], 4.5),
        ]
        for label, fg, bg, minimum in checks:
            val = ratio(fg, bg)
            assert val >= minimum, f'Contrast insuficient {label}: {val:.2f}:1 < {minimum}:1'
            print(f'Contrast {label}: {val:.2f}:1 (mínim {minimum}:1)')
        total_variants += 1

assert data['4Xlabs Monochrome Cyberpunk']['ha-card-border-radius'] == '0px'
assert data['4Xlabs Monochrome OLED']['ha-card-border-radius'] == '0px'

manifest = json.loads((ROOT / 'hacs.json').read_text())
assert manifest['filename'] == files[0].name
assert manifest['homeassistant'] == '2026.12.0'

links = 0
for md in [ROOT / 'README.md', *sorted((ROOT / 'docs').rglob('*.md'))]:
    for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', md.read_text()):
        if '://' in link or link.startswith('#'):
            continue
        assert (md.parent / link.split('#')[0]).exists(), f'Enllaç trencat: {md.name}: {link}'
        links += 1

print(f'OK: {len(data)} temes ({total_variants} modes), manifest i {links} referències locals; sense dependències remotes.')
