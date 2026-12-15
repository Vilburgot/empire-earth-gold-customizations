from pathlib import Path
import shutil
W=Path.cwd();R=W/'outputs/empire-earth-gold-customizations'
for name in ['build','tests','recovery-tests','release','native-ee','native-aoc','circular-ui-ee','circular-ui-aoc']:
 p=R/f'reports/windows-setup-{name}.json';q=R/f'reports/windows-setup-2.4.0-{name}.json'
 if p.exists() and not q.exists():shutil.copy2(p,q)
(R/'setup/version.py').write_text("VERSION = '2.5.0'\n")
p=R/'tools/build_windows_setup.py';s=p.read_text()
s=s.replace("    dll = (source / 'dll/ageofai.dll').read_bytes()", "    robot_audio = json.loads((r / 'audio/robot-citizens-manifest.json').read_text())\n    manifest['audio'] += [dict(row, games=['aoc']) for row in robot_audio]\n    dll = (source / 'dll/ageofai.dll').read_bytes()")
s=s.replace("        if key == 'aoc':\n            add('Language.dll',", "        if key == 'ee':\n            add('Language.dll', (g / 'backup-new-horizons-medical-20261214-223538/files' / folder / 'Language.dll').read_bytes(), 'file')\n        if key == 'aoc':\n            add('Language.dll',")
s=s.replace("    runtime['ageofai/changelog.md']", "    for target in ['Data/Models/nh_ambulance_classic.cem', 'Data/Models/nh_ambulance_future.cem', 'Data/Textures/nh_ambulance_palette.sst', 'Data/Textures/but_nh_ambulance_classic.sst', 'Data/Textures/but_nh_ambulance_future.sst']:\n        data = (g / 'Empire Earth' / target).read_bytes()\n        assert data == (g / 'Empire Earth - The Art of Conquest' / target).read_bytes()\n        runtime[target] = data\n    runtime['ageofai/changelog.md']",1)
s=s.replace("'assets/ui/citizen-initiative']:","'assets/ui/citizen-initiative', 'assets/ambulance', 'archive/source/new-horizons-medical-7e6164b', 'archive/development/medical-update']:")
s=s.replace("'docs/24-new-horizons-e-atualizacao-ageofai.md',", "'docs/24-new-horizons-e-atualizacao-ageofai.md', 'docs/25-ambulancias-misseis-e-vozes-robotizadas.md',")
s=s.replace('patches=count, voices=220,','patches=count, voices=len(manifest[\'audio\']), voices_per_game={key: sum(key in row.get(\'games\', [\'ee\', \'aoc\']) for row in manifest[\'audio\']) for key in [\'ee\', \'aoc\']},')
p.write_text(s)
for name in ['engine.py','maintenance.py']:
 p=R/'setup'/name;s=p.read_text()
 if name=='engine.py':s=s.replace("        for item in manifest['audio']:\n", "        for item in manifest['audio']:\n            if key not in item.get('games', ['ee', 'aoc']):\n                continue\n")
 else:s=s.replace("for row in manifest['audio'])", "for row in manifest['audio'] if key in row.get('games', ['ee', 'aoc']))")
 p.write_text(s)
p=R/'setup/launcher.py';s=p.read_text().replace('220 falas adicionais','220 falas no base · 226 arquivos no AoC').replace('Transportes na Siege Factory · Elite Units Department no AoC','Ambulance no Hospital · transportes · Elite Units Department no AoC');p.write_text(s)
p=W/'work/test_citizen_voices_native.py';shutil.copy2(p,W/'work/new-horizons-2.5/test_citizen_voices_native-2.4.py');s=p.read_text();s=s.replace('expected=1185 if base else 1307','expected=1185 if base else 1313').replace('len(new)==220','len(new)==(220 if base else 226)').replace('==220 and all','==(220 if base else 226) and all')
s=s.replace('  for e in epochs:\n',"  source_groups.update({i:'dc4' for i in [1307,1308,1309]});source_groups.update({i:'nc4' for i in [1310,1311,1312]})\n  for e in epochs:\n")
s=s.replace('complete_generated_voice_set_loaded=220','complete_generated_voice_set_loaded=len(new)');p.write_text(s)
p=R/'tests/test_windows_setup_integration.py';s=p.read_text();s=s.replace("        if key == 'aoc':\n", "        if key == 'ee':\n            (game / 'Language.dll').write_bytes((g / 'backup-new-horizons-medical-20261214-223538/files' / info['folder'] / 'Language.dll').read_bytes())\n        if key == 'aoc':\n",1)
s=s.replace('220 media samples','220/226 media samples').replace('all 27 patch outputs','all patch outputs').replace('220 WAVs and complete','220/226 WAVs and complete')
s=s.replace('patched_files=27, voices_per_game=220,',"patched_files=sum(len(v['patches']) for v in manifest['games'].values()), voices_per_game={key: sum(key in row.get('games', ['ee', 'aoc']) for row in manifest['audio']) for key in manifest['games']},")
p.write_text(s)
print('Prepared cumulative 2.5.0 build and per-game audio handling')
