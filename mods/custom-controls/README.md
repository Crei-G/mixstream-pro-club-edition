> **Library Safety Tip:** If upgrading from an older Engine OS (2.x/3.x), copy your `Engine Library` folder from your USB/SD drive to your computer first so you can restore your database anytime if you ever downgrade.

# Mixstream Pro – Club Edition Mod v1.3.0 Gold (Engine OS 5.0.4)

An advanced `custom-controls` extension created by **Crei-G**, built on top of [thykka/fixstream](https://github.com) for the **Numark Mixstream Pro (NH08)**.

---

## Unlocked & Custom Features

* **20 Main FX (Single-Handed Direct Cycle):** Press the 4 FX buttons (`Echo`, `Flanger`, `Delay`, `Phaser`) repeatedly *without* holding `SHIFT` to cycle directly through all 20 Engine OS Main FX.
* **Momentary Key Shift with Auto-Reset (`Hold SHIFT + FX 1–4`):**
  * **Deck 1 (Left Column):** `SHIFT + ECHO` = Key `+1` semitone | `SHIFT + DELAY` = Key `-1` semitone
  * **Deck 2 (Right Column):** `SHIFT + FLANGER` = Key `+1` semitone | `SHIFT + PHASER` = Key `-1` semitone
  * **Auto-Reset on Release:** Releasing `SHIFT` automatically resets the shifted deck back to its original key (`0`).
* **Instant Echo Out (`SHIFT + FX Paddle`):** Pull either FX paddle while holding `SHIFT` (Left = Deck 1, Right = Deck 2) to immediately engage Echo Out with full DSP re-trigger, automatically restoring your previously selected FX upon release.
* **All 10 Touch FX Unlocked (`hasLimitedTouchFx = 0` Binary Patch) & 1-Press Access:**
  * Unlocks the full 10-effect Denon-style Touch FX suite on the touchscreen.
  * **Quick Toggle (`1× Browse Press` in Performance View / `SHIFT + Browse Press` anywhere):** Opens and closes Touch FX instantly without menu flicker or auto-latch.
  * **Load Menu (`5s Hold Browse`):** Holding the Browse encoder for 5 seconds opens the `ShowLoadToDeckMenu`.
* **FX Beat Division without Tracklist Scroll (`Hold SHIFT + Browse Encoder`):** Adjust effect beat divisions (`1/32` to `4`) via the browse knob while tracklist scrolling is cleanly locked.
* **Full Stems EQ & Dedicated Direct EQ Mode Buttons (`Hold SHIFT + LOAD 1 / LOAD 2`):**
  * **Full Stems Mode (`SHIFT + 1× CUE`):** Latches the 3 channel EQ knobs into `StemsLevelMode` (`HIGH` = Vocals, `MID` = Melody + Bass, `LOW` = Drums) with native C++ soft-takeover while keeping `FILTER` independent.
  * **`Hold SHIFT + LOAD 1`:** Forces **Normal 3-Band EQ** in *all* pad modes (including Full Stems Mode) without unloading tracks or triggering Prepare.
  * **`Hold SHIFT + LOAD 2`:** Forces **Stems EQ Mode** in *all* pad modes without unloading tracks or triggering Prepare.
* **Dedicated Beat Jump Pad Bank (`Hold SHIFT + 2× CUE`):**
  * Turns the secondary Cue bank into a Beat Jump bank with **solid LEDs** on Pads 1–2 (`-1×` / `+1×`), **450 ms blinking LEDs** on Pads 3–4 (`-4×` / `+4×`), **Pitch Bend `[-]` / `[+]`** jump-size selection, and an automatic **`00:00` zero-clamp guard** against jumping into negative timestamps.
* **Instant 4-Stem Pad Mutes in Auto-Loop Mode (`Hold SHIFT + Pads 1–4`):** Mute/unmute individual stems (`Pad 1` = Vocals, `Pad 2` = Melody, `Pad 3` = Bass, `Pad 4` = Drums) directly in Auto Loop mode without leaving Beat Jump / Auto Loop.
* **Direct Hot Cues in Stems Mode (`Hold SHIFT + Pads 1–4`):** Trigger or set Hot Cues 1–4 directly from Stems mode (`SHIFT + 1× CUE`).
* **Slip Mode & 4-Way Custom Reverse-Slip:**
  * **`SCRATCH` button:** Native Slip Mode (Jogwheel Scratch)
  * **`Lighting` button:** Deck 1 Reverse (`SCRATCH + Lighting` = Reverse-Slip | `SHIFT + Lighting` = SoundSwitch view)
  * **`Gear / Settings` button:** Deck 2 Reverse (`SCRATCH + Gear` = Reverse-Slip | `SHIFT + Gear` = Control Center)
* **No Update Pop-up:** Permanently suppresses the `FirmwareUpdateAvailable` prompt when connected to Wi-Fi.
* **Custom Club Edition Boot Splash (`1280×800`):** Combines thykka's original boot artwork with a semi-transparent Club Edition v1.3.0 hardware shortcut cheat-sheet.

---

## Technical Notes & Hardware Findings

* **Why 4-Deck Mode Is Not Enabled (Tested & Confirmed Hardware/Backend Limit):** Unlocking `hasLayers` (`[r4, #0xdb]`), `deckCountSetting` (2 / 4 Decks), and `ShowLayerB` (Deck 3/4) shows the UI options, but switching to Deck 3/4 triggers a C++ segmentation fault because the compiled NH08 audio backend only initializes audio buffers and mixer channels for **2 decks**.
* **Emergency Recovery Tip (PC Update Mode):** Power off the unit completely, hold **`CUE` + `SAVED LOOP` + `AUTO LOOP`** simultaneously, and power it back on.

---

## Credits

* **Custom-controls extension (`v1.3.0 Gold`), QML logic, all 10 Touch FX binary unlock (`hasLimitedTouchFx = 0`), Beat Jump Pad Bank, Direct EQ Mode Buttons, Momentary Key Shift, Instant Echo Out, Reverse-Slip code, update pop-up suppression & Club Edition boot splash** by **Crei-G**
* Built on top of the [fixstream](https://github.com) patching framework by **thykka**.
