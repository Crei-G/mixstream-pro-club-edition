#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Mixstream Pro / Pro+ / Pro Go - Club Edition v1.3.0 Gold Builder for EngineX OS 5.4.0.5
# Usage: python3 enginex/build_enginex.py <path-to-EngineX-Update.img> [output.img]

import os, pathlib, re, shutil, subprocess, sys

if len(sys.argv) < 2:
    sys.exit("Usage: python3 enginex/build_enginex.py <EngineX-Update.img> [output.img]")

ROOT = pathlib.Path(__file__).resolve().parent.parent
IN_IMG = pathlib.Path(sys.argv[1]).resolve()
if not IN_IMG.is_file():
    sys.exit(f"ERROR: Input image not found: {IN_IMG}")

WORK = ROOT / "out" / "enginex_work"
if WORK.exists():
    shutil.rmtree(WORK)
WORK.mkdir(parents=True)

DEBUGFS = "/sbin/debugfs" if os.path.exists("/sbin/debugfs") else "debugfs"
E2FSCK = "/sbin/e2fsck" if os.path.exists("/sbin/e2fsck") else "e2fsck"

print(f"1. Inspecting & extracting {IN_IMG.name}...")
inspect_out = subprocess.check_output(
    ["python3", "-I", str(ROOT / "tools/az01img.py"), "inspect", str(IN_IMG)], text=True
)
print(inspect_out.strip())

if len(sys.argv) >= 3:
    OUT_IMG = pathlib.Path(sys.argv[2]).resolve()
else:
    if "NH08S" in inspect_out:
        out_name = "MIXSTREAMPROGO-5.4.0.5-ClubEdition-Update.img"
    elif "NH10" in inspect_out:
        out_name = "MIXSTREAMPROPLUS-5.4.0.5-ClubEdition-Update.img"
    else:
        out_name = "MIXSTREAMPRO-5.4.0.5-ClubEdition-Update.img"
    OUT_IMG = ROOT / "out" / out_name

subprocess.run(
    ["python3", "-I", str(ROOT / "tools/az01img.py"), "extract", str(IN_IMG), str(WORK)],
    check=True
)
rootfs = WORK / "rootfs.raw"

def dbg_dump(remote, local):
    subprocess.run([DEBUGFS, "-R", f"dump {remote} {local}", str(rootfs)], check=True)

print("2. Patching QML assignments for all 3 models (NH08, NH08S, NH10)...")
qml_edit = str(ROOT / "tools/qml-edit.py")
patch_qml = str(ROOT / "mods/custom-controls/patch_qml.py")
patched_qmls = {}

for dev in ["NH08", "NH08S", "NH10"]:
    remote_path = f"/usr/Engine/AssignmentFiles/PresetAssignmentFiles/{dev}/{dev}_Controller_Assignments.qml"
    q_orig = WORK / f"{dev}_orig.qml"
    q_step = WORK / f"{dev}_step.qml"
    q_final = WORK / f"{dev}_final.qml"
    dbg_dump(remote_path, q_orig)

    subprocess.run(["python3", "-I", qml_edit, "block", str(q_orig), str(q_step), "PitchBend {", str(ROOT / "mods/beat-jump/pitch-buttons.qml")], check=True)
    subprocess.run(["python3", "-I", qml_edit, "import", str(q_step), str(q_step), "import InputAssignment 0.1", "import Planck 1.0"], check=True)
    subprocess.run(["python3", "-I", qml_edit, "block", str(q_step), str(q_step), "DJFxSelect {", str(ROOT / "mods/extra-fx/fx-select.qml")], check=True)
    subprocess.run(["python3", "-I", qml_edit, "import", str(q_step), str(q_step), "import OutputAssignment 0.1", "import InputAssignment 0.1"], check=True)
    subprocess.run(["python3", "-I", patch_qml, str(q_step), str(q_final)], check=True)

    q_txt = q_final.read_text()
    q_txt, n_load = re.subn(
        r'Load\s*\{\s*note:\s*model\.loadNote\s*\}',
        'Load {\n                note: model.loadNote\n                enabled: !globalConfig.shift\n            }',
        q_txt,
        count=1
    )
    assert n_load == 1, f"Failed to patch Load block in {dev} (matches={n_load})"
    q_final.write_text(q_txt)
    patched_qmls[dev] = (remote_path, q_final)

print("3. Patching Engine 5.4.0.5 binary (Update Blocker, Easter Eggs & Custom Splash)...")
eng_orig = WORK / "Engine_orig"
eng_final = WORK / "Engine_final"
dbg_dump("/usr/Engine/Engine", eng_orig)
data = eng_orig.read_bytes()

needle = b'id: "FirmwareUpdateAvailable",\n            type: Prompt.Info,\n            title: "Update Now",'
assert data.count(needle) == 1, f"FirmwareUpdateAvailable count: {data.count(needle)}"
idx = data.find(needle)
post_needle = b"let prompt = PlanckGUI.views.prompts.post(messageObject)"
post_idx = data.find(post_needle, idx)
assert 0 < (post_idx - idx) < 400
repl = b"return; // fixstream disabled update popup".ljust(len(post_needle), b" ")
data = data[:post_idx] + repl + data[post_idx + len(post_needle):]

replacements = [
    (b" ${model.displayVersion} is available", b" ${model.displayVersion} Downgrade".ljust(len(b" ${model.displayVersion} is available"), b" ")),
    (b'text: "Send Anonymous Usage Statistics"', b'text: "Send your life story to inMusic"'),
    (b'text: "You\'re running the latest version"', b'text: "Club Edition by Crei-G & thykka  "'),
    (b'buttonText: model.buttonLabel', b'buttonText: "DEMO"'.ljust(len(b'buttonText: model.buttonLabel'), b' ')),
    (b'url: "qrc:/LegalNotice.txt"', b'url: "file:///usr/Engine/a"'),
    (b'buttonText: "Legal"', b'buttonText: "Guide"'),
    (b'text: "Firmware Update Mode"', b'text: "Useless Update Mode "'),
]
for old, new in replacements:
    assert len(old) == len(new) and data.count(old) == 1, f"Failed replacement for {old!r}"
    data = data.replace(old, new, 1)

old_splash = b'Qt.resolvedUrl(\n        `../img/SplashScreen${screenGeometryTag}${multiScreenTag}.png`\n    )'
assert data.count(old_splash) == 1, "5.4.0 SplashScreen string not found"
new_splash = b'"file:///usr/Engine/emod.png" // Club Edition Splash'.ljust(len(old_splash), b' ')
assert len(new_splash) == len(old_splash)
data = data.replace(old_splash, new_splash, 1)

eng_final.write_bytes(data)

print("4. Preparing Club Edition in-device Guide (/usr/Engine/a) & Boot Splash...")
club_txt = WORK / "club.txt"
club_txt.write_text("""====================================================
  MIXSTREAM PRO / PRO+ / GO - CLUB EDITION v1.3.0
  EngineX OS 5.4.0.5 Edition by Crei-G & thykka
====================================================

[MAIN FX & TOUCH FX]
- 20 Main FX (press FX 1-4 buttons to cycle)
- All 10 Touch FX unlocked on screen
- SHIFT + Browse Encoder: Change FX Beat Division
- SHIFT + FX Paddle: Instant Echo Out (auto-restores FX)
- Hold SHIFT + FX 1-4: Momentary Key Shift (-2, -1, +1, +2)

[FULL STEMS & EQS]
- SHIFT + 1x LOAD 1: Classic 3-Band EQ (Both Decks)
- SHIFT + 1x LOAD 2: 4-Stem EQ Mode (Both Decks)
- SHIFT + 2x LOAD 1/2: Per-Deck EQ Toggle
- Hold SHIFT + EQs: Momentary Stems/3-Band Swap
- Stems Mode + Hold SHIFT + Pads 1-4: Direct Hot Cues 1-4
- Auto Loop Mode + Hold SHIFT + Pads 1-4: Stem Pad Mutes

[NAVIGATION & SLIP]
- Auto Loop Mode + Pitch Bend [-]/[+]: Beat Jump
- Auto Loop Mode + SHIFT + [-]/[+]: Halve/Double Jump Size
- SCRATCH: Slip Mode Toggle
- Lighting / Gear: Deck 1/2 Reverse (+SHIFT/SCRATCH = Rev-Slip)
====================================================
""")

splash_png = ROOT / "mods/custom-controls/splash.png"
if not splash_png.exists():
    splash_png = ROOT / "mods/boot-splash/splash.png"

splash_raw = WORK / "custom_splash.raw"
has_raw_splash = False
if shutil.which("ffmpeg") and splash_png.exists():
    subprocess.run([
        "ffmpeg", "-y", "-i", str(splash_png),
        "-vf", "transpose=1,scale=800:1280",
        "-f", "rawvideo", "-pix_fmt", "bgra", str(splash_raw)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if splash_raw.stat().st_size == 4096000:
        has_raw_splash = True
        print("   -> Bootloader splash.raw (800x1280 BGRA) converted!")

print("5. Updating rootfs & verifying filesystem...")
cmds = []
for dev, (remote_path, local_q) in patched_qmls.items():
    p_dir = os.path.dirname(remote_path)
    p_name = os.path.basename(remote_path)
    cmds.extend([
        f"cd {p_dir}",
        f"rm {p_name}",
        f'write "{local_q}" {p_name}',
        f"sif {p_name} mode 0100644",
        f"sif {p_name} uid 0",
        f"sif {p_name} gid 0",
    ])

cmds.extend([
    "cd /usr/Engine",
    "rm Engine",
    f'write "{eng_final}" Engine',
    "sif Engine mode 0100755",
    "sif Engine uid 0",
    "sif Engine gid 0",
    f'write "{club_txt}" a',
    "sif a mode 0100644",
    "sif a uid 0",
    "sif a gid 0",
])

if splash_png.exists():
    cmds.extend([
        f'write "{splash_png}" emod.png',
        "sif emod.png mode 0100644",
        "sif emod.png uid 0",
        "sif emod.png gid 0",
    ])

cmd_file = WORK / "debugfs_cmds.txt"
cmd_file.write_text("\n".join(cmds) + "\n")
subprocess.run([DEBUGFS, "-w", "-f", str(cmd_file), str(rootfs)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
subprocess.run([E2FSCK, "-fn", str(rootfs)], check=True)

print("6. Packing final image...")
pack_cmd = [
    "python3", "-I", str(ROOT / "tools/az01img.py"),
    "write", str(IN_IMG), str(OUT_IMG),
    "--part", f"rootfs={rootfs}"
]
if has_raw_splash:
    pack_cmd.extend(["--part", f"splash={splash_raw}"])

subprocess.run(pack_cmd, check=True)
shutil.rmtree(WORK)

print(f"\nSUCCESS! Built: {OUT_IMG}")
