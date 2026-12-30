# Build & Installation Guide (Linux & Windows WSL)

> **Compatibility Notice:** Built for **Engine OS 5.0.4** on the **Numark Mixstream Pro (`NH08` — Verified & Ready)**, as well as **Mixstream Pro+ (`NH10`)** and **Mixstream Pro Go (`NH08S`)** *(Community Beta — requires a one-time PC bootloader unlock first)*.
>
> **No Pre-Built Firmware Hosted:** This repository contains only open-source patch scripts. You patch your own official Engine OS 5.0.4 update image locally in just a few minutes.

---

## Step 1: Back Up Your Engine Library

Before performing any firmware update or downgrade, copy the **`Engine Library`** folder from your USB stick or SD card to your computer so you can restore your database at any time.

---

## Step 2: Download the Official Stock Firmware (`5.0.4`)

1. Go to the official Engine DJ website (**Downloads → Previous Versions → Engine OS 5.0.4**).
2. Download the official stock update file matching your hardware:
   * **Mixstream Pro (`NH08`):** `MIXSTREAMPRO-5.0.4-Update.img`
   * **Mixstream Pro+ (`NH10`):** `MIXSTREAMPROPLUS-5.0.4-Update.img` *(Community Beta)*
   * **Mixstream Pro Go (`NH08S`):** `MIXSTREAMPROGO-5.0.4-Update.img` *(Community Beta)*

---

## Step 3: Set Up Ubuntu / Linux (or Windows WSL2)

### On Windows (via WSL2):
1. Open the Start Menu, search for **PowerShell**, right-click it, and select **Run as Administrator**.
2. Run:

```powershell
wsl --install -d Ubuntu
```

3. Restart your PC. When the Ubuntu terminal opens automatically, choose a username and password.

### Install Required Build Dependencies (Ubuntu / Debian):
Run the following command inside your Linux / Ubuntu WSL terminal:

```bash
sudo apt update && sudo apt install -y git python3 xz-utils e2fsprogs ffmpeg
```

---

## Step 4: Clone This Repository & Add the Stock `.img` File

1. Clone this repository and enter the directory:

```bash
git clone https://github.com/Crei-G/mixstream-pro-club-edition.git
cd mixstream-pro-club-edition
```

2. Copy your downloaded `5.0.4` `.img` file into the `mixstream-pro-club-edition` folder:
   * **Windows WSL Tip:** Open Windows File Explorer, type **`\\wsl$`** into the address bar, navigate to **`Ubuntu` → `home` → `<your-username>` → `mixstream-pro-club-edition`**, and drag & drop the `.img` file directly into the folder.

---

## Step 5: Build the Patched Firmware Image

Run the build script inside your terminal (it automatically detects `NH08`, `NH10`, or `NH08S`):

```bash
chmod +x patch.sh mods/*/apply.sh
./patch.sh MIXSTREAMPRO-5.0.4-Update.img
```

Once finished (usually 1–2 minutes), the newly patched `.img` file will appear inside `out/`.

---

## Step 6: Flash to Your Mixstream Unit via USB Stick or SD Card

1. Copy the newly generated patched `.img` file from `out/` to the **root directory** of a **FAT32** or **exFAT** formatted USB drive or SD card.
2. Power on your **Numark Mixstream** unit with the USB drive or SD card inserted.
3. Swipe down from the top of the touchscreen to open **Control Center → Settings → About / Update → Firmware Update → Reboot**.
4. Once the unit boots into the **Update Mode** screen (which defaults to PC mode), tap **Options** on the touchscreen so it installs from your **USB / SD** drive, and wait until the progress bar finishes and the unit reboots into the **Club Edition** startup screen.

---

## Mixstream Pro+ (`NH10`) & Mixstream Pro Go (`NH08S`) — One-Time Bootloader Unlock

- Unlike the original **Mixstream Pro (`NH08`)** (which accepts custom `.img` files directly via USB stick out of the box), the **Mixstream Pro+** and **Mixstream Pro Go** verify firmware signatures in their stock bootloader.
- Before installing `MIXSTREAMPROPLUS-5.0.4-Update.img` or `MIXSTREAMPROGO-5.0.4-Update.img` via USB stick, perform the one-time PC bootloader unlock using the official step-by-step guide on **[EngineX DJ (enginexdj.com)](https://enginexdj.com)** (if you have already unlocked your bootloader for EngineX OS, you can skip this step and install the `5.0.4` `.img` directly via USB stick).

---

## How to Revert to Stock / Emergency Recovery

### Return to Official Stock Engine OS 5.0.4:
1. Copy the **unmodded** official `5.0.4` `.img` onto a **FAT32** or **exFAT** USB stick or SD card and insert it into the unit.
2. Reboot into **Firmware Update** mode (**Control Center → Settings → About / Update → Firmware Update → Reboot**).
3. On the **Update Mode** screen, tap **Options** to flash the stock `.img` from your **USB / SD** drive *(Note: tapping **Demo** on the Update Mode screen simply exits Update Mode and boots back into your current system without flashing)*.

### Emergency Hardware Recovery Mode (Update Mode):
* If you ever need to force the unit into Update Mode during startup:
  1. Power off the unit completely.
  2. Hold down all three Pad Mode buttons **`CUE` + `SAVED LOOP` + `AUTO LOOP`** simultaneously.
  3. Power the unit back on while holding those three buttons (then tap **Options** on screen to flash from USB/SD, or **Demo** to exit back to normal boot).

## Mixstream Pro+ (`NH10`) & Mixstream Pro Go (`NH08S`) — One-Time Bootloader Unlock

- Unlike the original **Mixstream Pro (`NH08`)** (which accepts custom `.img` files directly via USB stick out of the box), the **Mixstream Pro+** and **Mixstream Pro Go** verify firmware signatures in their stock bootloader.
- Before installing `MIXSTREAMPROPLUS-5.0.4-Update.img` or `MIXSTREAMPROGO-5.0.4-Update.img` via USB stick, perform the one-time PC bootloader unlock using the official step-by-step guide on **[EngineX DJ (enginexdj.com)](https://enginexdj.com)** (if you have already unlocked your bootloader for EngineX OS, you can skip this step and install the `5.0.4` `.img` directly via USB stick).
- **Warranty Notice:** Unlocking the bootloader and installing unofficial firmware is done **at your own risk** and may void your manufacturer warranty with inMusic / Numark.
