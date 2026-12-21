> **Library Safety Tip:** If upgrading from an older Engine OS (2.x/3.x), copy your `Engine Library` folder from your USB/SD drive to your computer first so you can restore your database anytime if you ever downgrade.

# Mixstream Pro – Club Edition Mod v1.2.0 Gold (Engine OS 5.0.4)

An advanced custom-controls extension created by **Crei-G**, built on top of **[thykka/fixstream](https://github.com)** for the **Numark Mixstream Pro (NH08)**.

![Mixstream Pro Club Edition Bootscreen](mods/boot-splash/splash.png)

## Quick Installation
1. Clone **[thykka/fixstream](https://github.com)** in WSL / Linux and place your official `MIXSTREAMPRO-5.0.4-Update.img` inside the `fixstream` directory.
2. Copy the `mods/` folder from this repository into `fixstream/` (merging with the existing `mods/` directory).
3. Run `bash patch.sh MIXSTREAMPRO-5.0.4-Update.img` to build your patched firmware image.
4. Copy `out/MIXSTREAMPRO-5.0.4-Update.img` onto the root of a FAT32/exFAT USB drive or SD card and update from the unit.

## Unlocked & Custom Features
* **Smart Full-Stems Mode & Stepless 4-Stem EQs (`SHIFT + CUE` Latch or `Hold SHIFT + 3 EQ Knobs`):**
  * **Standard Pad Modes (`CUE`, `AUTO LOOP`, `ROLL`):** Hold `SHIFT` while turning the 3 channel EQ knobs to smoothly adjust individual stem levels (`HIGH` = Vocals, `MID` = Melody + Bass, `LOW` = Drums) with native soft-takeover; release `SHIFT` to return to standard 3-band EQs while keeping your stem levels intact.
  * **Full-Stems Mode (`SHIFT + CUE`):** Switching a deck into **Stems Pad Mode** automatically latches that deck's 3 EQ knobs into **full-time stepless 4-Stem EQs** (no need to hold `SHIFT`), while holding `SHIFT` temporarily restores standard 3-band EQs.
* **20 Main FX (Single-Handed Direct Cycle):** Press the 4 FX buttons (`Echo`, `Flanger`, `Delay`, `Phaser`) repeatedly *without* holding `SHIFT` to cycle through all 20 Engine OS Main FX.
* **Momentary Key Shift with Auto-Reset (`Hold SHIFT + FX 1–4`):**
  * **Deck 1 (Left Column):** `SHIFT + ECHO` = Key +1 semitone | `SHIFT + DELAY` = Key -1 semitone
  * **Deck 2 (Right Column):** `SHIFT + FLANGER` = Key +1 semitone | `SHIFT + PHASER` = Key -1 semitone
  * **Auto-Reset on Release:** Releasing `SHIFT` automatically resets the shifted deck back to its original key (`0`).
* **Instant Echo Out (`SHIFT + FX Paddle`):** Pull either FX paddle while holding `SHIFT` (Left = Deck 1, Right = Deck 2) to immediately engage `Echo Out` with full DSP re-trigger, automatically restoring your previously selected FX upon release.
* **All 10 Touch FX Unlocked (`hasLimitedTouchFx = 0` Binary Patch):** Unlocks the full 10-effect Denon-style Touch FX suite on the touchscreen (left locked in the base `extra-fx` module).
* **Instant 4-Stem Pad Mutes in Auto-Loop Mode (`Hold SHIFT + Pads 1–4`):** While in `Auto Loop` pad mode, hold `SHIFT` and press Pads 1–4 to instantly mute/unmute individual stems (`Pad 1` = Vocals, `Pad 2` = Melody, `Pad 3` = Bass, `Pad 4` = Drums) without leaving Auto-Loop/Beat-Jump mode (leaving `SHIFT + Pads` in `Cue` mode untouched for deleting Hot Cues).
* **Direct Hot Cues in Stems Mode (`Hold SHIFT + Pads 1–4`):** While in `Stems` pad mode (`SHIFT + Cue`), hold `SHIFT` and press Pads 1–4 to immediately trigger or set Hot Cues 1–4 without leaving Stems mode.
* **FX Beat Division (`SHIFT + Browse Encoder`):** Adjust effect beat divisions (`1/32` to `4`) directly via the browse knob.
* **True Slip Mode & CDJ-Style 4-Way Reverse (`Lighting` = Deck 1 | `Gear / Settings` = Deck 2):**
  * `SCRATCH` button = Native Slip Mode (Jogwheel Scratch).
  * **Slip Mode OFF + `Reverse`:** Classic Reverse toggle (On/Off).
  * **Slip Mode OFF + `Hold SHIFT + Reverse`:** Momentary Reverse-Slip (temporarily engages Slip Mode + Reverse while held, snapping back on beat upon release).
  * **Slip Mode ON + `Reverse`:** Momentary CDJ-style Censor (plays in reverse while held, snaps back on beat upon release).
  * **Slip Mode ON + `SHIFT + Reverse`:** Locked Reverse-Slip (latches reverse playback with background slip tracking; press `Reverse` once to unlock and snap back on beat).
  * *(Control Center and SoundSwitch Lighting remain cleanly accessible via the touchscreen swipe-down menu).*
* **No Update Pop-up:** Permanently suppresses the `FirmwareUpdateAvailable` prompt when connected to Wi-Fi.
* **Custom Hardware-Callout Cheat-Sheet Boot Splash:** Combines thykka's original boot artwork with a semi-transparent Club Edition shortcut overlay (`1280×800`) featuring hardware icons and directional arrows pointing directly to the physical controls.

## Technical Notes & Hardware Findings
* **Stems EQ Behavior (Native Soft-Takeover):** Engine OS's C++ mixer maps the 4 stems onto the 3 channel EQ knobs (`HIGH` = Vocals, `MID` = Melody + Bass, `LOW` = Drums) via native soft-takeover and automatic neutral reset, leaving the `FILTER` knob independent.
* **Custom Reverse-Slip:** Because the Mixstream Pro has no hardware `Censor` button and Engine OS's C++ core does not track the slip playhead during reverse playback, a custom QML position/latency-compensation script was written by **Crei-G**. Due to audio-buffer timing limits, treat it as a fun creative bonus tool rather than a sample-accurate CDJ/SC6000 Censor button.
* **Why 4-Deck Mode Is Not Enabled (Tested & Confirmed Hardware/Backend Limit):** During development, we tested unlocking both the C++ `hasLayers` flag (`[r4, #0xdb]`) and the hidden UI `deckCountSetting` (`2 / 4 Decks`) and `ShowLayerB` (`Deck 3/4`) toggle on real hardware. While the UI options appear, switching to `Deck 3/4` causes an immediate Engine OS crash (`Segmentation Fault`) because the compiled `NH08` C++ audio backend only initializes audio buffers and mixer channels for **2 decks** (`Deck 1` and `Deck 2`). Thus, **2 decks** represent the true hardware/backend maximum of the Numark Mixstream Pro (Gen 1).

> **Emergency Recovery Tip (PC Update Mode):** If you ever need to force the Mixstream Pro into PC Update Mode during startup, power off the unit completely, hold down the three Pad Mode buttons **`CUE` + `SAVED LOOP` + `AUTO LOOP`** simultaneously, and power the unit back on.

## Credits
* Base firmware unpacker, audio shims, Beat Jump, base FX & Icecast streaming by **[thykka](https://github.com)**
* Club Edition custom-controls extension, QML logic, Smart Full-Stems Mode Latch, all 10 Touch FX binary unlock (`hasLimitedTouchFx = 0`), Momentary Key Shift, Instant Echo Out, 4-Way CDJ Reverse-Slip code, update pop-up suppression & Club Edition boot splash by **Crei-G**
