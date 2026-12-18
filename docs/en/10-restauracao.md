# Backups, restoration and updates

**English** | [Português (Brasil)](../10-restauracao.md)

## Local snapshots

Each major stage saved the previous files under the local collection root. Manifests record targets, backups and whether each file already existed.

| Stage | Recorded folder |
|---|---|
| Initial profile | `ageofai-backup-20261211-231224` |
| 250 citizens | `backup-aldeoes-250-20261212-113804` |
| Points and vehicles | `backup-pontos-veiculos-20261212-121515` |
| Initial Elite | `backup-elite-department-20261212-123303` |
| Reserved attribute | `backup-elite-slot-fix-20261212-124241` |
| Activation event | `backup-elite-activation-20261212-124926` |
| Special appearance | `backup-elite-appearance-20261212-125458` |
| Single headquarters | `backup-elite-single-hq-20261212-193510` |
| Name spacing | `backup-elite-name-spacing-20261212-202707` |
| AoC voices | `backup-ee-voice-pack-20261213-123242` |
| Base voices | `backup-ee-voice-pack-20261213-123243` |
| 0.3-dev update | `backup-update-0.3-dev-20261213-132651` |
| Twelve workers per mine | `backup-limite-minas-12-20261213-153414` |

These belong to the documented installation. Complete backups are not published. Folder names reflect local environment timestamps; pages use the work dates in Fortaleza's time zone.

## Removing only the voices

The local `Restaurar-vozes-originais.ps1` script uses both installation manifests. It restores the EXE and `dbsounds.dat` from before the voice package. Newly added WAVs move to the disabled-file path specified in the manifest, retaining a copy.

Those earlier EXEs already included citizens, points, transports and, in AoC, Elite and the single headquarters. That is the audio package's recovery point.

## Restoration has dependencies

Restoring an older EXE also removes later patches. An EXE from before Elite loses its native sections even if newer loose databases remain. That is not a coherent restoration.

Choose the return stage, identify its files/manifests and restore a compatible set. Close the games before replacing loaded EXEs or DLLs.

Copies in `archive/restoration/` are **sanitized references**. `${GAME_ROOT}` and `${WORKSPACE}` are placeholders rather than real destinations. Operational scripts with full manifests and backups remain in the original local artifacts.

## After a mod update

1. Save a coherent copy and hashes of the current state.
2. Identify replaced components: DLL, configuration, EXE, databases or maps.
3. Check executable signatures before reusing offsets.
4. Validate the citizen menu and map spawning separately.
5. Check production references, lists and counts.
6. Check attributes, display, headquarters uniqueness and voices.
7. Repeat media loading, epoch requirements and a match test.

Replacing the mod DLL does not automatically validate EXE patches. This documentation applies to recorded hashes, not every Empire Earth Gold edition.

## Investigated failures and inspection points

| Symptom | Check |
|---|---|
| Menu accepts 250 but match spawns fewer | Selected map, starting scripts, own-generator limit |
| Vehicle button missing | Technology builder, producer list/count, button position |
| Bonus does not unlock building | Civilization, epoch, technology 1929, event 1499 |
| Placeholder or percentage | List formatting and attribute 36 handling |
| Blank rows | Required serialized tokens |
| Second headquarters allowed | EXE build, authorization hook, object 753 in player list |
| WAV exists but response differs | Registration, path and on-demand loading |

These checks resolved failures encountered during development. Other problems may have different causes.

## Returning from animated mining and local recovery

To undo only chapter 17's work, close the games and use the operational workspace script outputs/Restaurar-antes-mineracao-animacao.ps1. Its collection-root backup is backup-mining-animation-recovery-20261213-172130. It restores the previous three DLLs, Advanced Mining 12 and existing databases, removing dbgraphics.dat files absent before that stage. This returns to the gathering Rock Thrower without animations received from Antigravity. The [parameterized copy](../../archive/restoration/Restaurar-antes-mineracao-animacao.ps1) requires filling its placeholders; backups are local and installation-specific. Review overwritten files before applying an old rollback over later changes.
