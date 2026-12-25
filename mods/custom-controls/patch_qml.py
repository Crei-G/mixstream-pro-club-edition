import sys, pathlib, re

txt = pathlib.Path(sys.argv[1]).read_text()
for imp in ["import Planck 1.0", "import InputAssignment 0.1", "import OutputAssignment 0.1"]:
    if imp not in txt:
        txt = imp + "\n" + txt

new_browse = '\tBrowseEncoder {\n\t\tpushNote: 6\n\t\tturnCC: globalConfig.shift ? -1 : 5\n\t\tenabled: !globalConfig.shift\n\t}'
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

new_wheel = '''			Slip { note: 35 }
			Item {
				readonly property var pSlip: Planck.getProperty(deckConfig.activeDeckTrackPath + "SlipMode")
				readonly property bool slipOn: pSlip && pSlip.translator ? pSlip.translator.state : false
				readonly property var pDir: Planck.getProperty(deckConfig.activeDeckTrackPath + "Direction")
				readonly property bool revOn: pDir && pDir.translator ? pDir.translator.state : false
				readonly property var pPos: Planck.getProperty(deckConfig.activeDeckTrackPath + "PlayPosition")
				readonly property var pSetPos: Planck.getProperty(deckConfig.activeDeckTrackPath + "SetSongPosition")
				property real revStartPos: -1
				property real revStartTime: 0
				onRevOnChanged: {
					if (!pPos || !pPos.translator || !pSetPos || !pSetPos.translator) return;
					if (revOn && slipOn) { revStartPos = Number(pPos.translator.value); revStartTime = Date.now(); }
					else if (!revOn && revStartPos >= 0) {
						if (slipOn) {
							var cur = Number(pPos.translator.value), dt = Math.max(1, Date.now() - revStartTime), diff = Math.max(0, revStartPos - cur);
							var target = revStartPos + diff + (diff / dt) * 40.0;
							if (target > 0.0 && target < 0.999) pSetPos.translator.value = target;
						}
						revStartPos = -1;
					}
				}
			}'''
txt, n4 = re.subn(r'^[ \t]*Wheel\s*\{[^}]*\}', new_wheel, txt, count=0, flags=re.M)
assert n4 >= 1






new_sweep = '''\t\t\tSweepFxKnob { cc: 11 }
\t\t\tItem {
\t\t\t\treadonly property string stripPath: String(mixerChannelConfig.channelStripModePath)
\t\t\t\treadonly property var pMode: Planck.getProperty(stripPath)
\t\t\t\treadonly property bool shiftHeld: globalConfig.shift
\t\t\t\treadonly property bool isCh1: stripPath.indexOf("Channel1") !== -1
\t\t\t\treadonly property bool isCh2: stripPath.indexOf("Channel2") !== -1
\t\t\t\treadonly property bool stemsModeOn: isCh1 ? (momentaryKeyShift.eqModeOverride1 === 1 ? false : (momentaryKeyShift.eqModeOverride1 === 2 ? true : momentaryKeyShift.deck1Stems)) : (isCh2 ? (momentaryKeyShift.eqModeOverride2 === 1 ? false : (momentaryKeyShift.eqModeOverride2 === 2 ? true : momentaryKeyShift.deck2Stems)) : false)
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
				property bool cueBank2Active: false
				readonly property bool isStemsActive: deckConfig.inDJMode && deckConfig.padsModeIsStems
				onIsStemsActiveChanged: { if (!isStemsActive) cueBank2Active = false; }
				ValueNoteAssignment {
					channel: deckConfig.midiChannel; note: 11; enabled: globalConfig.shift
					output: QtObject {
						function setValue(c, p, e) {
							if (e && p) {
								if (customPadBankTracker.isStemsActive) {
									customPadBankTracker.cueBank2Active = !customPadBankTracker.cueBank2Active;
								} else {
									customPadBankTracker.cueBank2Active = false;
								}
							}
						}
					}
				}
				Repeater {
					model: [11, 12, 13, 14]
					ValueNoteAssignment {
						channel: deckConfig.midiChannel; note: modelData; enabled: !globalConfig.shift
						output: QtObject {
							function setValue(c, p, e) {
								if (e && p) customPadBankTracker.cueBank2Active = false;
							}
						}
					}
				}
				readonly property bool isStemsNow: deckConfig.inDJMode && deckConfig.padsModeIsStems
				onIsStemsNowChanged: {
					if (deckConfig.name === "Left") { momentaryKeyShift.deck1Stems = isStemsNow; momentaryKeyShift.eqModeOverride1 = 0; }
					else if (deckConfig.name === "Right") { momentaryKeyShift.deck2Stems = isStemsNow; momentaryKeyShift.eqModeOverride2 = 0; }
				}
				Component.onCompleted: {
					if (deckConfig.name === "Left") { momentaryKeyShift.deck1Stems = isStemsNow; momentaryKeyShift.eqModeOverride1 = 0; }
					else if (deckConfig.name === "Right") { momentaryKeyShift.deck2Stems = isStemsNow; momentaryKeyShift.eqModeOverride2 = 0; }
				}
			}
			ActionPads {
				firstPadNote: 15
				ledType: LedType.Simple
				enabled: !customPadBankTracker.cueBank2Active && !(deckConfig.name === "Left" ? momentaryKeyShift.eightCue1 : momentaryKeyShift.eightCue2)
			}
			Item {
				id: beatJumpZeroGuard
				readonly property var pPos: Planck.getProperty(deckConfig.activeDeckTrackPath + "PlayPosition")
				readonly property var pSetPos: Planck.getProperty(deckConfig.activeDeckTrackPath + "SetSongPosition")
				property real preJumpPos: -1
				property int preJumpMult: 1
				function clampIfNegative() {
					if (!pPos || !pPos.translator) return;
					var cur = Number(pPos.translator.value);
					if (cur <= 0.0005 && pSetPos && pSetPos.translator) {
						pSetPos.translator.value = 0.0005;
					}
				}
			}
			Timer {
				id: clampZeroTimer; interval: 80; repeat: false
				onTriggered: {
					beatJumpZeroGuard.clampIfNegative();
					if (beatJumpZeroGuard.pPos && beatJumpZeroGuard.pPos.translator) {
						var nowPos = Number(beatJumpZeroGuard.pPos.translator.value);
						if (nowPos <= 0.001) {
							var fwd = Planck.getProperty(deckConfig.activeDeckTrackPath + "BeatJump/JumpForward");
							if (fwd && fwd.translator && beatJumpZeroGuard.preJumpPos <= 0.001) {
								for (var j = 0; j < beatJumpZeroGuard.preJumpMult; j++) {
									fwd.translator.state = false;
									fwd.translator.state = true;
								}
							}
						}
					}
				}
			}
			Timer {
				id: bjLedsRefreshTimer; interval: 45; repeat: false
				onTriggered: {
					var active = customPadBankTracker.cueBank2Active;
					device.sendSimpleColor(deckConfig.midiChannel, 15, active ? 127 : 0);
					device.sendSimpleColor(deckConfig.midiChannel, 16, active ? 127 : 0);
					device.sendSimpleColor(deckConfig.midiChannel, 17, active ? 127 : 0);
					device.sendSimpleColor(deckConfig.midiChannel, 18, active ? 127 : 0);
				}
			}
			Timer {
				id: bjBlinkTimer; interval: 450; running: customPadBankTracker.cueBank2Active; repeat: true
				property bool blinkOn: true
				onTriggered: {
					blinkOn = !blinkOn;
					var v = blinkOn ? 127 : 0;
					device.sendSimpleColor(deckConfig.midiChannel, 17, v);
					device.sendSimpleColor(deckConfig.midiChannel, 18, v);
				}
			}
			Connections {
				target: customPadBankTracker
				onCueBank2ActiveChanged: bjLedsRefreshTimer.restart()
			}
			Repeater {
				model: [
					{ note: 15, dir: "Back", mult: 1 },
					{ note: 16, dir: "Forward", mult: 1 },
					{ note: 17, dir: "Back", mult: 4 },
					{ note: 18, dir: "Forward", mult: 4 }
				]
				Item {
					ValueNoteAssignment {
						channel: deckConfig.midiChannel
						note: modelData.note
						enabled: customPadBankTracker.cueBank2Active && !globalConfig.shift
						output: QtObject {
							function setValue(c, p, e) {
								if (e && p) {
									var prop = Planck.getProperty(deckConfig.activeDeckTrackPath + "BeatJump/Jump" + modelData.dir);
									if (prop && prop.translator) {
										for (var k = 0; k < modelData.mult; k++) {
											prop.translator.state = false;
											prop.translator.state = true;
										}
									}
									if (modelData.dir === "Back") { beatJumpZeroGuard.preJumpPos = (beatJumpZeroGuard.pPos && beatJumpZeroGuard.pPos.translator) ? Number(beatJumpZeroGuard.pPos.translator.value) : 1; beatJumpZeroGuard.preJumpMult = modelData.mult; clampZeroTimer.restart(); }
								}
							}
						}
					}
				}
			}
			Repeater {
				model: [
					{ note: 15, shiftNote: 23, part: "Vocal", cueNum: 1 },
					{ note: 16, shiftNote: 24, part: "Melody", cueNum: 2 },
					{ note: 17, shiftNote: 25, part: "Bass", cueNum: 3 },
					{ note: 18, shiftNote: 26, part: "Drums", cueNum: 4 }
				]
				Item {
					readonly property var pStem: Planck.getProperty(deckConfig.activeDeckPath + "Stems/" + modelData.part)
					readonly property var pCue: Planck.getProperty(deckConfig.activeDeckTrackPath + "QuickCue" + modelData.cueNum)
					readonly property bool autoLoopShiftGate: globalConfig.shift && deckConfig.inDJMode && deckConfig.padsModeIsAutoLoop
					readonly property bool stemsShiftGate: globalConfig.shift && deckConfig.inDJMode && deckConfig.padsModeIsStems
					function fireStem() { if (pStem && pStem.translator) { pStem.translator.state = false; pStem.translator.state = true; } }
					function handlePad(pressed) {
						if (autoLoopShiftGate) { if (pressed) fireStem(); }
						else if (stemsShiftGate) { if (pCue && pCue.translator) pCue.translator.state = !!pressed; }
					}
					ValueNoteAssignment {
						channel: deckConfig.midiChannel; note: modelData.note; enabled: (autoLoopShiftGate || stemsShiftGate) && !(deckConfig.name === "Left" ? momentaryKeyShift.eightCue1 : momentaryKeyShift.eightCue2)
						output: QtObject { function setValue(c, p, e) { if (e) handlePad(p); } }
					}
					ValueNoteAssignment {
						channel: deckConfig.midiChannel; note: modelData.shiftNote; enabled: (autoLoopShiftGate || stemsShiftGate) && !(deckConfig.name === "Left" ? momentaryKeyShift.eightCue1 : momentaryKeyShift.eightCue2)
						output: QtObject { function setValue(c, p, e) { if (e) handlePad(p); } }
					}
                            }
                    }
                    Item {
                            id: eightCueDeckController
                            readonly property bool active8Cue: deckConfig.name === "Left" ? momentaryKeyShift.eightCue1 : momentaryKeyShift.eightCue2
                            Timer {
                                    id: eightCueLedTimer
                                    interval: 60
                                    repeat: false
                                    onTriggered: {
                                            var v = eightCueDeckController.active8Cue ? 127 : 0;
                                            device.sendSimpleColor(deckConfig.midiChannel, 11, v);
                                            device.sendSimpleColor(deckConfig.midiChannel, 12, v);
                                            device.sendSimpleColor(deckConfig.midiChannel, 14, v);
                                            device.sendSimpleColor(deckConfig.midiChannel, 13, v);
                                            device.sendSimpleColor(deckConfig.midiChannel, 15, v);
                                            device.sendSimpleColor(deckConfig.midiChannel, 16, v);
                                            device.sendSimpleColor(deckConfig.midiChannel, 17, v);
                                            device.sendSimpleColor(deckConfig.midiChannel, 18, v);
                                    }
                            }
                            onActive8CueChanged: {
                                    if (active8Cue) {
                                            var pPadMode = Planck.getProperty(deckConfig.activeDeckPath + "PadMode");
                                            if (pPadMode && pPadMode.translator) pPadMode.translator.value = 0;
                                    }
                                    eightCueLedTimer.restart();
                            }
                            Repeater {
                                    model: [
                                            { note: 11, cueNum: 1 },
                                            { note: 12, cueNum: 2 },
                                            { note: 14, cueNum: 3 },
                                            { note: 13, cueNum: 4 },
                                            { note: 15, cueNum: 5 },
                                            { note: 16, cueNum: 6 },
                                            { note: 17, cueNum: 7 },
                                            { note: 18, cueNum: 8 }
                                    ]
                                    ValueNoteAssignment {
                                            channel: deckConfig.midiChannel
                                            note: modelData.note
                                            enabled: eightCueDeckController.active8Cue && !globalConfig.shift
                                            output: QtObject {
                                                    function setValue(c, p, e) {
                                                            if (!e) return;
                                                            var pCue = Planck.getProperty(deckConfig.activeDeckTrackPath + "QuickCue" + modelData.cueNum);
                                                            if (pCue && pCue.translator) pCue.translator.state = !!p;
                                                    }
                                            }
                                    }
                            }
                            Repeater {
                                    model: [
                                            { note: 11, cueNum: 1 },
                                            { note: 12, cueNum: 2 },
                                            { note: 14, cueNum: 3 },
                                            { note: 13, cueNum: 4 },
                                            { note: 23, cueNum: 5 },
                                            { note: 24, cueNum: 6 },
                                            { note: 25, cueNum: 7 },
                                            { note: 26, cueNum: 8 },
                                            { note: 15, cueNum: 5 },
                                            { note: 16, cueNum: 6 },
                                            { note: 17, cueNum: 7 },
                                            { note: 18, cueNum: 8 }
                                    ]
                                    ValueNoteAssignment {
                                            channel: deckConfig.midiChannel
                                            note: modelData.note
                                            enabled: eightCueDeckController.active8Cue && globalConfig.shift
                                            output: QtObject {
                                                    function setValue(c, p, e) {
                                                            if (!e) return;
                                                            var pDel = Planck.getProperty(deckConfig.activeDeckPath + "Pads/Pad" + modelData.cueNum + "/ShiftAction");
                                                            if (pDel && pDel.translator) pDel.translator.state = !!p;
                                                    }
                                            }
                                    }
                            }
                    }'''
txt = re.sub(
    r'PadModeSelect\s*\{[\s\S]*?ListElement\s*\{\s*note:\s*13\s*\}\s*\}\s*\}',
    """PadModeSelect {
                                enabled: !(deckConfig.name === "Left" ? momentaryKeyShift.eightCue1 : momentaryKeyShift.eightCue2)
                                ledType: LedType.Simple
                                buttonsModel: ListModel {
                                        ListElement { note: 11 }
                                        ListElement { note: 12 }
                                        ListElement { note: 14 }
                                        ListElement { note: 13 }
                                }
                        }""",
    txt,
    count=0
)
txt, n6 = re.subn(r'ActionPads\s*\{[\s\S]*?\}', new_action_pads, txt, count=0)

assert n6 >= 1, f"Expected ActionPads replacement, got {n6}"

fx_end_block = '''
\tRepeater {
\t\tmodel: fxConfig.channelNames
\t\tValueCCAssignment {
\t\t\tchannel: globalConfig.midiChannel; cc: 5; enabled: globalConfig.shift || browseMenuGuard.beatFxLocked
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
\t\t\tid: activateEoTimer; interval: 55; repeat: false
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
\t\tfunction triggerEchoOut(chNum, on, fxId) { var targetFx = fxId ? fxId : eoNames.kEchoOut;
\t\t\tvar ch1 = fxConfig.channel["Channel1"], ch2 = fxConfig.channel["Channel2"];
\t\t\tif (on) {
\t\t\t\trestoreFxTimer.stop();\n\t\t\t\tif (ch1 && ch1.pActive && ch1.pActive.translator) ch1.pActive.translator.state = false;\n\t\t\t\tif (ch2 && ch2.pActive && ch2.pActive.translator) ch2.pActive.translator.state = false;
\t\t\t\tif (activeChannel === 0) savedFx = ch1.fxType;
\t\t\t\tactiveChannel = chNum;
\t\t\t\tif (ch1 && ch1.pFxType && ch1.pFxType.translator) ch1.pFxType.translator.string = targetFx;
\t\t\t\tif (ch2 && ch2.pFxType && ch2.pFxType.translator) ch2.pFxType.translator.string = targetFx;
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

txt = txt.replace(old_line, new_line, 1)
txt = txt.replace("Load {\n\t\t\t\tnote: model.loadNote\n\t\t\t}", "Load {\n\t\t\t\tnote: model.loadNote\n\t\t\t\tenabled: !globalConfig.shift\n\t\t\t}", 1)
txt = re.sub(r'BrowseEncoder\s*\{[^}]*\}', 'BrowseEncoder {\n\t\tpushNote: -1\n\t\tturnCC: 5\n\t}', txt, count=1)
txt = re.sub(r'View\s*\{[^}]*\}', 'View {\n\t\tnote: 16\n\t\tshiftAction: Action.None\n\t\tdoubleAction: Action.None\n\t}', txt, count=1)
txt = re.sub(r'shiftAction:\s*Action\.SwitchMainViewLayout', 'shiftAction: Action.None', txt, count=1)
txt = txt.replace(
    'readonly property bool bendMode: deckConfig.inDJMode && !deckConfig.padsModeIsAutoLoop',
    'readonly property bool bendMode: deckConfig.inDJMode && !deckConfig.padsModeIsAutoLoop && !customPadBankTracker.cueBank2Active',
    1
).replace(
    'enabled: pitchButtons.jumpMode && globalConfig.shift',
    'enabled: (pitchButtons.jumpMode && globalConfig.shift) || customPadBankTracker.cueBank2Active',
    1
)
txt = re.sub(r'turnCC:\s*5', 'turnCC: 5\n\t\tenabled: !globalConfig.shift && !browseMenuGuard.beatFxLocked', txt, count=1)
txt = txt.rstrip()[:-1] + '''

    Item {
            id: browseMenuGuard
            property bool allowLoadMenu: false
            property bool beatFxLocked: false
            property double lastNote6PressMs: 0
            readonly property var pLoadMenu: Planck.getProperty("/GUI/ShowLoadToDeckMenu")
            readonly property var pBrowseView: Planck.getProperty("/GUI/ShowBrowseView")
            Connections {
                    target: browseMenuGuard.pLoadMenu ? browseMenuGuard.pLoadMenu.translator : null
                    onStateChanged: {
                            if (!browseMenuGuard.allowLoadMenu && browseMenuGuard.pLoadMenu.translator.state) {
                                    browseMenuGuard.pLoadMenu.translator.state = false;
                            }
                    }
            }
            function handleNote6(p, e) {
                    if (!e) return;
                    var pTouchFx = Planck.getProperty("/GUI/TouchFxViewEnabled");
                    var pTouchLatch = Planck.getProperty("/GUI/TouchFxViewLatched");
                    var pBrowseView = Planck.getProperty("/GUI/ShowBrowseView");
                    var isOpen = (pTouchFx && pTouchFx.translator && pTouchFx.translator.state);
                    var inBrowser = (pBrowseView && pBrowseView.translator && pBrowseView.translator.state);
                    if (p) {
                            var now = Date.now();
                            if (now - lastNote6PressMs < 35) return;
                            lastNote6PressMs = now;
                            allowLoadMenu = false;
                            holdBrowse5sTimer.restart();
                            if (globalConfig.shift) {
                                    beatFxLocked = !beatFxLocked;
                                    return;
                            }
                            if (beatFxLocked) {
                                    beatFxLocked = false;
                                    return;
                            }
                            if (isOpen || !inBrowser) {
                                    var nextState = !isOpen;
                                    if (pTouchFx && pTouchFx.translator) pTouchFx.translator.state = nextState;
                                    if (pTouchLatch && pTouchLatch.translator) pTouchLatch.translator.state = false;
                            }
                    } else {
                            holdBrowse5sTimer.stop();
                    }
            }
    }

	Timer {
		id: holdBrowse5sTimer; interval: 5000; repeat: false
		onTriggered: {
			browseMenuGuard.allowLoadMenu = true;
			if (browseMenuGuard.pLoadMenu && browseMenuGuard.pLoadMenu.translator) {
				browseMenuGuard.pLoadMenu.translator.state = true;
			}
		}
	}

	ValueNoteAssignment {
		channel: 0; note: 6
		output: QtObject { function setValue(c, p, e) { browseMenuGuard.handleNote6(p, e); } }
	}

	ValueNoteAssignment {
		channel: globalConfig.midiChannel; note: 6
		output: QtObject { function setValue(c, p, e) { browseMenuGuard.handleNote6(p, e); } }
	}

	Item {
		id: prepareAreaGuard
		readonly property var pAddPrep: Planck.getProperty("/Client/Librarian/AddToPrepareArea")
		Connections {
			target: prepareAreaGuard.pAddPrep ? prepareAreaGuard.pAddPrep.translator : null
			onStateChanged: {
				if (globalConfig.shift && prepareAreaGuard.pAddPrep.translator.state) {
					prepareAreaGuard.pAddPrep.translator.state = false;
				}
			}
		}
	}

        property int load1TapCount: 0
        property int load2TapCount: 0
        property bool load1Held5sTriggered: false
        property bool load2Held5sTriggered: false

        Timer {
                id: holdLoad1_5sTimer
                interval: 5000
                repeat: false
                onTriggered: {
                        if (globalConfig.shift) {
                                load1Held5sTriggered = true;
                                load1TapTimer.stop();
                                load1TapCount = 0;
                                momentaryKeyShift.eightCue1 = !momentaryKeyShift.eightCue1;
                        }
                }
        }

        Timer {
                id: holdLoad2_5sTimer
                interval: 5000
                repeat: false
                onTriggered: {
                        if (globalConfig.shift) {
                                load2Held5sTriggered = true;
                                load2TapTimer.stop();
                                load2TapCount = 0;
                                momentaryKeyShift.eightCue2 = !momentaryKeyShift.eightCue2;
                        }
                }
        }

        Timer {
                id: load1TapTimer
                interval: 260
                repeat: false
                onTriggered: {
                        if (load1TapCount === 1 && globalConfig.shift && !load1Held5sTriggered) {
                                momentaryKeyShift.eqModeOverride1 = 1;
                                momentaryKeyShift.eqModeOverride2 = 1;
                        }
                        load1TapCount = 0;
                }
        }

        Timer {
                id: load2TapTimer
                interval: 260
                repeat: false
                onTriggered: {
                        if (load2TapCount === 1 && globalConfig.shift && !load2Held5sTriggered) {
                                momentaryKeyShift.eqModeOverride1 = 2;
                                momentaryKeyShift.eqModeOverride2 = 2;
                        }
                        load2TapCount = 0;
                }
        }

        ValueNoteAssignment {
                channel: globalConfig.midiChannel
                note: 1
                enabled: globalConfig.shift
                output: QtObject {
                        function setValue(c, p, e) {
                                if (prepareAreaGuard.pAddPrep && prepareAreaGuard.pAddPrep.translator) prepareAreaGuard.pAddPrep.translator.state = false;
                                if (!e) return;
                                if (p) {
                                        load1Held5sTriggered = false;
                                        holdLoad1_5sTimer.restart();
                                        load1TapCount += 1;
                                        if (load1TapCount >= 2) {
                                                load1TapTimer.stop();
                                                load1TapCount = 0;
                                                momentaryKeyShift.toggleDeckEq(1);
                                        } else {
                                                load1TapTimer.restart();
                                        }
                                } else {
                                        holdLoad1_5sTimer.stop();
                                }
                        }
                }
        }

        ValueNoteAssignment {
                channel: globalConfig.midiChannel
                note: 2
                enabled: globalConfig.shift
                output: QtObject {
                        function setValue(c, p, e) {
                                if (prepareAreaGuard.pAddPrep && prepareAreaGuard.pAddPrep.translator) prepareAreaGuard.pAddPrep.translator.state = false;
                                if (!e) return;
                                if (p) {
                                        load2Held5sTriggered = false;
                                        holdLoad2_5sTimer.restart();
                                        load2TapCount += 1;
                                        if (load2TapCount >= 2) {
                                                load2TapTimer.stop();
                                                load2TapCount = 0;
                                                momentaryKeyShift.toggleDeckEq(2);
                                        } else {
                                                load2TapTimer.restart();
                                        }
                                } else {
                                        holdLoad2_5sTimer.stop();
                                }
                        }
                }
        }

        Item {
                id: momentaryKeyShift
                property bool eightCue1: false
                property bool eightCue2: false
                property bool shifted1: false
                property bool shifted2: false
                property bool deck1Stems: false
                property bool deck2Stems: false
                property int eqModeOverride1: 0
                property int eqModeOverride2: 0
                readonly property bool shiftHeld: globalConfig.shift
                function toggleDeckEq(deckNum) {
                        if (deckNum === 1) {
                                var cur1 = (eqModeOverride1 === 1 ? false : (eqModeOverride1 === 2 ? true : deck1Stems));
                                eqModeOverride1 = cur1 ? 1 : 2;
                        } else {
                                var cur2 = (eqModeOverride2 === 1 ? false : (eqModeOverride2 === 2 ? true : deck2Stems));
                                eqModeOverride2 = cur2 ? 1 : 2;
                        }
                }
		function pulse(path) {
			var prop = Planck.getProperty(path);
			if (prop && prop.translator) {
				prop.translator.state = false;
				prop.translator.state = true;
				prop.translator.state = false;
			}
		}
		function setBar(deckNum, show) {
			var bar = Planck.getProperty("/GUI/ShowKeyChangeBar" + deckNum);
			if (bar && bar.translator) bar.translator.state = show;
		}
		onShiftHeldChanged: {
			if (!shiftHeld) {
				if (shifted1) {
					pulse("/Engine/Deck1/Track/KeyReset");
					setBar(1, false);
					shifted1 = false;
				}
				if (shifted2) {
					pulse("/Engine/Deck2/Track/KeyReset");
					setBar(2, false);
					shifted2 = false;
				}
			}
		}
		function step(deckNum, delta) {
			setBar(deckNum, true);
			pulse("/Engine/Deck" + deckNum + "/Track/" + (delta > 0 ? "IncrementKey" : "DecrementKey"));
			if (deckNum === 1) shifted1 = true;
			else shifted2 = true;
		}
	}
}
'''

txt = txt.replace("if (enabled && pressed)", "if (pressed)")
pathlib.Path(sys.argv[2]).write_text(txt)
print("VERIFIED: Full v1.3.0 Gold QML (Stems EQ + Instant Echo Out + Momentary Key Shift + Auto-Loop Stems Pads) written!")
