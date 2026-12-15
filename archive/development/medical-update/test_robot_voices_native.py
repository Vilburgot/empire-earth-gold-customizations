from pathlib import Path
W=Path(__file__).resolve().parents[1]
s=(W/'work/test_citizen_voices_native.py').read_text()
s=s.replace("G=Path(r'C:\\Games\\GOG\\Empire Earth Gold')", "G=Path(__import__('json').loads((W/'work/initiative-fixture.json').read_text())['root'])")
s=s.replace('else 1307','else 1313').replace('len(new)==220','len(new)==(220 if base else 226)').replace('==220 and all','==(220 if base else 226) and all')
s=s.replace("for e in epochs:\n", "source_groups.update({i:'dc4' for i in [1307,1308,1309]});source_groups.update({i:'nc4' for i in [1310,1311,1312]})\n  for e in epochs:\n")
s=s.replace("(OUT/('native-ee.json' if base else 'native-aoc.json'))", "(W/'outputs/new-horizons-2.5'/('robot-native-ee.json' if base else 'robot-native-aoc.json'))")
s=s.replace('complete_generated_voice_set_loaded=220','complete_generated_voice_set_loaded=len(new)')
s=s.replace("if __name__=='__main__':run(True);run(False)","if __name__=='__main__':run(False)")
exec(compile(s,str(W/'work/test_citizen_voices_native.py'),'exec'))
