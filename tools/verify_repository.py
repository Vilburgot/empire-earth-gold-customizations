"""Validate the published documentation and complete generated audio. Read-only."""
from pathlib import Path
import hashlib
import json
import re
import wave
import zipfile


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / 'audio/manifest.json').read_text(encoding='utf8'))
    assert len(manifest) == 140
    hashes = set()
    for row in manifest:
        path = root / 'audio/generated' / row['file']
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        assert digest == row['sha256'], path
        assert len(data) == row['bytes'], path
        hashes.add(digest)
        with wave.open(str(path)) as sound:
            assert (sound.getnchannels(), sound.getsampwidth(), sound.getframerate()) == (1, 1, 22050), path
            assert sound.getnframes() == row['frames'], path
    assert len(hashes) == 140
    assert len(list((root / 'audio/generated').glob('*.wav'))) == 140

    catalog = json.loads((root / 'catalogs/Elite-Units-Department.json').read_text(encoding='utf8'))
    assert len(catalog['units']) == 100
    assert catalog['bonus'] == 36 and catalog['building'] == 753
    checks = json.loads((root / 'reports/Verificacao-falas.json').read_text(encoding='utf8'))
    assert len(checks) == 140 and all(row['passed'] for row in checks)
    for document in root.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', document.read_text(encoding='utf8')):
            if target.startswith(('https://', 'http://', '#', 'mailto:')):
                continue
            target = target.split('#', 1)[0].strip('<>')
            assert (document.parent / target).exists(), (document.relative_to(root), target)

    archive = root / 'packages/empire-earth-additional-voices.zip'
    with zipfile.ZipFile(archive) as package:
        names = package.namelist()
        assert sum(name.endswith('.wav') for name in names) == 140
        assert package.testzip() is None
        for row in manifest:
            data = package.read('Data/Sounds/eevox/' + row['file'])
            assert hashlib.sha256(data).hexdigest() == row['sha256']
    addon = json.loads((root / 'installer/manifest.json').read_text(encoding='utf8'))
    patches = [p for game in addon['games'].values() for p in game['patches']]
    assert len(patches) == 24
    for item in patches:
        data = (root / item['patch']).read_bytes()
        assert data.startswith(b'BSDIFF40')
        assert hashlib.sha256(data).hexdigest() == item['patch_sha256']
    receipt = json.loads((root / 'reports/addon-package.json').read_text(encoding='utf8'))
    package = root / 'packages' / receipt['file']
    assert hashlib.sha256(package.read_bytes()).hexdigest() == receipt['sha256']
    with zipfile.ZipFile(package) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == receipt['files']
        assert sum(p.endswith('.bsdiff') for p in archive.namelist()) == 24
        for path in archive.namelist():
            # The frozen 1.1 package keeps its original guide; the working guide also documents later local development.
            # Its original contents remain covered by the whole-package SHA-256 checked above.
            if path == 'INSTALL.md':
                continue
            assert archive.read(path) == (root / path).read_bytes(), path
    print('PASS: 140 WAVs, formats, hashes, catalogue, transcriptions, links, 24 patches and both ZIPs.')


if __name__ == '__main__':
    main()
