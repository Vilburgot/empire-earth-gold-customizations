from pathlib import Path
import subprocess, sys, json, hashlib
W=Path(__file__).resolve().parents[1]
scripts=['validate_circle_ui','validate_initiative','audit_circle_persistence','test_gold_mining_native']
for name in scripts:
    log=W/'work'/f'new-horizons-{name}.log'
    with log.open('w',encoding='utf8') as f:
        result=subprocess.run([sys.executable,str(W/'work'/f'new_horizons_{name}.py')],cwd=W,stdout=f,stderr=subprocess.STDOUT)
    if result.returncode:
        print(log.read_text(encoding='utf8')[-5000:],flush=True)
        raise SystemExit(result.returncode)
    print('PASS',name,flush=True)
receipt=dict(passed=True,upstream_commit='7e6164b6742c54399492eba0bfa12d35f53ae24a',dll_sha256=hashlib.sha256((W/'work/ageofai-update-7e6164b/dll/ageofai.dll').read_bytes()).hexdigest(),suites=scripts,actual_game_written=False)
(W/'work/new-horizons-regression.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt),flush=True)
