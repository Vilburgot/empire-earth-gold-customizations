"""Check the circular controls produced by the frozen installer, without copying mod files over them."""
from pathlib import Path
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time


def run(workspace, fixture):
    workspace, fixture = Path(workspace).resolve(), Path(fixture).resolve()
    assert fixture.is_relative_to(Path(tempfile.gettempdir()).resolve())
    repo = Path(__file__).resolve().parents[1]
    source = workspace / 'work/ageofai-update-00166b37'
    sys.path.insert(0, str(source / 'scripts/test'))
    import eectl
    text = (repo / 'archive/scripts/validate_circle_ui.py').read_text(encoding='utf8')
    # Import only the observers and session class. The archived script's initial copy step is excluded.
    text = text[text.index('def rows('):text.index('reports=[]')]
    scope = dict(Path=Path, os=os, sys=sys, json=json, re=re, subprocess=subprocess, time=time,
                 shutil=shutil, struct=struct, hashlib=hashlib, W=workspace, S=source, F=fixture, eectl=eectl)
    exec(compile(text, 'archived_circular_ui_session', 'exec'), scope)
    reports = []
    for base, key in [(True, 'ee'), (False, 'aoc')]:
        session = scope['Session'](base)
        try:
            male = next(row['unit'] for row in session.units() if row['type'] == 32)
            controls = session.select(male)
            points = []
            for line in controls.splitlines()[1:]:
                match = re.search(r'@@\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)', line)
                assert match, line
                left, top, right, bottom = map(int, match.groups())
                points.append(((left + right) // 2, (top + bottom) // 2))
            assert len(points) == 2
            assert 'Initiative ON:' in session.send(f'controls help {session.n - 2}')
            assert 'Search Range 20%' in session.send(f'controls help {session.n - 1}')
            session.click(0)
            assert session.get(male)['initiative'] == 0
            session.click(1)
            assert session.get(male)['range'] == 30
            label = 'SetupCircular' + str(time.time_ns())
            session.send('vmouse 600 200')
            session.send('resume')
            session.send(f'record 12 {label} nodepth')
            dumps = session.out / 'ageofai_dumps'
            session.wait(lambda: (dumps / (label + '.done')).exists(), 30)
            frames = sorted(dumps.glob(label + '_*.bmp'))
            assert len(frames) == 12
            for frame in frames:
                scope['assert_medallions_drawn'](frame, points)
            report = dict(passed=True, game=key, installed_by_frozen_exe=True,
                          mod_files_copied_after_install=False, consecutive_frames=12,
                          native_clicks_and_help_passed=True,
                          dll_sha256=hashlib.sha256((session.game / 'ageofai.dll').read_bytes()).hexdigest())
            (repo / f'reports/windows-setup-circular-ui-{key}.json').write_text(
                json.dumps(report, indent=2) + '\n', encoding='utf8')
            reports.append(report)
        finally:
            session.close()
    return reports
