"""Archive 00166b37 sources, apply local installation with guarded backup, and test restoration."""
from pathlib import Path
import datetime, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile, zipfile

W = Path(__file__).resolve().parents[1]
R = W / "outputs/empire-earth-gold-customizations"
S_OLD = W / "work/ageofai-update-7e6164b"
S_NEW = W / "work/ageofai-update-00166b37"
VAL = W / "work/nh-00166b37-validation"
G = Path(r"C:\Games\GOG\Empire Earth Gold")
COMMIT = "00166b3715e0dd40fb9b91caa3e5bdd9b4685e69"

sha = lambda d: hashlib.sha256(d).hexdigest()
sha_file = lambda p: sha(p.read_bytes())

def settings(text: str):
    section = ""
    out = {}
    for line in text.splitlines():
        h = re.match(r"\s*\[([^]]+)\]", line)
        if h:
            section = h[1]
        m = re.match(r"\s*([A-Za-z0-9_]+)\s*=\s*(.*?)\s*$", line)
        if m:
            out[(section, m[1])] = m[2]
    return out

def merged_ini(old: str, new: str) -> str:
    previous = settings(old)
    section = ""
    out = []
    for line in new.splitlines():
        h = re.match(r"\s*\[([^]]+)\]", line)
        if h:
            section = h[1]
        m = re.match(r"(\s*)([A-Za-z0-9_]+)(\s*=\s*)(.*?)\s*$", line)
        if m and (section, m[2]) in previous:
            line = m[1] + m[2] + m[3] + previous[(section, m[2])]
        out.append(line)
    result = "\n".join(out) + "\n"
    after = settings(result)
    assert all(after[k] == v for k, v in previous.items() if k in after)
    return result

# 0. Verify validation summary matches compiled DLL
summary = json.loads((VAL / "summary.json").read_text(encoding="utf-8"))
new_dll_sha = sha_file(S_NEW / "dll/ageofai.dll")
assert summary["passed"] and summary["dll_sha256"] == new_dll_sha

# 1. Archive 14 modified/added C sources and test patch against clean 00166b37 archive
for added in [
    "dll/engine/ambulance.c",
    "dll/engine/gold_initiative_ui.c",
    "dll/engine/gold_mining.c",
    "dll/game/api/gold_mining.c",
]:
    subprocess.run(["git", "add", "-N", added], cwd=S_NEW, check=True)

changed = sorted(subprocess.check_output(["git", "diff", "--name-only", "HEAD"], cwd=S_NEW, text=True).splitlines())
assert len(changed) == 14, changed

arch_dir = R / "archive/source/new-horizons-00166b37"
arch_dir.mkdir(parents=True, exist_ok=True)
patch_bytes = subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=S_NEW)
patch_path = arch_dir / "new-horizons.patch"
patch_path.write_bytes(patch_bytes)

source_zip = subprocess.check_output(["git", "archive", "--format=zip", "HEAD"], cwd=S_NEW)
with tempfile.TemporaryDirectory(prefix="nh-00166b37-src-") as td:
    td_path = Path(td)
    with zipfile.ZipFile(io.BytesIO(source_zip)) as zf:
        assert all(not Path(n).is_absolute() and ".." not in Path(n).parts for n in zf.namelist())
        zf.extractall(td_path)
    subprocess.run(["git", "apply", "--check", str(patch_path)], cwd=td_path, check=True, capture_output=True)
    subprocess.run(["git", "apply", str(patch_path)], cwd=td_path, check=True, capture_output=True)
    for rel in changed:
        assert (td_path / rel).read_bytes().replace(b"\r\n", b"\n") == (S_NEW / rel).read_bytes().replace(b"\r\n", b"\n"), rel

archived_files = []
for rel in changed:
    dst = arch_dir / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(S_NEW / rel, dst)
    archived_files.append({"path": rel, "sha256": sha_file(dst)})

src_manifest = {
    "upstream_commit": COMMIT,
    "previous_upstream_commit": "7e6164b6742c54399492eba0bfa12d35f53ae24a",
    "dll_sha256": new_dll_sha,
    "patch_applies_to_clean_upstream": True,
    "all_modified_sources_match_after_line_ending_normalization": True,
    "patch_sha256": sha_file(patch_path),
    "files": archived_files,
}
(arch_dir / "manifest.json").write_text(json.dumps(src_manifest, indent=2) + "\n", encoding="utf-8")
print("PASS archived 14 sources and verified patch on clean 00166b37", flush=True)

# 2. Check games closed and pre-update installation integrity
running = subprocess.check_output(
    ["powershell", "-NoProfile", "-Command", "@(Get-Process EE-AOC,'Empire Earth' -ErrorAction SilentlyContinue).Count"],
    text=True,
).strip()
assert running == "0", "Close games before applying update"

manifest_path = R / "reports/installation-manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
before = {}
for row in manifest["files"]:
    p = G / row["path"]
    data = p.read_bytes()
    assert sha(data) == row["sha256"], str(p)
    before[row["path"]] = data

base_voices = json.loads((R / "audio/manifest.json").read_text(encoding="utf-8")) + json.loads((R / "audio/citizens-expansion-manifest.json").read_text(encoding="utf-8"))
robot_voices = json.loads((R / "audio/robot-citizens-manifest.json").read_text(encoding="utf-8"))
for folder in ["Empire Earth", "Empire Earth - The Art of Conquest"]:
    expected_voices = base_voices + (robot_voices if "Conquest" in folder else [])
    for row in expected_voices:
        assert sha_file(G / folder / "Data/Sounds/eevox" / row["file"]) == row["sha256"], (folder, row["file"])

# 3. Build atomic update plan
plan = {}
preserved = []
for folder in ["", "Empire Earth", "Empire Earth - The Art of Conquest"]:
    game = G / folder if folder else G
    if not (game / "ageofai.dll").exists():
        continue
    for name in ["ageofai.dll", "ageofai_config.exe", "ageofai_check.exe"]:
        plan[(game / name).relative_to(G).as_posix()] = (S_NEW / "dll" / name).read_bytes()
    ini = game / "ageofai/ageofai.ini"
    if ini.exists():
        plan[ini.relative_to(G).as_posix()] = merged_ini(
            ini.read_text(encoding="utf-8-sig"),
            (S_NEW / "config/ageofai.ini").read_text(encoding="utf-8"),
        ).encode("utf-8")
    if (game / "ageofai").exists():
        for path in (S_NEW / "config").rglob("*"):
            if not path.is_file() or path.name == "ageofai.ini":
                continue
            rel = path.relative_to(S_NEW / "config")
            target = game / "ageofai" / rel
            old = S_OLD / "config" / rel
            if target.exists() and old.exists() and target.read_bytes().replace(b"\r\n", b"\n") != old.read_bytes().replace(b"\r\n", b"\n"):
                preserved.append(target.relative_to(G).as_posix())
                continue
            plan[target.relative_to(G).as_posix()] = path.read_bytes()
        for dest, source in [
            ("changelog.md", "docs/changelog.md"),
            ("LICENSE.txt", "LICENSE"),
            ("LICENSE-EXCEPTION.txt", "LICENSE-EXCEPTION"),
        ]:
            if (game / "ageofai" / dest).exists() or folder != "":
                plan[(game / "ageofai" / dest).relative_to(G).as_posix()] = (S_NEW / source).read_bytes()

plan = {k: v for k, v in plan.items() if not (G / k).exists() or (G / k).read_bytes() != v}
assert plan, "No files changed in plan!"

stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
backup = G / f"backup-new-horizons-{stamp}"
backup.mkdir()
old_manifest_bytes = manifest_path.read_bytes()
(backup / "installation-manifest-before.json").write_bytes(old_manifest_bytes)

records = []
for rel, new_data in sorted(plan.items()):
    target = G / rel
    assert target.resolve().is_relative_to(G.resolve())
    old_data = target.read_bytes() if target.exists() else None
    if old_data is not None:
        bpath = backup / "files" / rel
        bpath.parent.mkdir(parents=True, exist_ok=True)
        bpath.write_bytes(old_data)
    records.append({
        "path": rel,
        "before_sha256": sha(old_data) if old_data is not None else None,
        "after_sha256": sha(new_data),
        "new_file": old_data is None,
    })
(backup / "plan.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")

written = []
try:
    for rec in records:
        target = G / rec["path"]
        assert (sha_file(target) if target.exists() else None) == rec["before_sha256"]
        target.parent.mkdir(parents=True, exist_ok=True)
        tmp = target.with_name(target.name + ".nh-00166b37-tmp")
        tmp.write_bytes(plan[rec["path"]])
        os.replace(tmp, target)
        written.append(rec)
    for rec in records:
        assert sha_file(G / rec["path"]) == rec["after_sha256"]
    for rel, data in before.items():
        if rel not in plan:
            assert (G / rel).read_bytes() == data, rel
    for folder in ["Empire Earth", "Empire Earth - The Art of Conquest"]:
        expected_voices = base_voices + (robot_voices if "Conquest" in folder else [])
        for row in expected_voices:
            assert sha_file(G / folder / "Data/Sounds/eevox" / row["file"]) == row["sha256"]

    paths = {row["path"] for row in manifest["files"]} | {
        r["path"] for r in records if "/" in r["path"] and not r["path"].startswith("ageofai/")
    }
    manifest.update(
        snapshot_date="2026-12-18",
        project_name="Empire Earth: New Horizons",
        upstream_commit=COMMIT,
        local_development="new-horizons-upstream-integration",
    )
    manifest["files"] = [
        {"path": rel, "bytes": (G / rel).stat().st_size, "sha256": sha_file(G / rel)}
        for rel in sorted(paths)
    ]
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
except BaseException:
    for rec in reversed(written):
        target = G / rec["path"]
        if rec["new_file"]:
            if target.exists():
                target.unlink()
        else:
            shutil.copy2(backup / "files" / rec["path"], target)
    manifest_path.write_bytes(old_manifest_bytes)
    raise

print(f"PASS installed {len(records)} files locally; backup={backup.name}; preserved={preserved}", flush=True)

# 4. Run ageofai_check.exe and verify_installation.py on the real installed game
installed_checker = {}
for key, folder in [("ee", "Empire Earth"), ("aoc", "Empire Earth - The Art of Conquest")]:
    res = subprocess.run([str(G / folder / "ageofai_check.exe")], cwd=G / folder, capture_output=True, text=True, timeout=60)
    assert res.returncode == 0, (key, res.stdout, res.stderr)
    installed_checker[key] = 0
    print(f"PASS installed ageofai_check.exe ({key}): 0 mistake(s)", flush=True)

ver_inst = subprocess.run(
    [sys.executable, str(R / "tools/verify_installation.py"), "--game-root", str(G)],
    capture_output=True, text=True, check=True
)
assert "Snapshot mismatches: 0" in ver_inst.stdout, ver_inst.stdout
print("PASS verify_installation.py on real game: 0 mismatches", flush=True)

# 5. Test restore_before_new_horizons.py (dry-run on real game + full apply/idempotency/tamper on isolated temp copy)
restore_py = R / "archive/restoration/restore_before_new_horizons.py"
dry_real = json.loads(subprocess.check_output(
    [sys.executable, str(restore_py), "--game-root", str(G), "--backup", backup.name, "--repository-root", str(R)],
    text=True,
))
assert dry_real["passed"] and not dry_real["applied"] and dry_real["files_to_restore"] == len(records)

with tempfile.TemporaryDirectory(prefix="nh-00166b37-restore-") as td:
    td_path = Path(td)
    fg = td_path / "game"
    fr = td_path / "repo"
    (fr / "reports").mkdir(parents=True)
    shutil.copy2(manifest_path, fr / "reports/installation-manifest.json")
    fb = fg / backup.name
    shutil.copytree(backup, fb)
    for rec in records:
        dst = fg / rec["path"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(G / rec["path"], dst)

    # Apply restore
    r_apply = json.loads(subprocess.check_output(
        [sys.executable, str(restore_py), "--game-root", str(fg), "--backup", backup.name, "--repository-root", str(fr), "--apply"],
        text=True,
    ))
    assert r_apply["passed"] and r_apply["applied"] and r_apply["files_to_restore"] == len(records)
    for rec in records:
        t = fg / rec["path"]
        if rec["new_file"]:
            assert not t.exists(), rec["path"]
        else:
            assert sha_file(t) == rec["before_sha256"], rec["path"]
    assert (fr / "reports/installation-manifest.json").read_bytes() == old_manifest_bytes

    # Idempotent second run
    r_again = json.loads(subprocess.check_output(
        [sys.executable, str(restore_py), "--game-root", str(fg), "--backup", backup.name, "--repository-root", str(fr), "--apply"],
        text=True,
    ))
    assert r_again["passed"] and r_again["files_to_restore"] == 0

    # Tamper protection check
    first_rec = next(r for r in records if not r["new_file"])
    (fg / first_rec["path"]).write_bytes(b"tampered-after-update")
    r_tamper = subprocess.run(
        [sys.executable, str(restore_py), "--game-root", str(fg), "--backup", backup.name, "--apply"],
        capture_output=True, text=True,
    )
    assert r_tamper.returncode != 0, "Tampered file must be protected!"

print("PASS restoration dry-run, isolated apply, idempotency, and tamper protection", flush=True)

# Write convenience PowerShell wrapper in outputs/
wrapper = f'''param(
    [string]$GameRoot = 'C:\\Games\\GOG\\Empire Earth Gold',
    [string]$RepositoryRoot = '{R.as_posix()}',
    [switch]$Apply
)
$ErrorActionPreference = 'Stop'
$script = Join-Path $RepositoryRoot 'archive/restoration/restore_before_new_horizons.py'
$argsList = @($script, '--game-root', $GameRoot, '--backup', '{backup.name}', '--repository-root', $RepositoryRoot)
if ($Apply) {{ $argsList += '--apply' }}
& py -3 @argsList
if ($LASTEXITCODE -ne 0) {{ throw "Falha na verificacao/restauracao (codigo $LASTEXITCODE)." }}
'''
(W / "outputs/Restore-before-new-horizons-00166b37.ps1").write_text(wrapper, encoding="utf-8")

# 6. Copy reports into reports/new-horizons-00166b37/
rep_dir = R / "reports/new-horizons-00166b37"
rep_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(VAL / "old-save-tests.json", rep_dir / "old-saves.json")
shutil.copy2(VAL / "voices-ee.json", rep_dir / "voices-ee.json")
shutil.copy2(VAL / "voices-aoc.json", rep_dir / "voices-aoc.json")
shutil.copy2(W / "work/new-horizons-circle-ui.json", rep_dir / "circle-ui.json")
shutil.copy2(W / "work/new-horizons-persistence.json", rep_dir / "persistence.json")
shutil.copy2(W / "outputs/new-horizons-validation-ee.json", rep_dir / "policy-ee.json")
shutil.copy2(W / "outputs/new-horizons-validation-aoc.json", rep_dir / "policy-aoc.json")
shutil.copy2(W / "outputs/New-horizons-mining-native-ee.json", rep_dir / "mining-ee.json")
shutil.copy2(W / "outputs/New-horizons-mining-native-aoc.json", rep_dir / "mining-aoc.json")
shutil.copy2(W / "outputs/new-horizons-2.5/medical-behavior.json", rep_dir / "medical-behavior.json")

install_report = {
    "installed": True,
    "date": "2026-12-18",
    "project_name": "Empire Earth: New Horizons",
    "upstream_commit": COMMIT,
    "previous_upstream_commit": "7e6164b6742c54399492eba0bfa12d35f53ae24a",
    "dll_sha256": new_dll_sha,
    "ageofai_check_sha256": summary["ageofai_check_sha256"],
    "ageofai_config_sha256": summary["ageofai_config_sha256"],
    "backup": backup.name,
    "changed_files_count": len(records),
    "changed_files": records,
    "preserved_custom_configs": preserved,
    "unchanged_preexisting_files_verified": len(before) - sum(k in before for k in plan),
    "voices_verified": {"ee": 220, "aoc": 226},
    "game_executables_and_databases_preserved": True,
    "published": False,
}
(rep_dir / "installation.json").write_text(json.dumps(install_report, indent=2) + "\n", encoding="utf-8")

restoration_report = {
    "passed": True,
    "backup": backup.name,
    "real_game_dry_run": dry_real,
    "isolated_apply_restored_all_files": len(records),
    "isolated_idempotent_rerun_passed": True,
    "isolated_tamper_protection_passed": True,
}
(rep_dir / "restoration-tests.json").write_text(json.dumps(restoration_report, indent=2) + "\n", encoding="utf-8")

completion = {
    "passed": True,
    "date": "2026-12-18",
    "project_name": "Empire Earth: New Horizons",
    "upstream_commit": COMMIT,
    "previous_upstream_commit": "7e6164b6742c54399492eba0bfa12d35f53ae24a",
    "dll_sha256": new_dll_sha,
    "build_exit_code": 0,
    "native_checks": summary["native_spec_checks"],
    "installed_snapshot_mismatches": 0,
    "installed_configuration_mistakes": installed_checker,
    "voices_verified": {"ee": 220, "aoc": 226},
    "old_save_policies_restored": True,
    "ambulance_hospital_and_model_swap_verified": True,
    "circular_controls_12_frame_persistence_verified": True,
    "mining_12_and_16_verified": True,
    "executables_databases_maps_preserved": True,
    "backup": backup.name,
    "installer_rebuilt": False,
    "release_published": False,
    "animals_added": False,
}
(rep_dir / "completion.json").write_text(json.dumps(completion, indent=2) + "\n", encoding="utf-8")

# 7. Clean up temporary ~900MB fixture in %TEMP%
fix_info = W / "work/initiative-fixture.json"
if fix_info.exists():
    fix_root = Path(json.loads(fix_info.read_text(encoding="utf-8"))["root"])
    if fix_root.exists() and "Temp" in str(fix_root) and fix_root.name.startswith("ee-initiative-"):
        shutil.rmtree(fix_root, ignore_errors=True)
        print("Cleaned up temporary fixture:", fix_root, flush=True)

print("COMPLETE:", json.dumps(completion, indent=2), flush=True)
