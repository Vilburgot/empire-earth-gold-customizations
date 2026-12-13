from pathlib import Path
import sys,re,struct,datetime,shutil,json
sys.path.insert(0,str(Path('work/python-libs').resolve()));import pefile,keystone
root=Path(r'C:\Games\GOG\Empire Earth Gold');back=root/('backup-voice-media-cache-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'));back.mkdir();result=[]
for game,exe,script,load in [('Empire Earth - The Art of Conquest','EE-AOC.exe','work/install_voice_pack.py',0x4da7e6),('Empire Earth','Empire Earth.exe','work/install_voice_pack_base.py',0x4d49a6)]:
 p=root/game/exe;d=bytearray(p.read_bytes());pe=pefile.PE(data=bytes(d));s=next(s for s in pe.sections if s.Name.startswith(b'.eevox'));va=0x400000+s.VirtualAddress;state=va+0x180;last=va+0x184;table=va+0x300
 src=Path(script).read_text();expr=re.search(r"asm=(f'''[\s\S]*?''')",src).group(1);asm=eval(expr,{},dict(va=va,state=state,last=last,table=table));old='mov ecx,[eax]; test ecx,ecx; jnz done; original:';new=f'mov ecx,[eax]; test ecx,ecx; jz original; cmp dword ptr [ecx+0x28],0; jne loaded; push ecx; call {load}; pop ecx; loaded: cmp dword ptr [ecx+0x18],-1; jne done; original:';assert old in asm;asm=asm.replace(old,new)
 code=bytes(keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32).asm(asm,addr=va)[0]);assert len(code)<0x180;d[s.PointerToRawData:s.PointerToRawData+0x180]=code+b'\0'*(0x180-len(code));b=back/game/exe;b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,b);p.write_bytes(d);result.append(dict(game=game,code_bytes=len(code),cache_load=hex(load),hook=hex(va)))
Path('outputs/vozes-ee/Carregamento-sob-demanda.json').write_text(json.dumps(result,indent=2),encoding='utf8');print(result)
