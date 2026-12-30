<div align="center">

![Digital Forensics Hub Banner](docs/images/banner.svg)

# Digital Forensics Hub

**A lightweight, local, zero-port PyQt6 desktop launcher that unifies 33 essential Kali & Linux digital forensics tools in a single distraction-free interface.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyQt6](https://img.shields.io/badge/GUI-PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white)](https://riverbankcomputing.com/software/pyqt/)
[![Platform](https://img.shields.io/badge/Platform-Kali%20%7C%20Debian%20%7C%20Ubuntu-557C94?style=for-the-badge&logo=kalilinux&logoColor=white)](https://www.kali.org/)
[![Tools](https://img.shields.io/badge/Tools-33%20Tools%20%2F%207%20Categories-d2843c?style=for-the-badge)](#built-in-33-tool-forensics-catalog)
[![License: MIT](https://img.shields.io/badge/License-MIT-5fd3a6?style=for-the-badge)](LICENSE)

[Features](#-features) • [Screenshots](#-interface--screenshots) • [Installation](#-quick-installation) • [Usage Guide](#-step-by-step-usage) • [Tool Catalog](#built-in-33-tool-forensics-catalog) • [Security Model](#-architecture--security-model)

</div>

---

## 🎯 Why Digital Forensics Hub?

Kali Linux and Debian-based security distributions ship dozens of powerful digital forensics utilities (The Sleuth Kit, Guymager, PhotoRec, ExifTool, Binwalk, YARA, RegRipper, and more), yet remembering exact flags, package names, and categories during an investigation slows down analysis.

**Digital Forensics Hub** solves this with a single auditable Python/PyQt6 script that:
- Automatically detects which forensic tools are **Installed** vs. **Missing** on your machine,
- Organizes **33 essential tools across 7 forensic categories** with clear descriptions,
- Provides **editable preset command templates** for every tool,
- Launches CLI tools inside an **interactive local terminal** (and GUI apps directly),
- Helps install missing packages via confirmed `sudo apt-get install` prompts.

---

## ✨ Features

| Feature | Description |
| :--- | :--- |
| **33 Curated Forensics Tools** | Disk imaging, Sleuth Kit file system analysis, file carving, metadata inspection, hashing, malware rules, and Windows/browser artifacts in one hub. |
| **Automatic Status Detection** | Scans `$PATH`, `/usr/sbin`, `/sbin`, and `/usr/local/sbin` to badge every tool as **Installed** (mint green) or **Missing** (amber). |
| **Instant Search & Filtering** | Filter live by tool name, binary name, description, category, or install status (`All` / `Installed` / `Missing`). |
| **Editable Preset Commands** | Selecting any tool populates ready-to-edit command templates so you only swap in your evidence path or device. |
| **One-Click `--help` Viewer** | Opens CLI tool documentation right in your terminal via `less`. |
| **Confirmed APT Installation** | Missing tools display an **Install** button; install status refreshes automatically when you return to the window. |
| **Dark Forensic Theme** | Low-glare dark slate (`#12171f`) and warm amber (`#d2843c`) palette designed for long investigation sessions. |
| **Zero Network Ports, Non-Root** | Never opens a listening port or local web server and explicitly refuses to launch as `root`. |

---

## 🖼️ Interface & Screenshots

### 1. Main Window — All 7 Categories & Live Status
Browse all 33 tools at a glance with instant search, status filtering (`All` / `Installed` / `Missing`), and color-coded availability badges.

![Main Window](docs/images/01-main-screen.png)

### 2. Tool Details Card & Editable Preset Commands
Clicking any tool reveals the action card at the bottom: switch between **Preset command** templates, customize the **Command** field for your evidence target, inspect **Help** (`--help`), or hit **Run**.

![Tool Details Card](docs/images/02-tool-details.png)

### 3. Category Filtering (e.g., File System — The Sleuth Kit)
Focus on a single investigation phase such as Sleuth Kit analysis (`fls`, `icat`, `fsstat`, `mactime`, `tsk_recover`, and `Autopsy`).

![Category Filtering](docs/images/03-category-sleuthkit.png)

### 4. Live Search & Direct GUI Launching
Type keywords such as `image`, `gps`, `deleted`, `hash`, or `registry` to filter instantly. GUI tools like `Guymager` and `Autopsy` launch directly without spawning an extra terminal.

![Search and Filtering](docs/images/04-search-filter.png)

---

## 🔒 Architecture & Security Model

A forensic launcher must never introduce its own attack surface. Digital Forensics Hub is intentionally built as a single, readable Python file (`app.py`) with zero background daemons.

```mermaid
flowchart LR
    U["Regular User"] --> APP["Digital Forensics Hub (PyQt6)\numask 0o077 • Non-Root • Zero Ports"]
    APP --> CHK["PATH & /sbin Check\n(Installed / Missing)"]
    APP -->|"CLI Tool or Install"| TERM["System Terminal\n(x-terminal-emulator / qterminal)"]
    APP -->|"GUI Tool (Guymager, Autopsy)"| GUI["Direct Graphical App"]
    TERM -->|"If sudo required"| SUDO["Interactive Terminal sudo Prompt\n(App never handles passwords)"]
    TERM -->|"If package missing"| APT["sudo apt-get install pkg\n(No -y flag; user confirms)"]
```

### Core Security Guarantees
- **Refuses to run as root:** Checks `os.geteuid() == 0` at startup and exits safely if invoked as root.
- **Zero network exposure:** Opens no TCP/UDP ports, sockets, or telemetry connections.
- **Never stores or proxies passwords:** Tools requiring `sudo` (e.g., `dc3dd`, `ddrescue`, `chkrootkit`) run in your visible system terminal where standard `sudo` prompts you directly.
- **Restrictive permissions:** Sets `os.umask(0o077)` on launch.
- **No silent installs:** The **Install** button intentionally omits `-y` so you always review and confirm `apt-get` changes.

---

## 🚀 Quick Installation

### Requirements
- **OS:** Kali Linux, Debian, Ubuntu, or Debian-based Linux distributions
- **Python:** Python 3.10+
- **GUI Toolkit:** `PyQt6` (`python3-pyqt6`)
- **Terminal:** `x-terminal-emulator` (Debian/Kali/Ubuntu default) or `qterminal`

### 1. Install PyQt6
```bash
sudo apt-get update
sudo apt-get install -y python3-pyqt6
```
*(Or install in a virtual environment with `pip install -r requirements.txt`)*

### 2. Clone & Run the Installer
```bash
git clone https://github.com/timetraveler2099/digital-forensics-hub.git
cd digital-forensics-hub
./install.sh
```

> **Note:** Run `./install.sh` as your **regular user** (not `sudo`). It will:
> - Install `app.py` into `~/.local/share/digital-forensics-hub/app.py`,
> - Create an application menu entry (`~/.local/share/applications/digital-forensics-hub.desktop`),
> - Create a desktop shortcut (`~/Desktop/digital-forensics-hub.desktop`).

### Run Without Installing
```bash
python3 app.py
```

### Uninstall
```bash
./uninstall.sh
```
*(Only removes the launcher and desktop shortcuts; installed forensics packages remain untouched.)*

---

## 📖 Step-by-Step Usage

1. **Launch:** Double-click the **Digital Forensics Hub** desktop icon or open it from your application menu.
2. **Locate a Tool:**
   - Pick a category from the left sidebar (e.g., *File Recovery & Carving*), **or**
   - Type a keyword in the top search bar (`deleted`, `gps`, `hash`, `registry`, `image`).
3. **Install Missing Tools:**
   - Switch the top-right status dropdown to **Missing** to see tools not yet present on your system.
   - Select any missing tool and click **Install** to run `sudo apt-get install <package>` in a terminal. Once you switch back to the hub window, the status updates automatically.
4. **Customize & Run:**
   - Choose a scenario from **Preset command**.
   - Replace sample placeholders (`/dev/sdX`, `image.dd`, `photo.jpg`, `folder/`) with your actual evidence paths.
   - Click **Run**. After a CLI command finishes, the terminal pauses (`Press any key to close...`) so output stays visible.
5. **Inspect Flags:** Click **Help** on any installed CLI tool to browse `<tool> --help | less`.

---

## 🧰 Built-In 33-Tool Forensics Catalog

### 1. Disk & Imaging (6 Tools)

| Tool | Binary | APT Package | Mode / Privs | Purpose | Example Command |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Guymager** | `guymager` | `guymager` | GUI • `sudo` | Graphical disk imager (`dd`/`E01`) with hash verification. | `guymager` |
| **dc3dd** | `dc3dd` | `dc3dd` | CLI • `sudo` | Forensically enhanced `dd` with inline hashing & progress. | `sudo dc3dd if=/dev/sdX of=image.dd hash=sha256 log=image.log` |
| **dcfldd** | `dcfldd` | `dcfldd` | CLI • `sudo` | Forensic `dd` variant computing hashes on the fly. | `sudo dcfldd if=/dev/sdX of=image.dd hash=sha256 hashlog=image.hash` |
| **GNU ddrescue** | `ddrescue` | `gddrescue` | CLI • `sudo` | Rescues maximum readable data from damaged/failing drives. | `sudo ddrescue -d -r3 /dev/sdX image.dd image.map` |
| **EWF Tools (E01)** | `ewfacquire` | `ewf-tools` | CLI • `sudo` | Acquires compressed, hash-verified EnCase `E01` images. | `sudo ewfacquire /dev/sdX` |
| **mmls (partition table)** | `mmls` | `sleuthkit` | CLI | Lists partition layouts and starting sector offsets. | `mmls image.dd` |

### 2. File System — The Sleuth Kit (6 Tools)

| Tool | Binary | APT Package | Mode / Privs | Purpose | Example Command |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **fls (file listing)** | `fls` | `sleuthkit` | CLI | Lists files and directories including deleted entries. | `fls -r -p image.dd` / `fls -r -d image.dd` |
| **icat (extract inode)** | `icat` | `sleuthkit` | CLI | Extracts raw file contents by inode number. | `icat image.dd 12345 > recovered.bin` |
| **fsstat** | `fsstat` | `sleuthkit` | CLI | Displays file system type, block size, and metadata layout. | `fsstat image.dd` |
| **mactime (timeline)** | `mactime` | `sleuthkit` | CLI | Builds a MAC timestamp timeline from `fls`/`ils` bodyfiles. | `fls -r -m / image.dd > body.txt && mactime -b body.txt` |
| **tsk_recover** | `tsk_recover` | `sleuthkit` | CLI | Recovers unallocated (deleted) files from an image to disk. | `tsk_recover image.dd recovered/` |
| **Autopsy** | `autopsy` | `autopsy` | GUI | Web-based graphical interface for case management & analysis. | `autopsy` |

### 3. File Recovery & Carving (7 Tools)

| Tool | Binary | APT Package | Mode / Privs | Purpose | Example Command |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PhotoRec** | `photorec` | `photorec` | CLI | Signature-based interactive file recovery on damaged volumes. | `photorec` |
| **TestDisk** | `testdisk` | `testdisk` | CLI | Recovers lost partitions and repairs non-booting disks. | `testdisk` |
| **Foremost** | `foremost` | `foremost` | CLI | Carves files using header/footer byte signatures. | `foremost -i image.dd -o output/` |
| **Scalpel** | `scalpel` | `scalpel` | CLI | Fast, configurable file carving engine. | `scalpel image.dd -o output/` |
| **Magic Rescue** | `magicrescue` | `magicrescue` | CLI | Recovers files from block devices via magic byte patterns. | `magicrescue -r jpeg-jfif -d output/ image.dd` |
| **bulk_extractor** | `bulk_extractor` | `bulk-extractor` | CLI | Extracts emails, URLs, and artifacts without FS parsing. | `bulk_extractor -o output/ image.dd` |
| **extundelete** | `extundelete` | `extundelete` | CLI • `sudo` | Recovers deleted files from `ext3`/`ext4` file systems. | `sudo extundelete /dev/sdX1 --restore-all` |

### 4. Files & Metadata (5 Tools)

| Tool | Binary | APT Package | Mode / Privs | Purpose | Example Command |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ExifTool** | `exiftool` | `exiftool` | CLI | Reads/writes metadata (GPS, camera/device, dates) in files. | `exiftool photo.jpg` / `exiftool -gps:all -r folder/` |
| **Binwalk** | `binwalk` | `binwalk` | CLI | Scans and extracts embedded files from firmware/binaries. | `binwalk firmware.bin` / `binwalk -e firmware.bin` |
| **xxd (hex dump)** | `xxd` | `xxd` | CLI | Prints hexadecimal dumps of binary files. | `xxd -l 256 file.bin` |
| **strings** | `strings` | `binutils` | CLI | Extracts printable character sequences from binaries. | `strings -n 6 file.bin` |
| **hexedit** | `hexedit` | `hexedit` | CLI | Interactive terminal hexadecimal/ASCII viewer & editor. | `hexedit file.bin` |

### 5. Hashing & Integrity (2 Tools)

| Tool | Binary | APT Package | Mode / Privs | Purpose | Example Command |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **md5deep / hashdeep** | `md5deep` | `md5deep` | CLI | Recursively hashes directories and audits known hash sets. | `md5deep -r folder/` / `hashdeep -r folder/` |
| **sha256sum** | `sha256sum` | `coreutils` | CLI | Computes SHA-256 cryptographic integrity digests. | `sha256sum image.dd` |

### 6. Malware & Rules (3 Tools)

| Tool | Binary | APT Package | Mode / Privs | Purpose | Example Command |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **YARA** | `yara` | `yara` | CLI | Rule-based pattern matching for malware and IOC hunting. | `yara -r rules.yar folder/` |
| **chkrootkit** | `chkrootkit` | `chkrootkit` | CLI • `sudo` | Checks the local system for known rootkit indicators. | `sudo chkrootkit` |
| **ClamAV (clamscan)** | `clamscan` | `clamav` | CLI | Antivirus signature scanning for files and directories. | `clamscan -r --infected folder/` |

### 7. Windows & Browser Artifacts (4 Tools)

| Tool | Binary | APT Package | Mode / Privs | Purpose | Example Command |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RegRipper** | `regripper` | `regripper` | CLI | Extracts forensic artifacts from Windows Registry hives. | `regripper -r NTUSER.DAT -f ntuser` |
| **pasco (IE history)** | `pasco` | `pasco` | CLI | Parses Internet Explorer `index.dat` history into CSV. | `pasco index.dat > history.csv` |
| **Vinetto (Thumbs.db)** | `vinetto` | `vinetto` | CLI | Extracts cached thumbnails from Windows `Thumbs.db` files. | `vinetto -o output/ Thumbs.db` |
| **Dumpzilla** | `dumpzilla` | `dumpzilla` | CLI | Extracts Firefox history, cookies, downloads, and forms. | `dumpzilla ~/.mozilla/firefox/PROFILE.default` |

---

## ⚠️ Forensic Best Practices & Legal Notice

- **Never work on original evidence:** Always perform investigations on a write-blocked forensic copy (`dd` or `E01`).
- **Verify chain-of-custody hashes:** Compute and record `sha256sum` or `hashdeep` digests before and after acquisition.
- **Double-check `/dev/sdX` paths:** Always verify block devices with `lsblk` before running disk imaging commands.
- **Authorized use only:** Use this toolset strictly on systems you own, in lab/educational environments, or under explicit written authorization.

---

## 📁 Project Structure

```text
digital-forensics-hub/
├── app.py                           # Main PyQt6 application (33 tools, 7 categories)
├── install.sh                       # Per-user installer & desktop shortcut generator
├── uninstall.sh                     # Clean uninstaller
├── digital-forensics-hub.desktop.in # XDG desktop entry template
├── requirements.txt                 # Python dependency (PyQt6)
├── CONTRIBUTING.md                  # Guide for adding tools & contributing
├── LICENSE                          # MIT License
└── docs/
    └── images/
        ├── banner.svg               # Project hero banner
        ├── 01-main-screen.png       # Main window screenshot
        ├── 02-tool-details.png      # Tool detail & preset command card
        ├── 03-category-sleuthkit.png# Category filter view
        └── 04-search-filter.png     # Live search & GUI tool view
```

---

## 🛠️ Troubleshooting

- **`ModuleNotFoundError: No module named 'PyQt6'`:**
  Install via `sudo apt-get install -y python3-pyqt6`.
- **`No terminal emulator found`:**
  Configure your default terminal with `sudo update-alternatives --config x-terminal-emulator` or install `qterminal`.
- **Desktop shortcut shows an "Untrusted" prompt (XFCE/GNOME):**
  Right-click the icon and choose **"Allow Launching"**, or run `chmod +x ~/Desktop/digital-forensics-hub.desktop`.

---

## 🤝 Contributing

Contributions for new forensic tools, command presets, or improvements are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) to get started.

## 📄 License

Released under the [MIT License](LICENSE).
