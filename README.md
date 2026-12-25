> **Library Safety Tip:** If upgrading from an older Engine OS (2.x/3.x), copy your `Engine Library` folder from your USB/SD drive to your computer first so you can restore your database anytime if you ever downgrade.

# Mixstream Pro – Club Edition Mod v1.3.0 Gold (Engine OS 5.0.4)

An advanced custom-controls extension created by **Crei-G**, built on top of [thykka/fixstream](https://github.com) for the **Numark Mixstream Pro (NH08)**.

## Unlocked & Custom Features
* **20 Main FX (Single-Handed Direct Cycle):** Press the 4 FX buttons (`Echo`, `Flanger`, `Delay`, `Phaser`) repeatedly *without* holding `SHIFT` to cycle through all 20 Engine OS Main FX.
* **Momentary Key Shift with Auto-Reset (`Hold SHIFT + FX 1–4`):**
  * **Deck 1 (Left Column):** `SHIFT + ECHO` = Key +1 semitone | `SHIFT + DELAY` = Key -1 semitone
  * **Deck 2 (Right Column):** `SHIFT + FLANGER` = Key +1 semitone | `SHIFT + PHASER` = Key -1 semitone
  * **Auto-Reset on Release:** Releasing `SHIFT` automatically resets the shifted deck back to its original key (`0`).
* **Instant Echo Out (`SHIFT + FX Paddle`):** Pull either FX paddle while holding `SHIFT` (Left = Deck 1, Right = Deck 2) to immediately engage `Echo Out` with full DSP re-trigger, automatically restoring your previously selected FX upon release.
* **All 10 Touch FX Unlocked (`hasLimitedTouchFx = 0` Binary Patch by Crei-G):** Unlocks the full 10-effect Denon-style Touch FX suite on the touchscreen (explicitly left locked in thykka's base `extra-fx` module).
* **Stepless 4-Stem EQ Mixing (`Hold SHIFT + 3 EQ Knobs`):** Holding `SHIFT` when a prepared Stems track is loaded switches the 3 channel EQ knobs into `StemsLevelMode` (`HIGH` = Vocals, `MID` = Melody + Bass, `LOW` = Drums) with native C++ soft-takeover while keeping `FILTER` available as a standard filter. Releasing `SHIFT` (or loading a regular non-Stems track) returns the knobs back to standard 3-band EQ mode.
* **Instant-Doubles 1× / 2× Tap Per-Deck EQ Switcher (`Hold SHIFT + LOAD 1 / 2`):**
  * `SHIFT + 1× LOAD 1` = Both decks Classic 3-Band EQ | `SHIFT + 1× LOAD 2` = Both decks 4-Stem EQ
  * `SHIFT + 2× LOAD 1` or `LOAD 2` (< 260 ms) = Independently toggle Deck 1 or Deck 2 EQ mode

* **Instant 4-Stem Pad Mutes in Auto-Loop Mode (`Hold SHIFT + Pads 1–4`):** While in `Auto Loop` pad mode, hold `SHIFT` and press Pads 1–4 to instantly mute/unmute individual stems (`Pad 1` = Vocals, `Pad 2` = Melody, `Pad 3` = Bass, `Pad 4` = Drums) without ever leaving Auto-Loop/Beat-Jump mode (leaving `SHIFT + Pads` in `Cue` mode completely untouched for deleting Hot Cues).
* **Direct Hot Cues in Stems Mode (`Hold SHIFT + Pads 1–4`):** While in `Stems` pad mode (`SHIFT + Cue`), hold `SHIFT` and press Pads 1–4 to immediately trigger or set Hot Cues 1–4 without leaving Stems mode.
* **FX Beat Division & One-Handed Beat-FX Browse Lock (`SHIFT + Browse` / `1× Browse`):**
  * **Momentary (`SHIFT + Browse Turn`):** Adjust effect beat divisions (`1/32` to `4`) while holding `SHIFT`.
  * **Instant Beat-FX Lock (`Hold SHIFT + 1× Browse Press`):** Immediately (`0 ms`) locks the Browse encoder into Beat-FX Division mode so you can jump rapidly across beat values single-handedly without scrolling the track list — even while **Touch FX** (`1× Browse Press`) is open on screen for simultaneous dual-FX control. Press `Browse` once (`1×`) at any time to unlock cleanly without opening Touch FX.
* **Slip Mode & 4-Way Custom Reverse-Slip (`SCRATCH`, `Lighting`, `Gear`):**
  * `SCRATCH` = Slip Mode | `Lighting` = Deck 1 Reverse (`SHIFT` or `SCRATCH + Lighting` = Reverse-Slip)
  * `Gear` = Deck 2 Reverse (`SHIFT` or `SCRATCH + Gear` = Reverse-Slip; SoundSwitch & Control Center stay in top bar)
* **No Update Pop-up:** Permanently suppresses the `FirmwareUpdateAvailable` prompt when connected to Wi-Fi.
* **Custom Hardware-Callout Cheat-Sheet Boot Splash:** Combines thykka's original boot artwork with a semi-transparent Club Edition shortcut overlay (`1280×800`) featuring hardware icons and directional arrows pointing directly to the physical controls.

## Technical Notes & Hardware Findings
* **Stems EQ Behavior (Native Soft-Takeover):** Engine OS's C++ mixer maps the 4 stems onto the 3 channel EQ knobs (`HIGH` = Vocals, `MID` = Melody + Bass, `LOW` = Drums) via native soft-takeover and automatic neutral reset, leaving the `FILTER` knob independent.
* **Custom Reverse-Slip (`Crei-G` Extra Code):** Because the Mixstream Pro has no hardware `Censor` button and Engine OS's C++ core does not track the slip playhead during reverse playback, a custom QML position/latency-compensation script was written and added as an extra creative feature by **Crei-G**. Due to audio-buffer timing limits, treat it as a fun creative bonus tool rather than a sample-accurate CDJ/SC6000 Censor button.
* **Why 4-Deck Mode Is Not Enabled (Tested & Confirmed Hardware/Backend Limit):** During development, we tested unlocking both the C++ `hasLayers` flag (`[r4, #0xdb]`) and the hidden UI `deckCountSetting` (`2 / 4 Decks`) and `ShowLayerB` (`Deck 3/4`) toggle on real hardware. While the UI options appear, switching to `Deck 3/4` causes an immediate Engine OS crash (`Segmentation Fault`) because the compiled `NH08` C++ audio backend only initializes audio buffers and mixer channels for **2 decks** (`Deck 1` and `Deck 2`). Thus, **2 decks** represent the true hardware/backend maximum of the Numark Mixstream Pro (Gen 1).

> **Emergency Recovery Tip (PC Update Mode):** If you ever need to force the Mixstream Pro into PC Update Mode during startup, power off the unit completely, hold down the three Pad Mode buttons **`CUE` + `SAVED LOOP` + `AUTO LOOP`** simultaneously, and power the unit back on.

## Credits
* Custom-controls extension, QML logic, all 10 Touch FX binary unlock (`hasLimitedTouchFx = 0`), Momentary Key Shift, Instant Echo Out, Reverse-Slip code, update pop-up suppression & Club Edition boot splash by **Crei-G**
* Built on top of the [fixstream](https://github.com) patching framework by **thykka** (including Beat Jump, 20 Main FX base, Icecast Streaming, and Custom Boot Splash).
