from pathlib import Path
import subprocess,json,shutil
W=Path.cwd();R=W/'outputs/empire-earth-gold-customizations';python=W/'work/setup-env/Scripts/python.exe';exe=W/'outputs/windows-setup/EmpireEarthNewHorizons-Setup-2.5.0.exe'
for previous in ['2.4.0','2.0.0','2.1.0','2.2.0','2.3.0']:
 name=('EmpireEarthNewHorizons' if previous=='2.4.0' else 'EmpireEarthGoldCustomizations')+'-Setup-'+previous+'.exe'
 args=[str(python),str(R/'tests/test_windows_setup_integration.py'),'--workspace',str(W),'--game-root',r'C:\Games\GOG\Empire Earth Gold','--exe',str(exe),'--previous-exe',str(W/'outputs/windows-setup'/name)]
 report=R/f'reports/windows-setup-upgrade-{previous}-to-2.5.0.json'
 if previous=='2.4.0':args+=['--native']
 else:args+=['--report-json',str(report)]
 log=W/f'work/setup-2.5-from-{previous}.log'
 with log.open('w',encoding='utf8') as f:result=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT)
 if result.returncode:
  print(log.read_text()[-5000:],flush=True);raise SystemExit(result.returncode)
 if previous=='2.4.0':shutil.copy2(R/'reports/windows-setup-tests.json',report)
 print('PASS direct upgrade',previous,'-> 2.5.0',flush=True)
with (W/'work/setup-2.5-recovery.log').open('w',encoding='utf8') as f:result=subprocess.run([str(python),str(R/'tests/test_windows_setup_recovery.py'),'--workspace',str(W),'--exe',str(exe)],stdout=f,stderr=subprocess.STDOUT)
if result.returncode:
 print((W/'work/setup-2.5-recovery.log').read_text()[-5000:],flush=True);raise SystemExit(result.returncode)
print('PASS actual installer interrupted recovery',flush=True)
