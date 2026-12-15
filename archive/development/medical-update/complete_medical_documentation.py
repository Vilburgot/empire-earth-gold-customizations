from pathlib import Path
import json,shutil,hashlib,re
W=Path.cwd();R=W/'outputs/empire-earth-gold-customizations';O=W/'outputs/new-horizons-2.5';D=R/'reports/local-medical-update';A=R/'archive/development/medical-update'
# Correct the report label from the recorded native command; no gameplay result is inferred.
medical=json.loads((O/'medical-behavior.json').read_text())
for row in medical:
 p=sorted((W/('work/medical-behavior-'+row['game'])).glob('events-*.json'))[-1]
 events=json.loads(p.read_text());row['queue']=next(reply for cmd,reply in events if cmd.startswith('newh queue ') and 'available=1 queueable=1' in reply)
 row['queue_evidence']=str(p.relative_to(W));row['before_ww1_unavailable']=any(cmd.startswith('newh queue ') and 'available=0' in reply for cmd,reply in events)
 assert row['before_ww1_unavailable']
for target in [O/'medical-behavior.json',D/'medical-behavior.json']:target.write_text(json.dumps(medical,indent=2))
for name in ['installed-native-smoke.json','restoration-test.json']:shutil.copy2(O/name,D/name)
for name in ['prepare_medical_update.py','prepare_robot_citizen_patch.py','generate_robot_citizens.py','verify_robot_citizens.py','test_ambulance_smoke.py','test_medical_behavior.py','test_medical_save_and_radius.py','test_medical_overlap.py','test_nuclear_native.py','test_robot_voices_native.py','test_medical_installed_smoke.py','audit_medical_staging.py','install_medical_update_local.py','test_medical_restoration.py','finalize_medical_records.py']:
 shutil.copy2(W/'work'/name,A/name)
I=json.loads((O/'installation.json').read_text());dll=hashlib.sha256((W/'work/ageofai-update-7e6164b/dll/ageofai.dll').read_bytes()).hexdigest()
completion=dict(date='2026-12-14',status='installed-local-development',project_name='Empire Earth: New Horizons',upstream_commit='7e6164b6742c54399492eba0bfa12d35f53ae24a',dll_sha256=dll,files_installed=41,backup=I['backup'],build_exit_code=0,source_patch_reproduces_clean_upstream=True,source_files=14,installed_snapshot_mismatches=0,original_game_customizations_preserved=True,original_220_audio_files_preserved_per_game=True,new_robot_audio_files_aoc=6,stored_audio_counts={'ee':220,'aoc':226},native_smoke_installed_games_passed=True,ambulance_production_cost_healing_movement_overlap_epochs_save_passed=True,native_icbm_225_radius_comparison_passed=True,nuclear_cp_750_attributes_passed=True,nuclear_cp_750_flight_demonstrated=False,remaining_validation=['Regular production, storage and firing of the AoC 749/750 missile through its normal interface','Migration of technology additions into saves predating this unit','Long campaigns, multiplayer and every bonus combination'],release_published=False,commit_created=False,installer_rebuilt=False,public_installer_version='2.4.0',automatic_updates_added=False)
(D/'completion.json').write_text(json.dumps(completion,indent=2));(O/'completion.json').write_text(json.dumps(completion,indent=2));print(json.dumps(completion,indent=2))
