import sys, pathlib, re

txt = pathlib.Path(sys.argv[1]).read_text()
for imp in ["import Planck 1.0", "import InputAssignment 0.1", "import OutputAssignment 0.1"]:
    if imp not in txt:
        txt = imp + "\n" + txt

new_browse = '\tBrowseEncoder {\n\t\tpushNote: 6\n\t\tturnCC: 5\n\t\tenabled: !globalConfig.shift\n\t}'
txt, n1 = re.subn(r'^[ \t]*BrowseEncoder\s*\{[^}]*\}', new_browse, txt, count=1, flags=re.M)
assert n1 == 1

new_menu = '''\tValueNoteAssignment {
\t\tchannel: globalConfig.midiChannel; note: 7
\t\toutput: QtObject {
\t\t\tproperty bool lockedRevSlip: false
\t\t\tproperty bool tempSlip: false
\t\t\tfunction setValue(c, p, e) {
\t\t\t\tif (!e) return;
\t\t\t\tvar pDir = Planck.getProperty("/Engine/Deck2/Track/Direction");
\t\t\t\tvar pSlip = Planck.getProperty("/Engine/Deck2/Track/SlipMode");
\t\t\t\tif (!pDir || !pDir.translator) return;
\t\t\t\tvar slipOn = pSlip && pSlip.translator ? pSlip.translator.state : false;
\t\t\t\tif (tempSlip && !p) {
\t\t\t\t\tpDir.translator.state = false;
\t\t\t\t\tif (pSlip && pSlip.translator) pSlip.translator.state = false;
\t\t\t\t\ttempSlip = false;
\t\t\t\t\treturn;
\t\t\t\t}
\t\t\t\tif (slipOn) {
\t\t\t\t\tif (p) {
\t\t\t\t\t\tif (globalConfig.shift) {
\t\t\t\t\t\t\tlockedRevSlip = !lockedRevSlip;
\t\t\t\t\t\t\tpDir.translator.state = lockedRevSlip;
\t\t\t\t\t\t} else if (lockedRevSlip) {
\t\t\t\t\t\t\tlockedRevSlip = false;
\t\t\t\t\t\t\tpDir.translator.state = false;
\t\t\t\t\t\t} else {
\t\t\t\t\t\t\tpDir.translator.state = true;
\t\t\t\t\t\t}
\t\t\t\t\t} else if (!lockedRevSlip) {
\t\t\t\t\t\tpDir.translator.state = false;
\t\t\t\t\t}
\t\t\t\t} else if (p) {
\t\t\t\t\tlockedRevSlip = false;
\t\t\t\t\tif (globalConfig.shift && pSlip && pSlip.translator) {
\t\t\t\t\t\ttempSlip = true;
\t\t\t\t\t\tpSlip.translator.state = true;
\t\t\t\t\t\tpDir.translator.state = true;
\t\t\t\t\t} else {
\t\t\t\t\t\tpDir.translator.state = !pDir.translator.state;
\t\t\t\t\t}
\t\t\t\t}
\t\t\t}
\t\t}
\t}'''
txt, n2 = re.subn(r'^[ \t]*Menu\s*\{[^}]*\}', new_menu, txt, count=1, flags=re.M)
assert n2 == 1

new_media = '''\tValueNoteAssignment {
\t\tchannel: globalConfig.midiChannel; note: 34
\t\toutput: QtObject {
\t\t\tproperty bool lockedRevSlip: false
\t\t\tproperty bool tempSlip: false
\t\t\tfunction setValue(c, p, e) {
\t\t\t\tif (!e) return;
\t\t\t\tvar pDir = Planck.getProperty("/Engine/Deck1/Track/Direction");
\t\t\t\tvar pSlip = Planck.getProperty("/Engine/Deck1/Track/SlipMode");
\t\t\t\tif (!pDir || !pDir.translator) return;
\t\t\t\tvar slipOn = pSlip && pSlip.translator ? pSlip.translator.state : false;
\t\t\t\tif (tempSlip && !p) {
\t\t\t\t\tpDir.translator.state = false;
\t\t\t\t\tif (pSlip && pSlip.translator) pSlip.translator.state = false;
\t\t\t\t\ttempSlip = false;
\t\t\t\t\treturn;
\t\t\t\t}
\t\t\t\tif (slipOn) {
\t\t\t\t\tif (p) {
\t\t\t\t\t\tif (globalConfig.shift) {
\t\t\t\t\t\t\tlockedRevSlip = !lockedRevSlip;
\t\t\t\t\t\t\tpDir.translator.state = lockedRevSlip;
\t\t\t\t\t\t} else if (lockedRevSlip) {
\t\t\t\t\t\t\tlockedRevSlip = false;
\t\t\t\t\t\t\tpDir.translator.state = false;
\t\t\t\t\t\t} else {
\t\t\t\t\t\t\tpDir.translator.state = true;
\t\t\t\t\t\t}
\t\t\t\t\t} else if (!lockedRevSlip) {
\t\t\t\t\t\tpDir.translator.state = false;
\t\t\t\t\t}
\t\t\t\t} else if (p) {
\t\t\t\t\tlockedRevSlip = false;
\t\t\t\t\tif (globalConfig.shift && pSlip && pSlip.translator) {
\t\t\t\t\t\ttempSlip = true;
\t\t\t\t\t\tpSlip.translator.state = true;
\t\t\t\t\t\tpDir.translator.state = true;
\t\t\t\t\t} else {
\t\t\t\t\t\tpDir.translator.state = !pDir.translator.state;
\t\t\t\t\t}
\t\t\t\t}
\t\t\t}
\t\t}
\t}'''
txt, n3 = re.subn(r'^[ \t]*Media\s*\{[\s\S]*?mediaButtonsShiftEnabled:[^\n]*\n[ \t]*\}', new_media, txt, count=1, flags=re.M)
assert n3 == 1

new_wheel = '''\t\t\tSlip { note: 35 }
\t\t\tItem {
\t\t\t\treadonly property var pSlip: Planck.getProperty(deckConfig.activeDeckTrackPath + "SlipMode")
\t\t\t\treadonly property bool slipOn: pSlip && pSlip.translator ? pSlip.translator.state : false
\t\t\t\treadonly property var pDir: Planck.getProperty(deckConfig.activeDeckTrackPath + "Direction")
\t\t\t\treadonly property bool revOn: pDir && pDir.translator ? pDir.translator.state : false
\t\t\t\treadonly property var pPos: Planck.getProperty(deckConfig.activeDeckTrackPath + "PlayPosition")
\t\t\t\treadonly property var pSetPos: Planck.getProperty(deckConfig.activeDeckTrackPath + "SetSongPosition")
\t\t\t\tproperty real revStartPos: -1
\t\t\t\tproperty real revStartTime: 0
\t\t\t\tonRevOnChanged: {
\t\t\t\t\tif (!pPos || !pPos.translator || !pSetPos || !pSetPos.translator) return;
\t\t\t\t\tif (revOn && slipOn) { revStartPos = Number(pPos.translator.value); revStartTime = Date.now(); }
\t\t\t\t\telse if (!revOn && revStartPos >= 0) {
\t\t\t\t\t\tif (slipOn) {
\t\t\t\t\t\t\tvar cur = Number(pPos.translator.value), dt = Math.max(1, Date.now() - revStartTime), diff = Math.max(0, revStartPos - cur);
\t\t\t\t\t\t\tvar target = revStartPos + diff + (diff / dt) * 40.0;
\t\t\t\t\t\t\tif (target > 0.0 && target < 0.999) pSetPos.translator.value = target;
\t\t\t\t\t\t}
\t\t\t\t\t\trevStartPos = -1;
\t\t\t\t\t}
\t\t\t\t}
\t\t\t}'''
txt, n4 = re.subn(r'^[ \t]*Wheel\s*\{[^}]*\}', new_wheel, txt, count=0, flags=re.M)
assert n4 >= 1

new_sweep = '''\t\t\tSweepFxKnob { cc: 11 }
\t\t\tItem {
\t\t\t\treadonly property string stripPath: String(mixerChannelConfig.channelStripModePath)
\t\t\t\treadonly property var pMode: Planck.getProperty(stripPath)
\t\t\t\treadonly property bool shiftHeld: globalConfig.shift
\t\t\t\treadonly property bool isCh1: stripPath.indexOf("Channel1") !== -1
\t\t\t\treadonly property bool isCh2: stripPath.indexOf("Channel2") !== -1
\t\t\t\treadonly property bool stemsModeOn: isCh1 ? momentaryKeyShift.deck1Stems : (isCh2 ? momentaryKeyShift.deck2Stems : false)
\t\t\t\treadonly property bool targetStemStrip: stemsModeOn ? !shiftHeld : shiftHeld
\t\t\t\tonTargetStemStripChanged: {
\t\t\t\t\tif (!pMode || !pMode.translator) return;
\t\t\t\t\tpMode.translator.state = targetStemStrip;
\t\t\t\t}
\t\t\t}'''
txt, n5 = re.subn(r'^[ \t]*SweepFxKnob\s*\{[^}]*\}', new_sweep, txt, count=0, flags=re.M)
assert n5 >= 1

new_action_pads = '''			Item {
				id: customPadBankTracker
				property bool beatJumpPadsActive: false
				property bool stemsArmed: false
				readonly property bool isStemsNow: deckConfig.inDJMode && deckConfig.padsModeIsStems && !beatJumpPadsActive
				onIsStemsNowChanged: {
					if (deckConfig.name === "Left") momentaryKeyShift.deck1Stems = isStemsNow;
					else if (deckConfig.name === "Right") momentaryKeyShift.deck2Stems = isStemsNow;
				}
				Component.onCompleted: {
					if (deckConfig.name === "Left") momentaryKeyShift.deck1Stems = isStemsNow;
					else if (deckConfig.name === "Right") momentaryKeyShift.deck2Stems = isStemsNow;
				}
				ValueNoteAssignment {
					channel: deckConfig.midiChannel; note: 11; enabled: deckConfig.inDJMode
					output: QtObject {
						function setValue(c, p, e) {
							if (!e || !p) return;
							if (globalConfig.shift) {
								if (customPadBankTracker.stemsArmed) {
									customPadBankTracker.beatJumpPadsActive = true;
									customPadBankTracker.stemsArmed = false;
								} else {
									customPadBankTracker.beatJumpPadsActive = false;
									customPadBankTracker.stemsArmed = true;
								}
							} else {
								customPadBankTracker.beatJumpPadsActive = false;
								customPadBankTracker.stemsArmed = false;
							}
						}
					}
				}
				Repeater {
					model: [12, 13, 14]
					ValueNoteAssignment {
						channel: deckConfig.midiChannel; note: modelData; enabled: deckConfig.inDJMode
						output: QtObject {
							function setValue(c, p, e) {
								if (e && p) {
									customPadBankTracker.beatJumpPadsActive = false;
									customPadBankTracker.stemsArmed = false;
								}
							}
						}
					}
				}
			}
			ActionPads {
				firstPadNote: 15
				ledType: LedType.Simple
				enabled: !customPadBankTracker.beatJumpPadsActive
			}
			Repeater {
				model: [
					{ note: 15, shiftNote: 23, part: "Vocal", cueNum: 1, jumpTarget: "BeatJump/JumpBack" },
					{ note: 16, shiftNote: 24, part: "Melody", cueNum: 2, jumpTarget: "BeatJump/JumpForward" },
					{ note: 17, shiftNote: 25, part: "Bass", cueNum: 3, jumpTarget: "BeatJump/DecreaseBeatJumpSize" },
					{ note: 18, shiftNote: 26, part: "Drums", cueNum: 4, jumpTarget: "BeatJump/IncreaseBeatJumpSize" }
				]
				Item {
					readonly property var pStem: Planck.getProperty(deckConfig.activeDeckPath + "Stems/" + modelData.part)
					readonly property var pCue: Planck.getProperty(deckConfig.activeDeckTrackPath + "QuickCue" + modelData.cueNum)
					readonly property bool autoLoopShiftGate: globalConfig.shift && deckConfig.inDJMode && deckConfig.padsModeIsAutoLoop
					readonly property bool stemsShiftGate: globalConfig.shift && deckConfig.inDJMode && deckConfig.padsModeIsStems
					readonly property bool beatJumpPadGate: !globalConfig.shift && deckConfig.inDJMode && customPadBankTracker.beatJumpPadsActive
					function fireStem() {
						if (pStem && pStem.translator) {
							pStem.translator.state = false;
							pStem.translator.state = true;
						}
					}
					function handlePad(pressed) {
						if (autoLoopShiftGate) {
							if (pressed) fireStem();
						} else if (stemsShiftGate) {
							if (pCue && pCue.translator) pCue.translator.state = !!pressed;
						}
					}
					ValueNoteAssignment {
						channel: deckConfig.midiChannel
						note: modelData.note
						enabled: autoLoopShiftGate || stemsShiftGate
						output: QtObject { function setValue(c, p, e) { if (e) handlePad(p); } }
					}
					ValueNoteAssignment {
						channel: deckConfig.midiChannel
						note: modelData.shiftNote
						enabled: autoLoopShiftGate || stemsShiftGate
						output: QtObject { function setValue(c, p, e) { if (e) handlePad(p); } }
					}
					ValueNoteAssignment {
						channel: deckConfig.midiChannel
						note: modelData.note
						enabled: beatJumpPadGate && (modelData.note === 15 || modelData.note === 16)
						output: ActionOutput {
							target: PropertyTarget { path: deckConfig.activeDeckTrackPath + modelData.jumpTarget }
						}
					}
					ValueNoteAssignment {
						channel: deckConfig.midiChannel
						note: modelData.note
						enabled: beatJumpPadGate && (modelData.note === 17 || modelData.note === 18)
						output: IncDecValueOutput {
							target: PropertyTarget { path: deckConfig.activeDeckTrackPath + "BeatJump/BeatJumpIndex" }
							increaseValue: modelData.note === 18
							changeAmount: 1
							roundRobin: false
						}
					}
					OutputAssignment {
						properties: { "ledValue": "" }
						readonly property bool active: customPadBankTracker.beatJumpPadsActive && deckConfig.inDJMode
						readonly property bool isJumpPad: modelData.note === 15 || modelData.note === 16
						readonly property int ledValue: active ? (isJumpPad ? 127 : (globalConfig.flashStateSlow ? 127 : 1)) : 0
						function send() {
							if (active) device.sendSimpleColor(deckConfig.midiChannel, modelData.note, ledValue);
						}
						onLedValueChanged: send()
						onActiveChanged: { if (active) ledRefreshTimer.restart(); }
						Timer { id: ledRefreshTimer; interval: 60; repeat: false; onTriggered: parent.send() }
						Component.onCompleted: send()
					}
				}
			}'''
txt, n6 = re.subn(r'ActionPads\s*\{[\s\S]*?\}', new_action_pads, txt, count=0)
assert n6 >= 1, f"Expected ActionPads replacement, got {n6}"

fx_end_block = '''
\tRepeater {
\t\tmodel: fxConfig.channelNames
\t\tValueCCAssignment {
\t\t\tchannel: globalConfig.midiChannel; cc: 5; enabled: globalConfig.shift
\t\t\toutput: EncoderToActionOutput {
\t\t\t\ttargetLeft: PropertyTarget { path: fxConfig.channel[modelData].djfxPath + "DecrementBeats" }
\t\t\t\ttargetRight: PropertyTarget { path: fxConfig.channel[modelData].djfxPath + "IncrementBeats" }
\t\t\t}
\t\t}
\t}

\tItem {
\t\tid: shiftPaddleEchoOut
\t\tEffectNames { id: eoNames }
\t\tproperty string savedFx: ""
\t\tproperty int activeChannel: 0
\t\tTimer {
\t\t\tid: activateEoTimer; interval: 25; repeat: false
\t\t\tonTriggered: {
\t\t\t\tvar ch = shiftPaddleEchoOut.activeChannel === 1 ? fxConfig.channel["Channel1"] : fxConfig.channel["Channel2"];
\t\t\t\tif (ch && ch.pActive && ch.pActive.translator) {
\t\t\t\t\tch.pActive.translator.state = false;
\t\t\t\t\tch.pActive.translator.state = true;
\t\t\t\t}
\t\t\t}
\t\t}
\t\tTimer {
\t\t\tid: restoreFxTimer; interval: 60; repeat: false
\t\t\tonTriggered: {
\t\t\t\tvar ch1 = fxConfig.channel["Channel1"], ch2 = fxConfig.channel["Channel2"];
\t\t\t\tif (shiftPaddleEchoOut.savedFx !== "") {
\t\t\t\t\tif (ch1 && ch1.pFxType && ch1.pFxType.translator) ch1.pFxType.translator.string = shiftPaddleEchoOut.savedFx;
\t\t\t\t\tif (ch2 && ch2.pFxType && ch2.pFxType.translator) ch2.pFxType.translator.string = shiftPaddleEchoOut.savedFx;
\t\t\t\t}
\t\t\t\tshiftPaddleEchoOut.activeChannel = 0;
\t\t\t}
\t\t}
\t\tfunction triggerEchoOut(chNum, on) {
\t\t\tvar ch1 = fxConfig.channel["Channel1"], ch2 = fxConfig.channel["Channel2"];
\t\t\tif (on) {
\t\t\t\trestoreFxTimer.stop();
\t\t\t\tif (activeChannel === 0) savedFx = ch1.fxType;
\t\t\t\tactiveChannel = chNum;
\t\t\t\tif (ch1 && ch1.pFxType && ch1.pFxType.translator) ch1.pFxType.translator.string = eoNames.kEchoOut;
\t\t\t\tif (ch2 && ch2.pFxType && ch2.pFxType.translator) ch2.pFxType.translator.string = eoNames.kEchoOut;
\t\t\t\tactivateEoTimer.restart();
\t\t\t} else if (activeChannel === chNum) {
\t\t\t\tactivateEoTimer.stop();
\t\t\t\tif (ch1 && ch1.pActive && ch1.pActive.translator) ch1.pActive.translator.state = false;
\t\t\t\tif (ch2 && ch2.pActive && ch2.pActive.translator) ch2.pActive.translator.state = false;
\t\t\t\trestoreFxTimer.restart();
\t\t\t}
\t\t}
\t\tValueNoteAssignment {
\t\t\tchannel: 4; note: 4
\t\t\toutput: QtObject { function setValue(c, p, e) { if (p && globalConfig.shift) shiftPaddleEchoOut.triggerEchoOut(1, true); else if (!p && shiftPaddleEchoOut.activeChannel === 1) shiftPaddleEchoOut.triggerEchoOut(1, false); } }
\t\t}
\t\tValueNoteAssignment {
\t\t\tchannel: 5; note: 4
\t\t\toutput: QtObject { function setValue(c, p, e) { if (p && globalConfig.shift) shiftPaddleEchoOut.triggerEchoOut(2, true); else if (!p && shiftPaddleEchoOut.activeChannel === 2) shiftPaddleEchoOut.triggerEchoOut(2, false); } }
\t\t}
\t}
}
'''
txt = txt.rstrip()[:-1] + fx_end_block

old_line = "fxButtons.select(fxButton.nextEffect())"
new_line = """if (!globalConfig.shift) {
\t\t\t\t\t\t\t\t\tfxButtons.select(fxButton.nextEffect());
\t\t\t\t\t\t\t\t} else {
\t\t\t\t\t\t\t\t\tif (fxButton.note === 0) momentaryKeyShift.step(1, 1);
\t\t\t\t\t\t\t\t\telse if (fxButton.note === 2) momentaryKeyShift.step(1, -1);
\t\t\t\t\t\t\t\t\telse if (fxButton.note === 1) momentaryKeyShift.step(2, 1);
\t\t\t\t\t\t\t\t\telse if (fxButton.note === 3) momentaryKeyShift.step(2, -1);
\t\t\t\t\t\t\t\t}"""

assert txt.count(old_line) == 1, f"Expected 1 occurrence of old_line, got {txt.count(old_line)}"
txt = txt.replace(old_line, new_line, 1)

keyshift_helper = """
\tItem {
\t\tid: momentaryKeyShift
\t\tproperty bool shifted1: false
\t\tproperty bool shifted2: false
\t\tproperty bool deck1Stems: false
\t\tproperty bool deck2Stems: false
\t\treadonly property bool shiftHeld: globalConfig.shift

\t\tfunction step(deckNum, dir) {
\t\t\tvar path = "/Engine/Deck" + deckNum + "/Track/" + (dir > 0 ? "IncrementKey" : "DecrementKey");
\t\t\tvar prop = Planck.getProperty(path);
\t\t\tif (prop && prop.translator) {
\t\t\t\tprop.translator.state = false;
\t\t\t\tprop.translator.state = true;
\t\t\t}
\t\t\tif (deckNum === 1) shifted1 = true;
\t\t\tif (deckNum === 2) shifted2 = true;
\t\t}

\t\tfunction resetDeck(deckNum) {
\t\t\tvar rProp = Planck.getProperty("/Engine/Deck" + deckNum + "/Track/KeyReset");
\t\t\tif (rProp && rProp.translator) {
\t\t\t\trProp.translator.state = false;
\t\t\t\trProp.translator.state = true;
\t\t\t}
\t\t}

\t\tonShiftHeldChanged: {
\t\t\tif (!shiftHeld) {
\t\t\t\tif (shifted1) { shifted1 = false; resetDeck(1); }
\t\t\t\tif (shifted2) { shifted2 = false; resetDeck(2); }
\t\t\t}
\t\t}
\t}

\tItem {
\t\tid: sweepFxLedIndicator
\t\treadonly property var pType1: Planck.getProperty("/Engine/Mixer/Channel1/SweepFx/Type")
\t\treadonly property int activeSweepIdx: {
\t\t\tif (!pType1 || !pType1.translator || !pType1.translator.entries) return 0;
\t\t\tvar idx = pType1.translator.entries.indexOf(pType1.translator.string);
\t\t\treturn idx >= 0 ? idx : 0;
\t\t}
\t\tRepeater {
\t\t\tmodel: [0, 1, 2, 3]
\t\t\tOutputAssignment {
\t\t\t\tenabled: globalConfig.shift
\t\t\t\tproperties: { 'ledValue': '', 'enabled': '' }
\t\t\t\treadonly property int ledValue: (sweepFxLedIndicator.activeSweepIdx === modelData) ? 127 : 0
\t\t\t\tfunction send() {
\t\t\t\t\tif (!globalConfig.shift) return;
\t\t\t\t\tdevice.sendSimpleColor(globalConfig.midiChannel, modelData, ledValue);
\t\t\t\t}
\t\t\t\tComponent.onCompleted: send()
\t\t\t}
\t\t}
\t}
}
"""
txt = txt.rstrip()[:-1] + keyshift_helper

pathlib.Path(sys.argv[2]).write_text(txt)
print("VERIFIED: Full v1.2.0 Gold QML (Stems EQ + Instant Echo Out + Momentary Key Shift + Auto-Loop Stems Pads) written!")
