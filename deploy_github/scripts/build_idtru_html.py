"""Build index.html at repository root from template, state data, and images."""

import base64
import json
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
scripts_dir = pathlib.Path(__file__).resolve().parent
img_dir = root / 'Ibagens'
output_html = root / 'index.html'

state_data = json.loads((scripts_dir / 'state_data.json').read_text(encoding='utf-8'))
assert len(state_data) == 27

image_map = {
    'variante_antes': img_dir / 'Variante antes - Ascom_Deracre.jpeg',
    'variante_depois': img_dir / 'Estrada da Variante -  Pedro Devani_Secom.jpg',
    'deracre_antes': img_dir / 'DERACRE ANTES - Luy Andriel_Deracre.jpeg',
    'deracre_depois': img_dir / 'DERACRE DEPOIS - Ascom_deracre.jpeg',
}

images_b64 = {}
for key, path in image_map.items():
    assert path.exists(), f'Missing image: {path}'
    b64 = base64.b64encode(path.read_bytes()).decode('ascii')
    images_b64[key] = f'data:image/jpeg;base64,{b64}'

template = (scripts_dir / 'page_template.html').read_text(encoding='utf-8')
assert '__STATE_DATA_JSON__' in template
assert '__IMAGES_JSON__' in template

output = template.replace(
    '__STATE_DATA_JSON__',
    json.dumps(state_data, ensure_ascii=False, sort_keys=True)
).replace(
    '__IMAGES_JSON__',
    json.dumps(images_b64, ensure_ascii=False)
)

output_html.write_text(output, encoding='utf-8')
print(f'Built {output_html} ({output_html.stat().st_size:,} bytes)')
