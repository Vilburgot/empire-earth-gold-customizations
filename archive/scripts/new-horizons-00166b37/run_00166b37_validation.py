"""End-to-end isolated validation of New Horizons over Age of AI 00166b37."""
from pathlib import Path
import ctypes, hashlib, json, os, re, shutil, struct, subprocess, sys, tempfile, time

W = Path(__file__).resolve().parents[1]
R = W / "outputs/empire-earth-gold-customizations"
S_OLD = W / "work/ageofai-update-7e6164b"
S_NEW = W / "work/ageofai-update-00166b37"
OUT = W / "work/nh-00166b37-validation"
OUT.mkdir(parents=True, exist_ok=True)
(W / "outputs/new-horizons-2.5").mkdir(parents=True, exist_ok=True)

COMMIT = "00166b3715e0dd40fb9b91caa3e5bdd9b4685e69"
sha = lambda b: hashlib.sha256(b).hexdigest()

def expanded(path: Path) -> Path:
    buf = ctypes.create_unicode_buffer(32768)
    assert ctypes.windll.kernel32.GetLongPathNameW(str(path), buf, len(buf))
    return Path(buf.value).resolve()

F = expanded(Path(json.loads((W / "work/initiative-fixture.json").read_text(encoding="utf-8"))["root"]))
assert F.is_relative_to(expanded(Path(tempfile.gettempdir()))), f"Fixture not in TEMP: {F}"

def merged_ini(old_text: str, new_text: str) -> str:
    prev = {}
    section = ""
    for line in old_text.splitlines():
        h = re.match(r"\s*\[([^]]+)\]", line)
        if h:
            section = h[1]
        m = re.match(r"\s*([A-Za-z0-9_]+)\s*=\s*(.*?)\s*$", line)
        if m:
            prev[(section, m[1])] = m[2]
    section = ""
    out = []
    for line in new_text.splitlines():
        h = re.match(r"\s*\[([^]]+)\]", line)
        if h:
            section = h[1]
        m = re.match(r"(\s*)([A-Za-z0-9_]+)(\s*=\s*)(.*?)\s*$", line)
        if m and (section, m[2]) in prev:
            line = m[1] + m[2] + m[3] + prev[(section, m[2])]
        out.append(line)
    return "\n".join(out) + "\n"

sys.path.insert(0, str(S_NEW / "scripts/test"))
import eectl

def parse_rows(text: str, key: str = "unit"):
    return [
        {k: (int(v) if re.fullmatch(r"-?\d+", v) else v) for k, v in re.findall(r"(\w+)=([^\s]+)", line)}
        for line in text.splitlines()
        if line.startswith(key + "=")
    ]

class QuickSession:
    def __init__(self, base: bool, save_name=None):
        self.base = base
        self.game = F / ("Empire Earth" if base else "Empire Earth - The Art of Conquest")
        self.out = OUT / ("session-ee" if base else "session-aoc")
        self.out.mkdir(parents=True, exist_ok=True)
        self.slot = 26 if base else 27
        eectl.PIPE = rf"\\.\pipe\eeaimod{self.slot}"
        ini = "[autotest]\nheadless=1\nskip_intro=1\nspeed=3\nquit_minutes=30\nturbo=0\ncontrol_pipe=1\n"
        if save_name is None:
            end_ep = "13" if base else "14"
            ini += f"random_map=Continental\nmap_scale=small\ngame_mode=standard\nai_count=1\nstart_epoch=0\nend_epoch={end_ep}\ncitizens=4\nunit_limit=4000\nseed=42\ngame_seed=42\n"
            save_name = sorted((self.game / "Data/Saved Games").glob("*.ees"))[0].name
        (self.out / "ageofai_autotest.ini").write_text(ini, encoding="ascii")
        log = self.out / "ageofai_log.csv"
        if log.exists():
            log.replace(self.out / f"prev-{time.time_ns()}.csv")
        exe = self.game / ("Empire Earth.exe" if base else "EE-AOC.exe")
        env = dict(os.environ, EEAIMOD_SLOT=str(self.slot), EEAIMOD_SLOT_DIR=str(self.out), EEAIMOD_HEADLESS="1")
        self.proc = subprocess.Popen(f'"{exe}" -loadgame "{save_name}"', cwd=self.game, env=env)
        try:
            self.wait(lambda: "time_ms=" in self.send("status") and int(re.search(r"time_ms=(\d+)", self.send("status"))[1]) > 2000, 60)
            self.wait(lambda: "P1 cap=" in self.send("goldmine status 1") and len(self.units()) > 0, 30)
        except BaseException:
            self.proc.terminate()
            self.proc.wait(timeout=10)
            raise
        if "paused=0" in self.send("status"):
            self.send("pause")

    def send(self, cmd: str) -> str:
        return eectl.send(cmd, connect_timeout=0.3, reply_timeout=6)

    def wait(self, cond, seconds=15):
        end = time.time() + seconds
        while time.time() < end and self.proc.poll() is None:
            if cond():
                return
            time.sleep(0.2)
        raise AssertionError(f"Timeout waiting; poll={self.proc.poll()}")

    def units(self):
        return parse_rows(self.send("goldmine status 1"))

    def close(self):
        try:
            self.send("quit")
            self.proc.wait(timeout=20)
            assert self.proc.returncode == 0
        finally:
            if self.proc.poll() is None:
                self.proc.terminate()
                self.proc.wait(timeout=10)

def parse_sidecar_blocks(raw: bytes):
    p = 40
    blocks = {}
    while p + 40 <= len(raw):
        tag = raw[p:p + 32].split(b"\0")[0]
        size, layout = struct.unpack_from("<II", raw, p + 32)
        p += 40
        blocks[tag] = raw[p:p + size]
        p += size
    return blocks

# 1. Capture genuine 7e6164b (2.5.0) pre-update saves before upgrading fixture
pre_saves = {}
expected_old_dll = sha((S_OLD / "dll/ageofai.dll").read_bytes())
for base, key in [(True, "ee"), (False, "aoc")]:
    folder = "Empire Earth" if base else "Empire Earth - The Art of Conquest"
    assert sha((F / folder / "ageofai.dll").read_bytes()) == expected_old_dll, "Fixture must start on 7e6164b DLL"
    sname = f"NHPre00166b37_{key}"
    s = QuickSession(base)
    try:
        men = [u["unit"] for u in s.units() if u["type"] == 32][:2]
        assert len(men) == 2, men
        assert "enabled=0" in s.send(f"goldmine initiative {men[0]} 0")
        assert "range=30" in s.send(f"goldmine range {men[0]} 30")
        assert "enabled=1" in s.send(f"goldmine initiative {men[1]} 1")
        assert "range=15" in s.send(f"goldmine range {men[1]} 15")
        s.send(f"save {sname}")
        ees = s.game / "Data/Saved Games" / f"{sname}.ees"
        side = s.game / "Data/Saved Games" / f"{sname}.ageofai"
        s.wait(lambda: ees.exists() and side.exists(), 15)
    finally:
        s.close()
    blocks = parse_sidecar_blocks(side.read_bytes())
    assert b"g_gold_policy" in blocks and b"g_contact" not in blocks and b"g_trade" not in blocks
    pre_saves[key] = {
        "name": f"{sname}.ees",
        "ees_sha256": sha(ees.read_bytes()),
        "sidecar_sha256": sha(side.read_bytes()),
        "expected": {men[0]: (0, 30), men[1]: (1, 15)},
    }
    print(f"PASS pre-update 7e6164b save captured ({key})", flush=True)

# 2. Upgrade isolated fixture to 00166b37
new_dll_sha = sha((S_NEW / "dll/ageofai.dll").read_bytes())
for folder in ["Empire Earth", "Empire Earth - The Art of Conquest"]:
    game = F / folder
    for name in ["ageofai.dll", "ageofai_config.exe", "ageofai_check.exe"]:
        shutil.copy2(S_NEW / "dll" / name, game / name)
    ini = game / "ageofai/ageofai.ini"
    ini.write_text(merged_ini(ini.read_text(encoding="utf-8-sig"), (S_NEW / "config/ageofai.ini").read_text(encoding="utf-8")), encoding="utf-8")
    for path in (S_NEW / "config").rglob("*"):
        if path.is_file() and path.name != "ageofai.ini":
            rel = path.relative_to(S_NEW / "config")
            target = game / "ageofai" / rel
            old = S_OLD / "config" / rel
            if target.exists() and old.exists() and target.read_bytes().replace(b"\r\n", b"\n") != old.read_bytes().replace(b"\r\n", b"\n"):
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
    shutil.copy2(S_NEW / "docs/changelog.md", game / "ageofai/changelog.md")
print("PASS fixture upgraded to 00166b37", flush=True)

# 3. Run ageofai_check.exe on both fixture games
checker_results = {}
for key, folder in [("ee", "Empire Earth"), ("aoc", "Empire Earth - The Art of Conquest")]:
    game = F / folder
    res = subprocess.run([str(game / "ageofai_check.exe")], cwd=game, capture_output=True, text=True, timeout=60)
    assert res.returncode == 0, (key, res.returncode, res.stdout, res.stderr)
    checker_results[key] = {"returncode": res.returncode, "output": (res.stdout + res.stderr).strip()}
    print(f"PASS ageofai_check.exe ({key}):", checker_results[key]["output"].splitlines()[-1] if checker_results[key]["output"] else "ok", flush=True)

# 4. Verify pre-update 7e6164b saves load cleanly and preserve citizen policies under 00166b37
old_save_results = []
for base, key in [(True, "ee"), (False, "aoc")]:
    info = pre_saves[key]
    s = QuickSession(base, info["name"])
    try:
        by_id = {u["unit"]: u for u in s.units()}
        restored = []
        for uid, (exp_init, exp_rng) in info["expected"].items():
            u = by_id[uid]
            assert u["initiative"] == exp_init and u["range"] == exp_rng, (uid, u, exp_init, exp_rng)
            restored.append({"serial": uid, "initiative": u["initiative"], "range": u["range"]})
    finally:
        s.close()
    ees = (F / ("Empire Earth" if base else "Empire Earth - The Art of Conquest")) / "Data/Saved Games" / info["name"]
    side = ees.with_suffix(".ageofai")
    assert sha(ees.read_bytes()) == info["ees_sha256"] and sha(side.read_bytes()) == info["sidecar_sha256"]
    old_save_results.append({"game": key, "passed": True, "previous_save_unchanged": True, "policies": restored})
    print(f"PASS pre-update save migration ({key})", flush=True)
(OUT / "old-save-tests.json").write_text(json.dumps(old_save_results, indent=2) + "\n", encoding="utf-8")

# 5. Prepare and execute all 6 New Horizons native regression suites on 00166b37
suite_sources = [
    ("validate_circle_ui", R / "archive/scripts/new-horizons-7e6164b/new_horizons_validate_circle_ui.py"),
    ("validate_initiative", R / "archive/scripts/new-horizons-7e6164b/new_horizons_validate_initiative.py"),
    ("audit_circle_persistence", R / "archive/scripts/new-horizons-7e6164b/new_horizons_audit_circle_persistence.py"),
    ("test_gold_mining_native", R / "archive/scripts/new-horizons-7e6164b/new_horizons_test_gold_mining_native.py"),
    ("test_medical_behavior", R / "archive/development/medical-update/test_medical_behavior.py"),
    ("test_voices_native", R / "archive/development/medical-update/test_citizen_voices_native.py"),
]

prepared_scripts = []
for name, src_path in suite_sources:
    code = src_path.read_text(encoding="utf-8")
    code = code.replace("ageofai-update-7e6164b", "ageofai-update-00166b37")
    code = code.replace("ageofai-update-772db66", "ageofai-update-00166b37")
    code = code.replace("new_horizons_validate_initiative.py", "nh00166b37_validate_initiative.py")
    if name == "test_voices_native":
        code = code.replace(
            "G=Path(r'C:\\Games\\GOG\\Empire Earth Gold')",
            "G=Path(__import__('json').loads((W/'work/initiative-fixture.json').read_text())['root'])",
        )
        code = code.replace(
            "(OUT/('native-ee.json' if base else 'native-aoc.json'))",
            "(W/'work/nh-00166b37-validation'/('voices-ee.json' if base else 'voices-aoc.json'))",
        )
    dst = W / "work" / f"nh00166b37_{name}.py"
    dst.write_text(code, encoding="utf-8")
    prepared_scripts.append((name, dst))

for name, script_path in prepared_scripts:
    log_path = OUT / f"{name}.log"
    with log_path.open("w", encoding="utf-8") as log_fp:
        res = subprocess.run([sys.executable, str(script_path)], cwd=W, stdout=log_fp, stderr=subprocess.STDOUT)
    if res.returncode != 0:
        print(f"FAIL {name}:", flush=True)
        print(log_path.read_text(encoding="utf-8", errors="replace")[-4000:], flush=True)
        raise SystemExit(res.returncode)
    print(f"PASS {name}", flush=True)

# Collect native spec check counts from logs
native_checks = {}
for key, folder in [("ee", "voices-ee.json"), ("aoc", "voices-aoc.json")]:
    vdata = json.loads((OUT / folder).read_text(encoding="utf-8"))
    native_checks[key] = vdata["native_checks"]

summary = {
    "passed": True,
    "upstream_commit": COMMIT,
    "previous_upstream_commit": "7e6164b6742c54399492eba0bfa12d35f53ae24a",
    "dll_sha256": new_dll_sha,
    "ageofai_check_sha256": sha((S_NEW / "dll/ageofai_check.exe").read_bytes()),
    "ageofai_config_sha256": sha((S_NEW / "dll/ageofai_config.exe").read_bytes()),
    "native_spec_checks": native_checks,
    "checker": checker_results,
    "preupdate_save_migration": old_save_results,
    "suites": [n for n, _ in prepared_scripts],
    "actual_game_written": False,
}
(OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print("ALL SUITES PASSED!", json.dumps(summary, indent=2), flush=True)
