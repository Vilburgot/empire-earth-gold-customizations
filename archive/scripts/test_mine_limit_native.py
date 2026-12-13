from pathlib import Path
import hashlib
import json
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, str(Path('work/ageofai-update-772db66/scripts/test').resolve()))
import eectl


def run_game_test(base: bool) -> dict:
    folder = 'Empire Earth' if base else 'Empire Earth - The Art of Conquest'
    exe = 'Empire Earth.exe' if base else 'EE-AOC.exe'
    game = Path(r'C:\Games\GOG\Empire Earth Gold') / folder
    slot = 26 if base else 27
    work = Path('work') / ('smoke-mine12-base' if base else 'smoke-mine12-aoc')
    work.mkdir(parents=True, exist_ok=True)
    log_file = work / 'ageofai_log.csv'
    if log_file.exists():
        log_file.unlink()

    saves = sorted((game / 'Data/Saved Games').glob('*.ees'))
    assert saves, f'No save file found in {game}'
    save = saves[0]
    before_sha = hashlib.sha256(save.read_bytes()).hexdigest()

    end_epoch = '13' if base else '14'
    ini = (
        '[autotest]\n'
        'headless=1\n'
        'skip_intro=1\n'
        'random_map=Continental\n'
        'map_scale=medium\n'
        'game_mode=standard\n'
        'ai_count=1\n'
        'start_epoch=9\n'
        f'end_epoch={end_epoch}\n'
        'citizens=250\n'
        'unit_limit=4000\n'
        'seed=42\n'
        'game_seed=42\n'
        'speed=7.5\n'
        'quit_minutes=4\n'
        'turbo=1\n'
        'control_pipe=1\n'
        'ecolog=1\n'
        'mine_fill=7\n'
        'v_mine_fill=7\n'
    )
    (work / 'ageofai_autotest.ini').write_text(ini, encoding='ascii')
    env = dict(
        os.environ,
        EEAIMOD_SLOT=str(slot),
        EEAIMOD_SLOT_DIR=str(work.resolve()),
        EEAIMOD_HEADLESS='1',
    )
    eectl.PIPE = rf'\\.\pipe\eeaimod{slot}'
    cmd = f'"{game / exe}" -loadgame "{save.name}"'
    proc = subprocess.Popen(cmd, cwd=str(game), env=env)
    start = time.time()

    observed_cap = None
    max_per_res = {4: 0, 5: 0, 6: 0}
    sample_lines = {4: [], 5: [], 6: []}
    ok_above_6 = []
    full_at_12 = []
    snapshots = 0

    try:
        while proc.poll() is None and time.time() - start < 120:
            if time.time() - start > 3:
                status = eectl.send('status', connect_timeout=0.2, reply_timeout=2)
                if 'time_ms=' in status:
                    snapshots += 1
                    if observed_cap is None:
                        fc = eectl.send('foodcheck 2', connect_timeout=0.2, reply_timeout=2)
                        m = re.search(r'cap=(\d+)', fc)
                        if m:
                            observed_cap = int(m.group(1))
                    for res_type in (4, 5, 6):
                        mc = eectl.send(f'minecheck 2 {res_type}', connect_timeout=0.2, reply_timeout=2)
                        for line in mc.splitlines():
                            gm = re.search(r'zone \d+: (\d+) gatherers, .* - (.+)$', line)
                            if gm:
                                g = int(gm.group(1))
                                state_str = gm.group(2).strip()
                                if g > max_per_res[res_type]:
                                    max_per_res[res_type] = g
                                    sample_lines[res_type] = [line.strip()]
                                if 6 < g < 12 and state_str == 'ok' and len(ok_above_6) < 6:
                                    ok_above_6.append(f'res={res_type}: {line.strip()}')
                                if g == 12 and state_str == 'full' and len(full_at_12) < 6:
                                    full_at_12.append(f'res={res_type}: {line.strip()}')
            time.sleep(0.6)

        if proc.poll() is None:
            raise RuntimeError('Native mine test exceeded 120 real seconds')
        assert proc.returncode == 0, f'Unexpected exit code: {proc.returncode}'
    finally:
        if proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=10)

    assert hashlib.sha256(save.read_bytes()).hexdigest() == before_sha, 'Save file hash changed!'
    log_text = log_file.read_text(encoding='utf-8', errors='replace')
    spec = re.search(r'# spec: (\d+) checks against the exe, all hold', log_text)
    assert spec, 'Missing native spec check line'
    assert observed_cap == 12, f'Expected live cap=12, got {observed_cap}'

    cit_lines = [ln for ln in log_text.splitlines() if '# citizens:' in ln][:3]
    crowd_lines = [ln for ln in log_text.splitlines() if '# mine crowds:' in ln][:3]

    return {
        'game': folder,
        'exit_code': proc.returncode,
        'real_seconds': round(time.time() - start, 2),
        'native_spec_checks': int(spec.group(1)),
        'live_table_0x16_cap': observed_cap,
        'max_active_gatherers_observed_on_single_mine': {
            'stone_4': max_per_res[4],
            'gold_5': max_per_res[5],
            'iron_6': max_per_res[6],
        },
        'sample_peak_minecheck': {
            'stone_4': sample_lines[4],
            'gold_5': sample_lines[5],
            'iron_6': sample_lines[6],
        },
        'open_slots_confirmed_above_6': ok_above_6,
        'full_threshold_at_12': full_at_12,
        'citizens_log_excerpt': cit_lines,
        'mine_crowds_log_excerpt': crowd_lines,
        'source_save_unchanged': True,
    }


def main():
    results = [run_game_test(True), run_game_test(False)]
    out = Path('outputs/Validacao-nativa-12-aldeoes-minas.json')
    out.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
