from pathlib import Path
import json, re, shutil, ctypes, tempfile
W=Path(__file__).resolve().parents[1]
S=W/'work/ageofai-update-7e6164b'
F=Path(json.loads((W/'work/initiative-fixture.json').read_text())['root'])
def expanded(path):
    buffer=ctypes.create_unicode_buffer(32768)
    assert ctypes.windll.kernel32.GetLongPathNameW(str(path),buffer,len(buffer))
    return Path(buffer.value).resolve()
assert expanded(F).is_relative_to(expanded(Path(tempfile.gettempdir())))
def merged(old,new):
    prev={};section=''
    for line in old.splitlines():
        h=re.match(r'\s*\[([^]]+)\]',line)
        if h:section=h[1]
        m=re.match(r'\s*([A-Za-z0-9_]+)\s*=\s*(.*?)\s*$',line)
        if m:prev[section,m[1]]=m[2]
    section='';out=[]
    for line in new.splitlines():
        h=re.match(r'\s*\[([^]]+)\]',line)
        if h:section=h[1]
        m=re.match(r'(\s*)([A-Za-z0-9_]+)(\s*=\s*)(.*?)\s*$',line)
        if m and (section,m[2]) in prev:line=m[1]+m[2]+m[3]+prev[section,m[2]]
        out.append(line)
    return '\n'.join(out)+'\n'
for name in ['Empire Earth','Empire Earth - The Art of Conquest']:
    game=F/name
    ini=game/'ageofai/ageofai.ini'
    ini.write_text(merged(ini.read_text(encoding='utf-8-sig'),(S/'config/ageofai.ini').read_text()),encoding='utf8')
    for path in (S/'config').rglob('*'):
        if path.is_file() and path.name!='ageofai.ini':
            dest=game/'ageofai'/path.relative_to(S/'config');dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,dest)
for name in ['validate_circle_ui','validate_initiative','audit_circle_persistence','test_gold_mining_native']:
    code=(W/'work'/f'{name}.py').read_text()
    code=code.replace('ageofai-update-772db66','ageofai-update-7e6164b').replace('initiative-validation-','new-horizons-validation-')
    code=code.replace('work/circle-ui-native-validation.json','work/new-horizons-circle-ui.json').replace('work/circle-persistence-audit.json','work/new-horizons-persistence.json')
    code=code.replace("'initiative-validation-ee.json'","'new-horizons-policy-ee.json'").replace("'initiative-validation-aoc.json'","'new-horizons-policy-aoc.json'")
    code=code.replace("ROOT=Path(r'C:\\Games\\GOG\\Empire Earth Gold')",f'ROOT=Path({str(F)!r})').replace('Gold-mining-native-','New-horizons-mining-native-').replace('test-gold-mining-','test-new-horizons-mining-')
    (W/'work'/f'new_horizons_{name}.py').write_text(code,encoding='utf8')
print('Prepared separate regression scripts and updated fixture configuration; real games untouched')
