> **Recommended Performance Mode on EngineX OS 5.4.0.6:** Set Performance Mode to **`Minimal`** (or `Club`). Do **not** use `Ultra`, as `Ultra` disables EngineX's QML hooks needed for the `SHIFT + 2x CUE` Beat Jump pad bank.

# Club Edition for EngineX OS 5.4.0.6 / 5.4.0.6

Ports all custom performance controls by **Crei-G** (built on `thykka/fixstream` QML tools) onto **EngineX OS 5.4.0.6 / 5.4.0.6**, while keeping the original EngineX OS boot splash intact.

## Supported Devices
Download the official **EngineX OS 5.4.0.6 / 5.4.0.6** base update `.img` matching your hardware:
* **Mixstream Pro (`NH08`):** `MIXSTREAMPRO-5.4.0.5-EngineX-OS-Numark-Mixstream-Pro-NH08-Update.img` *(Tested & Verified)*
* **Mixstream Pro Go (`NH08S`):** `MIXSTREAMPROGO-5.4.0.5-EngineX-OS-Numark-Mixstream-Pro-Go-NH08S-Update.img` *(Community Beta — Untested)*
* **Mixstream Pro+ (`NH10`):** `MIXSTREAMPROPLUS-5.4.0.5-EngineX-OS-Numark-Mixstream-Pro-Plus-NH10-Update.img` *(Community Beta — Untested)*

## Step-by-Step Build & Installation Guide

### 1. Requirements (Linux / WSL)
Make sure Python 3, `xz-utils`, and `e2fsprogs` (`debugfs`, `e2fsck`) are installed:
```bash
sudo apt update && sudo apt install -y python3 xz-utils e2fsprogs
```

### 2. Build the Patched Image
Clone this repository, enter the folder, and run the builder with your downloaded EngineX `.img`:
```bash
git clone https://github.com
cd mixstream-pro-club-edition
python3 enginex-5.4.0.6/build_enginex.py /path/to/EngineX-OS-Update.img
```
The patched file is saved to `out/` with the proper device name (for example `out/MIXSTREAMPRO-<version>-ClubEdition-Update.img`).

### 3. Install on Your Mixstream Unit
1. Back up your Engine Library folder from your USB drive or SD card first.
2. Copy the generated `.img` file to the root directory of a FAT32 or exFAT USB stick or SD card.
3. Plug it into your Mixstream unit, open **Settings → About / Update**, and select **Reboot into Update Mode** (then choose USB or SD).

## Emergency Recovery
To restore stock firmware at any time, power off the unit completely, hold **CUE + SAVED LOOP + AUTO LOOP** simultaneously, and power it back on to enter PC Update Mode.
