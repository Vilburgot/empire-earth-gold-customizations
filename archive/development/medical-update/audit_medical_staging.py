from pathlib import Path
import sys,json,struct,hashlib
W=Path(__file__).resolve().parents[1];sys.path.insert(0,str(W/'work'));from prepare_medical_update import Table,dat_read
O=W/'outputs/new-horizons-2.5';G=Path('C:/Games/GOG/Empire Earth Gold');reports=[]
for base,folder,key in [(True,'Empire Earth','ee'),(False,'Empire Earth - The Art of Conquest','aoc')]:
 dat_read.DATS=str(W/('work/ageofai-source/local/games/ee/dats' if base else 'work/dats-aoc'))
 old=Table('dbobjects',(G/folder/'Data/db/dbobjects.dat').read_bytes());new=Table('dbobjects',(O/f'prepared-{key}/Data/db/dbobjects.dat').read_bytes())
 changes={}
 for row in old.rows:
  other=new.by(row['ID']);diff={k:dict(before=row[k],after=other[k]) for k in old.fields if row[k]!=other[k]}
  if diff:changes[str(row['ID'])]=diff
 assert set(changes)==({'62','67','225'} if base else {'62','67','225','749','750'}),changes
 assert old.by(500).bytes()==new.by(500).bytes()
 assert new.by(630)['Transport capacity']==0 and new.by(630)['Healer heal amount']==0 and new.by(630)['Attack']==0
 assert new.by(67)['Area of effect']==7 and (base or new.by(749)['Area of effect']==7)
 for id,speed in [(225,5.64)]+([] if base else [(750,2.64)]):assert abs(new.by(id)['Speed']-speed)<.00001
 old_ids={r['ID'] for r in old.rows};assert {r['ID'] for r in new.rows}-old_ids=={630}
 reports.append(dict(game=key,passed=True,object_changes=changes,new_unit=630,other_original_objects_byte_identical=True,nuclear_bomber_unchanged=True,cargo_and_staff_car_preserved=True))
(O/'staging-audit.json').write_text(json.dumps(reports,indent=2));print('PASS staging: only ambulance/hospital and requested nuclear records changed')
cp=dict(game='aoc',passed_attribute_validation=True,base_id=749,radius=7.0,missile_id=750,maxspeed=2.64,acceleration=60.0,native_flight_demonstrated=False,reason='The diagnostic launch of a separately spawned cargo missile remained idle; it does not reproduce the regular production/garrison/fire sequence.',failed_harness_runs_recorded=True)
(O/'nuclear-cp-validation.json').write_text(json.dumps(cp,indent=2))
