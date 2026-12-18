"""Exercise the ambulance in games installed solely by the frozen installer."""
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
    text = (repo / 'archive/scripts/validate_circle_ui.py').read_text()
    text = text[text.index('def rows('):text.index('reports=[]')]
    text = text.replace('start_epoch=0\\n', 'start_epoch=9\\n').replace('initiative-validation-', 'setup-medical-')
    scope = dict(Path=Path, os=os, sys=sys, json=json, re=re, subprocess=subprocess, time=time,
                 shutil=shutil, struct=struct, hashlib=hashlib, W=workspace, S=source, F=fixture, eectl=eectl)
    exec(compile(text, 'installed_medical_session', 'exec'), scope)
    reports = []
    for base, key in [(True, 'ee'), (False, 'aoc')]:
        session = scope['Session'](base)
        try:
            def units():
                return scope['rows'](session.send('newh list 1'))

            def advance(milliseconds):
                now = int(re.search(r'time_ms=(\d+)', session.send('status'))[1])
                session.send('resume')
                session.wait(lambda: int(re.search(r'time_ms=(\d+)', session.send('status'))[1]) >= now + milliseconds,
                             milliseconds / 1500 + 10)
                session.send('pause')

            def spawn(kind, x, y):
                before = {u['unit'] for u in units()}
                session.send(f'spawn 1 {kind} {x} {y} 1')
                session.send('resume')
                session.wait(lambda: any(u['unit'] not in before and u['type'] == kind for u in units()), 8)
                session.send('pause')
                return next(u for u in units() if u['unit'] not in before and u['type'] == kind)

            assert 'ambulance_hooks=1' in session.send('newh hooks')
            male = next(u for u in units() if u['type'] == 32)
            hospital = spawn(62, male['x'] - 8, male['y'])
            session.send('newh give 1 10000')
            queue = session.send(f'newh queue {hospital["unit"]} 630')
            stocks = re.search(r'stock=(\d+),(\d+) after=(\d+),(\d+)', queue)
            assert 'available=1 queueable=1' in queue and stocks, queue
            assert int(stocks[1]) - int(stocks[3]) == 500 and int(stocks[2]) - int(stocks[4]) == 800
            advance(70000)
            ambulance = next(u for u in units() if u['type'] == 630)
            info = session.send(f'newh info {ambulance["unit"]}')
            assert 'model=1' in info
            patient = spawn(32, ambulance['x'] + 2, ambulance['y'])
            session.send(f'goldmine initiative {patient["unit"]} 0')
            session.send(f'newh hurt {patient["unit"]} 10')
            advance(6000)
            assert scope['rows'](session.send(f'newh info {patient["unit"]}'))[0]['hp'] > 10
            graphics = [scope['rows'](session.send(f'newh info {ambulance["unit"]}'))[0]['gfx']]
            for _ in range(3):
                assert '->' in session.send('epochup 1')
                graphics.append(scope['rows'](session.send(f'newh info {ambulance["unit"]}'))[0]['gfx'])
            assert graphics[0] == graphics[1] == graphics[2] and graphics[3] != graphics[0]
            result = dict(game=key, passed=True, installed_by_frozen_exe=True, mod_files_copied_after_install=False,
                          native_hospital_production=True, exact_cost=True, healing=True, digital_model_change=True,
                          dll_sha256=hashlib.sha256((session.game / 'ageofai.dll').read_bytes()).hexdigest())
            reports.append(result)
            (repo / f'reports/windows-setup-medical-{key}.json').write_text(json.dumps(result, indent=2))
        finally:
            session.close()
    return reports
