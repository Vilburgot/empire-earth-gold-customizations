from pathlib import Path
import hashlib, json, os, re, subprocess, sys, time

sys.path.insert(0, str(Path('work/ageofai-update-772db66/scripts/test').resolve()))
import eectl


def run(base):
    folder = 'Empire Earth' if base else 'Empire Earth - The Art of Conquest'
    exe = 'Empire Earth.exe' if base else 'EE-AOC.exe'
    game = Path(r'C:\Games\GOG\Empire Earth Gold') / folder
    slot = 28 if base else 29
    work = Path('work') / ('smoke-rock-base' if base else 'smoke-rock-aoc')
    work.mkdir(parents=True, exist_ok=True)
    log = work / 'ageofai_log.csv'
    if log.exists():
        log.unlink()
    save = sorted((game / 'Data/Saved Games').glob('*.ees'))[0]
    before = hashlib.sha256(save.read_bytes()).hexdigest()
    ini = ('[autotest]\nheadless=1\nskip_intro=1\nrandom_map=Continental\nmap_scale=small\ngame_mode=standard\n'
           'ai_count=1\nstart_epoch=1\nend_epoch=3\ncitizens=20\nunit_limit=4000\nseed=42\ngame_seed=42\n'
           'speed=7.5\nquit_minutes=3\nturbo=1\ncontrol_pipe=1\n')
    (work / 'ageofai_autotest.ini').write_text(ini, encoding='ascii')
    env = dict(os.environ, EEAIMOD_SLOT=str(slot), EEAIMOD_SLOT_DIR=str(work.resolve()), EEAIMOD_HEADLESS='1')
    eectl.PIPE = rf'\\.\pipe\eeaimod{slot}'
    p = subprocess.Popen(f'"{game / exe}" -loadgame "{save.name}"', cwd=str(game), env=env)
    t0 = time.time()
    replies, spawned = [], False
    try:
        while p.poll() is None and time.time() - t0 < 120:
            if time.time() - t0 > 3:
                st = eectl.send('status', connect_timeout=.2, reply_timeout=2)
                if 'time_ms=' in st and not spawned:
                    spawned = True
                    for cmd in ['spawn 1 170 60 98 5', 'tinfo 170']:
                        replies.append((cmd, eectl.send(cmd, connect_timeout=.2, reply_timeout=3)[:700]))
                elif spawned:
                    replies.append(('units', eectl.send('count 1', connect_timeout=.2, reply_timeout=2)[:700]))
            time.sleep(1)
        if p.poll() is None:
            raise RuntimeError('timeout')
        rc = p.returncode
    finally:
        if p.poll() is None:
            p.terminate(); p.wait(timeout=10)
    text = log.read_text(encoding='utf-8', errors='replace')
    spec = re.search(r'# spec: (\d+) checks against the exe, all hold', text)
    return dict(game=folder, exit_code=rc, native_checks=int(spec[1]) if spec else None,
                save_unchanged=hashlib.sha256(save.read_bytes()).hexdigest() == before,
                replies=replies[:4] + replies[-1:])


res = [run(True), run(False)]
Path('outputs/Validacao-Rock-Thrower-minerador.json').write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding='utf-8')
print(json.dumps(res, indent=2, ensure_ascii=False))
