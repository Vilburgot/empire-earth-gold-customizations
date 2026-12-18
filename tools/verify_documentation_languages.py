"""Check language coverage, reciprocal navigation and local documentation targets."""
from pathlib import Path
import hashlib
import json
import re
from urllib.parse import unquote


def main():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / 'docs/languages.json').read_text(encoding='utf8'))
    assert manifest['default'] == 'en'
    for name, expected in manifest['official_licenses'].items():
        text = (root / name).read_text(encoding='utf8')
        assert hashlib.sha256(text.encode('utf8')).hexdigest() == expected, name
    pairs = manifest['pairs']
    seen = set()
    evidence = []
    for pair in pairs:
        for lang, other in [('en', 'pt'), ('pt', 'en')]:
            path = root / pair[lang]
            assert path.is_file(), path
            text = path.read_text(encoding='utf8')
            assert len(text.splitlines()) >= 5, path
            assert 'English' in '\n'.join(text.splitlines()[:5]), path
            links = re.findall(r'\]\(([^)]+)\)', text)
            local = [unquote(x.split('#', 1)[0].strip('<>')) for x in links
                     if not x.startswith(('https:', 'http:', 'mailto:', '#'))]
            resolved = [(path.parent / target).resolve() for target in local]
            assert (root / pair[other]).resolve() in resolved, ('Missing language link', path)
            for target in resolved:
                assert target.is_relative_to(root.resolve()) and target.exists(), (path, target)
            seen.add(pair[lang])
        evidence.append(dict(pair, english_sha256=hashlib.sha256((root / pair['en']).read_bytes()).hexdigest(),
                             portuguese_sha256=hashlib.sha256((root / pair['pt']).read_bytes()).hexdigest()))
    chapters = sorted((root / 'docs').glob('[0-9][0-9]-*.md'))
    assert len(chapters) == 26
    assert all(p.relative_to(root).as_posix() in seen for p in chapters)
    authored = {p.relative_to(root).as_posix() for p in root.rglob('*.md')}
    omitted = authored - seen - set(manifest['internal_maintenance'])
    assert not omitted, ('Unpaired authored documentation', sorted(omitted))
    report = dict(passed=True, default='en', pairs=len(pairs), chapters=len(chapters),
                  documents=len(seen), links_checked=True, evidence=evidence,
                  official_license_texts_unchanged=True,
                  internal_maintenance=manifest['internal_maintenance'])
    (root / 'reports/documentation-languages.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf8')
    print('PASS documentation:', len(pairs), 'pairs;', len(chapters), 'bilingual chapters; English default')


if __name__ == '__main__':
    main()
