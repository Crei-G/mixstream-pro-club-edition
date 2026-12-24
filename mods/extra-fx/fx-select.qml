// fixstream extra FX (5.x): direct multi-press cycling per FX button (no SHIFT needed!)
        Item {
                id: fxButtons
                objectName: "fixstream FX Select"

                readonly property string selected: fxConfig.channel[fxConfig.channelNames[0]].fxType

                function select(fx) {
                        for (const name of fxConfig.channelNames) {
                                fxConfig.channel[name].pFxType.translator.string = fx
                        }
                }

                EffectNames {
                        id: names
                }

                Repeater {
                        Component.onCompleted: model = [
                                { note: 0, fx: names.kEcho, extra: [names.kHoldEcho, names.kPingPong, names.kReverseReverb, names.kEchoOut] },
                                { note: 1, fx: names.kFlanger, extra: [names.kCrush, names.kRecycler, names.kRiser, names.kFlexGate] },
                                { note: 2, fx: names.kDelay, extra: [names.kReverb, names.kSwellVerb, names.kReverbRise, names.kReverbDrop] },
                                { note: 3, fx: names.kPhaser, extra: [names.kBrake, names.kBackspin, names.kScaleDown, names.kStutterOut] }
                        ]

                        Item {
                                id: fxButton
                                readonly property int note: modelData.note
                                readonly property string fx: modelData.fx
                                readonly property var extra: modelData.extra
                                readonly property bool owns: fxButtons.selected === fxButton.fx || fxButton.extra.indexOf(fxButtons.selected) !== -1

                                function nextEffect() {
                                        const all = [fxButton.fx].concat(fxButton.extra)
                                        const idx = all.indexOf(fxButtons.selected)
                                        return idx === -1 ? fxButton.fx : all[(idx + 1) % all.length]
                                }

                                ValueNoteAssignment {
                                        objectName: "FX %1".arg(fxButton.fx)
                                        channel: fxConfig.midiChannel
                                        note: fxButton.note
                                        output: QtObject {
                                                function setValue(channel, pressed, enabled) {
                                                        if (enabled && pressed) {
                                                                fxButtons.select(fxButton.nextEffect())
                                                        }
                                                }
                                        }
                                }

                                OutputAssignment {
                                        objectName: "FX %1 LED".arg(fxButton.fx)
                                        properties: { "ledValue": "" }

                                        readonly property bool bright: fxButton.owns && (globalConfig.flashStateFast || !fxConfig.anyFxActive)
                                        readonly property int ledValue: fxConfig.fxEnabled ? (bright ? 127 : 1) : 0

                                        function send() {
                                                device.sendSimpleColor(fxConfig.midiChannel, fxButton.note, ledValue)
                                        }

                                        Component.onCompleted: send()
                                }
                        }
                }
        }
