# Ambulances, missiles and robotized voices

**English** | [Português (Brasil)](../25-ambulancias-misseis-e-vozes-robotizadas.md)

New Horizons 2.5.0 adds ambulances, adjusts nuclear missiles and changes robot-citizen voices. It retains Age of AI `7e6164b` and packages earlier customizations in the same installer. Reports distinguish completed tests from pending checks.

## Ambulance at the Hospital

**Ambulance** brings medical care to troops. It is produced at the **Hospital** from **Atomic Age — WW1** in both games. Select a completed hospital and use the vehicle button. Cost: **500 gold and 800 iron**; base production time **65 seconds**. It has **600 HP** and base speed **18**.

Move it near wounded units and order it to stop. After **two stationary seconds**, it can automatically treat eligible units in range. Movement suspends treatment. It uses native Hospital healing rules, including alliance and repairable-unit filters; it has no custom patient-chasing routine.

Range follows Hospital: both use the same healing effect and area scale. In the checked configuration, the radius was **9 terrain units** for Hospital and both observed ambulances. Four native research effects that replace Hospital healing also received equivalent ambulance applications. The native rule retains the strongest effect; overlapping sources should not add their treatment rates.

Ambulance has **no passengers** and no attack. Cost makes mobile medical support an economic choice; vulnerability requires protection. Availability was added for all players, but no specific Age of AI strategy chooses when to produce it.

## Two models for all later eras

| Period | Model |
|---|---|
| World War I, World War II and Modern | Classic military vehicle with medical compartment. |
| Digital, Nano and Space | Modern medical van with futuristic details. |

Hospital offers one unit called **Ambulance**. On entering Digital, the game switches model and icon, including existing ambulances. There are not two competing purchase options. Empire Earth retains the modern version through its final era; Space belongs to Art of Conquest.

Both CEM models, textures and icons were created for the addon. They include idle, movement and destruction frames. Medical symbols are white crosses on colored panels.

![Classic ambulance in-game](../../assets/ambulance/classic-native.png)

![Modern ambulance in-game](../../assets/ambulance/future-native.png)

## Larger nuclear missile destruction radius

Configured destruction radius changes from **3.5 to 7.0**. Doubling radius means approximately **four times the geometric area**, though actual damage still depends on engine rules, targets and terrain. Launch bases were also changed: the engine obtains impact attributes from them, so editing only the projectile would not suffice.

ICBM speed changes from **4.7 to 5.64**, a **20%** increase. The Art of Conquest base's missile changes from **2.2 to 2.64**. Both accelerations also rise 20%. These internal units do not directly represent travel seconds. Ascent and trajectory retain original behavior.

The adjustment covers objects `67`, `225`, `749` and `750` according to game edition. Aircraft-dropped nuclear bomb object `500` and other weapons do not receive it. Explosion visual size was not globally enlarged.

## Robotized human voices

Art of Conquest robot citizens in Nano/Space receive **three male and three female English variants**. Human-voice synthesis received metallic sound processing. Profiles no longer select original grunts shared between the two voices.

| Profile | Lines |
|---|---|
| Male | “Awaiting your command.”; “Coordinates received.”; “Work sequence engaged.” |
| Female | “Systems ready for your command.”; “Coordinates confirmed.”; “Beginning the assigned task.” |

Files are mono 22,050 Hz, 8-bit PCM WAVs loaded by the game. No synthesis or AI-service connection occurs during matches. Other voice profiles retain their previous pools.

The previous 16 future-era files remain stored for compatibility and rollback, but the two robot profiles now select only their three new variants per sex. Thus **226 stored files do not mean 226 simultaneously active lines**. Empire Earth, which lacks these AoC robot citizens, retains its previous set.

## How to check in-game

1. Start a new WW1 match, complete Hospital and gather 500 gold/800 iron. Check the Ambulance option and produce it.
2. Place a wounded unit nearby, leave the vehicle still for two seconds and watch HP. Move it to check treatment suspension.
3. Advance to Digital and check model/icon changes on that same vehicle.
4. In AoC, advance to Nano/Space and select citizens of both sexes to hear new responses.

New matches are the reference for added database technologies. Saving/reopening a match created with this stage is tested separately from migrating saves predating ambulances. Multiplayer, every bonus combination and long campaigns need separate testing.

## Local validation results

Both games completed Hospital production with exactly 500 gold/800 iron deducted. Technology was unavailable before WW1. A wounded unit increased from 10 to 40 HP over six seconds beside a stationary ambulance; during observed movement it stayed at 10. Hospital plus ambulance did not double treatment; Hospital continued healing while the vehicle moved.

Digital model switching and save/reopen passed in both games. Hospital and saved ambulances had radius 9 and equal treatment strength. Units remained selectable in later future eras.

For ICBM `225`, a target five units from the reference point survived with old attributes and was destroyed with new ones; a target ten units away remained intact. The flying missile reached speed 5.64. Launch used the native weapon routine in an isolated copy; this script does not validate every normal base click and requirement.

For AoC special base `749` and missile `750`, new attributes were checked. A script trying to launch a separately created missile did not reproduce production, storage and launch and stayed motionless. **This second model's flight and impact still need checking through the normal interface.** That script was not counted as a pass.

Six recordings passed format and text-recognition checks. AoC loaded 226 distinct samples, including legacy files, and Nano/Space citizens referenced three new IDs per sex. Loading does not assess audible voice performance.

Reports: [reports/local-medical-update](../../reports/local-medical-update). Pre-install backup: `backup-new-horizons-medical-20261214-223538` at game root, with `Restore-Previous.ps1`. Isolated restoration tests preserved subsequent edits, restored old files, removed new ones and accepted an idempotent second run.

## Installation and updating in 2.5.0

The complete installer includes all necessary models, textures, sounds and patches. It installs on compatible vanilla or updates directly from 2.0.0, 2.1.0, 2.2.0, 2.3.0 and 2.4.0. The EXE matrix passed all five paths, exact rollback, re-update, uninstall to originals and interrupted-operation recovery.

Package-installed games passed 220/226 sample loading, every era and circular controls. Hospital ambulance production, costs, treatment and model switching were repeated there without externally copying mod files. [Package results](../../reports/windows-setup-2.5.0-completion.json) use the distributed EXE's SHA-256.
