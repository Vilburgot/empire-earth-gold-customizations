from pathlib import Path
import json,sys,io,wave
W=Path.cwd();OUT=W/'outputs/vozes-aldeoes';OUT.mkdir(exist_ok=True);(OUT/'audio').mkdir(exist_ok=True);(OUT/'references-local-only').mkdir(exist_ok=True)
sys.path.insert(0,str(W/'work/ageofai-source/scripts/re'));import cem_export as c
previous=json.loads((W/'outputs/vozes-ee/Plano-de-falas.json').read_text())
texts={
'dc1':['Your people have work to do.','The village can rely on me.','I will gather what we need.','Another task awaits.','Let us build something lasting.','The fields need tending.','I am ready to begin.','For the good of our people.'],
'nc1':['I am here to lend a hand.','Our village must prosper.','I will see to the supplies.','There is always more to do.','We shall raise a strong home.','The harvest will sustain us.','Tell me where I am needed.','Our people are counting on us.'],
'dc2':["Ready for another day's work.",'Point me toward the next job.','I will keep the supplies coming.','We can put this land to use.','I can handle that.','There is progress to be made.','Every load makes a difference.',"Let's get this done."],
'nc2':['What needs doing next?','I will make myself useful.','We have a community to build.','The next delivery is on its way.','You can leave that job to me.','A little hard work goes a long way.','I am ready for something new.','We will keep this place running.'],
'dc3':['Standing by for the next assignment.','The work crew is ready.','I will keep production moving.','Send me the coordinates.','We can improve this place.','Materials are our first priority.','One more job, one more step forward.','Ready to support the colony.'],
'nc3':['Ready to take on the next assignment.','I will keep the operation running.','Our colony needs steady supplies.','Tell me the plan and I will begin.','There is a better future to build.','The next project is in good hands.','I can help wherever I am needed.','We will turn these resources into progress.'],
'dc4':['Surface crew reporting.','Ready to develop the colony.','The next mineral deposit is ours.','We can build a home on this world.','I will secure the next shipment.','The frontier needs skilled hands.','New worlds, new work.','Ready for the next construction site.'],
'nc4':['Colony support is standing by.','We have another world to build.','I will prepare the next supply run.','Our settlement will keep growing.','Point me toward the next deposit.','There is a future beyond this horizon.','The surface team is ready.','I will put these materials to good use.']}
latin=[('Adsum.','Estou aqui.'),('Paratus sum.','Estou pronto.'),('Te audio.','Eu ouço você.'),('Quid iubes?','O que ordenas?'),('Ad laborem.','Ao trabalho.'),('Terram colo.','Cultivo a terra.'),('Lapides colligo.','Recolho pedras.'),('Pro vico laboro.','Trabalho pelo povoado.')]
plan=[]
f,files=c.read_archive(r'C:\Games\GOG\Empire Earth Gold\Empire Earth\Data\data.ssa')
for profile,old,stems in [('dc0','dc1',['dv1gruntq2','dv2grunt6','dv2grunt3','dv2grunt4']),('nc0','nc1',['ngrunt1','ngrunt2'])]:
 refs=[]
 for stem in stems:
  name='sounds\\'+stem+'.wav';data=c.read_file(f,files[name]);p=OUT/'references-local-only'/Path(name.replace('\\','/')).name;p.write_bytes(data);refs.append(dict(path=str(p),source=name))
 # Spoken references from the same citizen family make speech conditioning possible beyond a repeated grunt.
 refs+=previous[next(i for i,p in enumerate(previous) if p['profile']==old)]['references'][:2]
 lines=[]
 for i,(text,translation) in enumerate(latin):
  if profile=='nc0' and i==1:text='Parata sum.';translation='Estou pronta.'
  lines.append(dict(text=text,translation_pt=translation,file=f'{profile}-{i+1}.wav',path=str(OUT/'audio'/f'{profile}-{i+1}.wav')))
 plan.append(dict(profile=profile,language='la',language_label='Latin; approximate synthetic pronunciation',references=refs,lines=lines,selection_policy='eight spoken alternatives; no original grunt on successful load'))
for profile,lines in texts.items():
 old=next(p for p in previous if p['profile']=={'dc4':'dc3','nc4':'nc3'}.get(profile,profile));first=1 if profile in ['dc4','nc4'] else 6
 plan.append(dict(profile=profile,language='en',references=old['references'],lines=[dict(text=text,file=f'{profile}-{i+first}.wav',path=str(OUT/'audio'/f'{profile}-{i+first}.wav')) for i,text in enumerate(lines)],selection_policy='eight spoken space-age alternatives' if first==1 else 'original voices plus previous five and eight new alternatives'))
f.close();assert len(plan)==10 and sum(len(p['lines']) for p in plan)==80
(OUT/'plan.json').write_text(json.dumps(plan,indent=2,ensure_ascii=False),encoding='utf8');print('Planned 80 WAV files, 10 citizen voice profiles.')
