# SPDX-License-Identifier: GPL-3.0-or-later
DEV=${DEVICE_KEY:-NH08}
MAPPING=/usr/Engine/AssignmentFiles/PresetAssignmentFiles/${DEV}/${DEV}_Controller_Assignments.qml
dbg "dump $MAPPING $FWORK/mapping.in"
python3 -I "$MOD/patch_qml.py" "$FWORK/mapping.in" "$FWORK/mapping"
replace "$FWORK/mapping" "$MAPPING"

dbg "dump /usr/Engine/Engine $FWORK/Engine.in"
python3 -I "$MOD/patch_engine_noupdate.py" "$FWORK/Engine.in" "$FWORK/Engine.out"
replace "$FWORK/Engine.out" "/usr/Engine/Engine"


cat << 'CLUBEOF' > "$FWORK/club.txt"
====================================================
  MIXSTREAM PRO - CLUB EDITION v1.3.0 GOLD
  by Crei-G & thykka
====================================================

[MAIN FX & TOUCH FX]
- 20 Main FX (press FX 1-4 buttons to cycle)
- All 10 Touch FX unlocked on screen
- SHIFT + Browse Encoder: Change FX Beat Division
- SHIFT + FX Paddle: Instant Echo Out (auto-restores FX)
- Hold SHIFT + FX 1-4: Momentary Key Shift (-2, -1, +1, +2)

[FULL STEMS & EQS]
- SHIFT + CUE (Stems Mode): Latches HIGH/MID/LOW EQs to
  Vocals / Melody+Bass / Drums (Hold SHIFT = 3-Band EQ)
- Other Pad Modes: Hold SHIFT + EQs = Stems EQs
- Stems Mode + Hold SHIFT + Pads 1-4: Direct Hot Cues 1-4
- Auto Loop Mode + Hold SHIFT + Pads 1-4: Stem Pad Mutes

[NAVIGATION & SLIP]
- Auto Loop Mode + Pitch Bend [-]/[+]: Beat Jump
- Auto Loop Mode + SHIFT + [-]/[+]: Halve/Double Jump Size
- SHIFT + Wheel (Vinyl): Slip Mode Toggle
- Hold Wheel (Vinyl): 4-Way CDJ Reverse Slip
====================================================
CLUBEOF
add "$FWORK/club.txt" /usr/Engine/a 0644
