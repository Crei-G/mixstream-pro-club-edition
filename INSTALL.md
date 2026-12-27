📖 **[Step-by-Step Build & Install Guide (Linux & Windows WSL)](INSTALL.md)**
# Build & Installation Guide (Linux & Windows WSL)

> **Compatibility Notice:** This mod is built exclusively for the **Numark Mixstream Pro (Gen 1 / `NH08`)** running **Engine OS 5.0.4**. It does **not** support the Mixstream Pro+ or Mixstream Pro Go.
>
> **No Pre-Built Firmware Hosted:** This repository contains only open-source patch scripts. You patch your own official Engine OS 5.0.4 update image locally in just a few minutes.

---

## Step 1: Back Up Your Engine Library

Before performing any firmware update or downgrade, copy the **`Engine Library`** folder from your USB stick or SD card to your computer so you can restore your database at any time.

---

## Step 2: Download the Official Stock Firmware (`5.0.4`)

1. Go to the official Engine DJ website (**Downloads → Previous Versions → Engine OS 5.0.4**).
2. Download the official stock update file for the Mixstream Pro (Gen 1):
   * **`MIXSTREAMPRO-5.0.4-Update.img`**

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
sudo apt update && sudo apt install -y git python3 p7zip-full cpio gzip squashfs-tools gcc make
```

---

## Step 4: Clone This Repository & Add the Stock `.img` File

1. Clone this repository and enter the directory:
   ```bash
 git clone https://github.com/Crei-G/mixstream-pro-club-edition.git
   cd mixstream-pro-club-edition
   ```
2. Copy **`MIXSTREAMPRO-5.0.4-Update.img`** into the `mixstream-pro-club-edition` folder:
   * **Windows WSL Tip:** Open Windows File Explorer, type **`\\wsl$`** into the address bar, navigate to **`Ubuntu` → `home` → `<your-username>` → `mixstream-pro-club-edition`**, and drag & drop **`MIXSTREAMPRO-5.0.4-Update.img`** directly into the folder.

---

## Step 5: Build the Patched Firmware Image

Run the build script inside your terminal:
```bash
chmod +x patch.sh mods/*/apply.sh tools/*.sh
sudo ./patch.sh MIXSTREAMPRO-5.0.4-Update.img
```
Once finished (usually 1–2 minutes), the newly patched `.img` file will appear right inside the same directory.

---

## Step 6: Flash to Your Mixstream Pro via USB Stick

1. Copy the newly generated patched `.img` file to the **root directory** of a **FAT32** or **exFAT** formatted USB drive.
2. Power on your **Numark Mixstream Pro (Gen 1)**.
3. Swipe down from the top of the touchscreen to open **Control Center → Settings → About / Update → Firmware Update → Reboot**.
4. Insert the USB drive when prompted and wait until the progress bar finishes and the unit reboots into the **Club Edition** startup screen.

---

## How to Revert to Stock / Emergency Recovery

### Return to Official Stock Engine OS 5.0.4:
* Copy the **unmodded** official **`MIXSTREAMPRO-5.0.4-Update.img`** onto a FAT32/exFAT USB stick and run a standard firmware update via **Control Center → Settings → About / Update → Firmware Update**.

### Emergency Hardware Recovery Mode (PC Update Mode):
* If you ever need to force the unit into PC Update Mode during startup:
  1. Power off the Mixstream Pro completely.
  2. Hold down all three Pad Mode buttons **`CUE` + `SAVED LOOP` + `AUTO LOOP`** simultaneously.
  3. Power the unit back on while holding those three buttons.
