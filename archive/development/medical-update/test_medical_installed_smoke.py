from pathlib import Path
W=Path(__file__).resolve().parents[1]
s=(W/'work/test_ambulance_smoke.py').read_text(encoding='utf-8-sig')
s=s.replace("Session=scope['Session'];results=[]", "scope['F']=Path('C:/Games/GOG/Empire Earth Gold');Session=scope['Session'];results=[]")
s=s.replace("'ambulance-smoke-'","'medical-installed-'")
s=s.replace("/ambulance-smoke.json'","/installed-native-smoke.json'")
exec(compile(s,str(W/'work/test_ambulance_smoke.py'),'exec'))
