# SPDX-License-Identifier: GPL-3.0-or-later
MAPPING=/usr/Engine/AssignmentFiles/PresetAssignmentFiles/NH08/NH08_Controller_Assignments.qml
dbg "dump $MAPPING $FWORK/mapping.in"
python3 -I "$MOD/patch_qml.py" "$FWORK/mapping.in" "$FWORK/mapping"
replace "$FWORK/mapping" "$MAPPING"

dbg "dump /usr/Engine/Engine $FWORK/Engine.in"
python3 -I "$MOD/patch_engine_noupdate.py" "$FWORK/Engine.in" "$FWORK/Engine.out"
replace "$FWORK/Engine.out" "/usr/Engine/Engine"
