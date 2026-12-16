#!/usr/bin/env python3
"""Verify current display assets and optionally rerender exact archived PNG witnesses."""
import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
PROOF = ROOT / 'qa/webp-preview-manifest.json'
EXPECTED = ('front', 'elevation', 'entrance', 'rear', 'top')

def require(condition, label):
    if not condition:
        raise ValueError(label)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def rgba(path):
    with Image.open(path) as image:
        return image.size, image.convert('RGBA').tobytes()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rebuild', action='store_true')
    parser.add_argument('--blender', default='blender')
    args = parser.parse_args()
    manifest = json.loads(PROOF.read_text(encoding='utf-8'))
    files = manifest['files']
    require([row['path'] for row in files] == [f'previews/{name}.webp' for name in EXPECTED], 'angle list')
    legacy_path = ROOT / 'qa/render-manifest.json'
    legacy = json.loads(legacy_path.read_text(encoding='utf-8'))
    legacy_files = {row['path']: row for row in legacy['files']}
    sealed = ROOT / 'SHA256SUMS'
    current = dict((p, h) for h, p in (row.split('  ', 1) for row in sealed.read_text(encoding='utf-8').splitlines()))
    require(len(current) == 33 and set(current) == {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p.name != 'SHA256SUMS' and '__pycache__' not in p.parts}, 'current delivery coverage')
    for name, checksum in current.items():
        require(digest((ROOT/name).read_bytes()) == checksum, f'{name} current delivery digest')
    for angle, row in zip(EXPECTED, files):
        require(row['original_png'] == f'previews/{angle}.png', f'{angle} witness path')
        archived = legacy_files[row['original_png']]
        require(row['original_png_sha256'] == archived['sha256'] and row['original_png_bytes'] == archived['bytes'], f'{angle} historical witness')
        require(not (ROOT / row['original_png']).exists(), f'{angle} old display PNG still present')
        path = ROOT / row['path']
        encoded = path.read_bytes()
        require(encoded[12:16] == b'VP8L' and len(encoded) == row['webp_bytes'] and digest(encoded) == row['webp_sha256'], f'{angle} WebP encoding')
        size, pixels = rgba(path)
        require(size == tuple(row['size']) == (1200,1200) and digest(pixels) == row['rgba_sha256'], f'{angle} pixel witness')
    if args.rebuild:
        version = subprocess.check_output([args.blender, '--version'], text=True).splitlines()[0]
        require(version == 'Blender 4.3.2', f'expected Blender 4.3.2, got {version}')
        with tempfile.TemporaryDirectory(prefix='hongdao-webp-') as temp:
            stage = Path(temp)
            for name in ('render_model.py', 'mesh.json', 'model.stl', 'model.3mf', 'palette.json'):
                shutil.copy2(ROOT/name, stage/name)
            (stage/'qa').mkdir()
            (stage/'previews').mkdir()
            subprocess.run([args.blender, '-b', '-t', '4', '--python-exit-code', '17', '-P', str(stage/'render_model.py')], cwd=stage, check=True)
            require((stage/'qa/render-manifest.json').read_bytes() == legacy_path.read_bytes(), 'fresh legacy manifest')
            for angle,row in zip(EXPECTED, files):
                png = stage/row['original_png']
                require(digest(png.read_bytes()) == row['original_png_sha256'], f'{angle} freshly encoded PNG')
                require(rgba(png) == rgba(ROOT/row['path']), f'{angle} fresh RGBA comparison')
    print(f'{len(files)} lossless WebP views verified; fresh Blender render: {args.rebuild}')

if __name__ == '__main__':
    main()

