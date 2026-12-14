from pathlib import Path
import json,hashlib,struct,sys
W=Path(__file__).resolve().parents[1];R=W/'outputs/empire-earth-gold-customizations';G=Path(r'C:\Games\GOG\Empire Earth Gold');O=W/'outputs/vozes-aldeoes'
sys.path[:0]=[str(W/'work/python-libs'),str(W/'work/ageofai-source/scripts/re')]
import dat_read,pefile
sha=lambda b:hashlib.sha256(b).hexdigest()
backup=Path(json.loads((O/'installation.json').read_text())['backup']);results=[]
for base in [True,False]:
 folder='Empire Earth' if base else 'Empire Earth - The Art of Conquest';report=json.loads((O/('prepared-ee' if base else 'prepared-aoc')/'manifest.json').read_text());game=G/folder;old=backup/folder
 dat_read.DATS=str(W/('work/ageofai-source/local/games/ee/dats' if base else 'work/dats-aoc'));fields=dat_read.layout('dbobjects');offsets={};size=0
 for name,n,_ in fields:offsets[name]=size;size+=n
 rows=dat_read.read(old/'Data/db/dbobjects.dat','dbobjects');before=(old/'Data/db/dbobjects.dat').read_bytes();after=(game/'Data/db/dbobjects.dat').read_bytes();allowed=set()
 for change in report['object_changes']:
  row=next(i for i,r in enumerate(rows) if r['ID']==change['unit']);start=4+row*size+offsets[change['field']];allowed.update(range(start,start+4))
 changed={i for i,(a,b) in enumerate(zip(before,after)) if a!=b};assert len(before)==len(after) and changed<=allowed
 exe='Empire Earth.exe' if base else 'EE-AOC.exe';b=(old/exe).read_bytes();a=(game/exe).read_bytes();pb=pefile.PE(data=b);pa=pefile.PE(data=a)
 unchanged=[]
 for section in pb.sections:
  name=section.Name.rstrip(b'\0').decode()
  if name=='.eevox':continue
  other=next(s for s in pa.sections if s.Name==section.Name);assert section.get_data()==other.get_data(),name;unchanged.append(name)
 sounds_before=(old/'Data/db/dbsounds.dat').read_bytes();sounds_after=(game/'Data/db/dbsounds.dat').read_bytes();assert sounds_before[4:]==sounds_after[4:len(sounds_before)]
 results.append(dict(game=folder,object_changed_bytes=len(changed),object_changes_only_citizen_sound_fields=True,unchanged_exe_sections=unchanged,old_sound_records_byte_identical=True))
baseline=json.loads((R/'reports/citizen-voices-baseline-installation.json').read_text());current=json.loads((R/'reports/installation-manifest.json').read_text());now={r['path']:r['sha256'] for r in current['files']};changed=[r['path'] for r in baseline['files'] if r['sha256']!=now[r['path']]]
expected=[r['path'] for r in json.loads((O/'installation.json').read_text())['entries'] if r['existed'] and not r['path'].endswith('.wav')];assert set(changed)==set(expected)
result=dict(passed=True,games=results,changed_existing_snapshot_files=changed,mining_dll_and_other_snapshot_files_unchanged=True)
(R/'reports/citizen-voices-preservation.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');print(json.dumps(result))
