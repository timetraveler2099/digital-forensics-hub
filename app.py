#!/usr/bin/env python3
"""Digital Forensics Hub — Local launcher for Kali & Linux digital forensics tools.
Opens no network ports and refuses to run as root. CLI tools launch inside an
interactive terminal; commands requiring sudo prompt for your password there."""
import os
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from PyQt6.QtCore import Qt, QEvent
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import (
    QAbstractItemView, QApplication, QComboBox, QFormLayout, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QListWidget, QMainWindow, QMessageBox,
    QPushButton, QSplitter, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget,
)

APP_NAME = "Digital Forensics Hub"


@dataclass(frozen=True)
class Tool:
    id: str
    name: str
    binary: str          # executable name checked via PATH / sbin
    category: str
    description: str
    examples: list       # list of (label, command)
    gui: bool = False    # GUI application (launch without terminal)
    sudo: bool = False   # requires elevated privileges
    package: str = ""    # apt package name if different from binary

    def path(self):
        p = shutil.which(self.binary)
        if p:
            return p
        for d in ("/usr/sbin", "/sbin", "/usr/local/sbin", "/usr/local/bin"):
            c = Path(d) / self.binary
            if c.exists() and os.access(c, os.X_OK):
                return str(c)
        return None

    def apt_package(self):
        return self.package or self.binary


CATEGORIES = [
    "Disk & Imaging",
    "File System (Sleuth Kit)",
    "File Recovery & Carving",
    "Files & Metadata",
    "Hashing & Integrity",
    "Malware & Rules",
    "Windows & Browser Artifacts",
]

TOOLS = [
    # --- Disk & Imaging ---
    Tool("guymager", "Guymager", "guymager", "Disk & Imaging",
         "Graphical forensic disk imager. Captures raw/E01 disk images with verification hashes.",
         [("Launch Guymager", "guymager")], gui=True, sudo=True),
    Tool("dc3dd", "dc3dd", "dc3dd", "Disk & Imaging",
         "Forensically enhanced dd with on-the-fly hashing and progress reporting.",
         [("Acquire disk image (replace /dev/sdX with source device)",
           "sudo dc3dd if=/dev/sdX of=image.dd hash=sha256 log=image.log")], sudo=True),
    Tool("dcfldd", "dcfldd", "dcfldd", "Disk & Imaging",
         "Forensic dd variant that computes hashes inline during acquisition.",
         [("Acquire disk image (replace /dev/sdX with source device)",
           "sudo dcfldd if=/dev/sdX of=image.dd hash=sha256 hashlog=image.hash")], sudo=True),
    Tool("ddrescue", "GNU ddrescue", "ddrescue", "Disk & Imaging",
         "Data recovery imager designed to rescue maximum data from damaged/failing drives.",
         [("Image failing drive (replace /dev/sdX with source device)",
           "sudo ddrescue -d -r3 /dev/sdX image.dd image.map")], sudo=True, package="gddrescue"),
    Tool("ewfacquire", "EWF Tools (E01)", "ewfacquire", "Disk & Imaging",
         "Acquires compressed, hash-verified forensic images in EnCase E01 format.",
         [("Acquire E01 image (replace /dev/sdX with source device)", "sudo ewfacquire /dev/sdX")],
         sudo=True, package="ewf-tools"),
    Tool("mmls", "mmls (partition table)", "mmls", "Disk & Imaging",
         "Displays the partition layout of a disk or image, including starting sector offsets.",
         [("Show image partitions", "mmls image.dd")], package="sleuthkit"),

    # --- File System (Sleuth Kit) ---
    Tool("fls", "fls (file listing)", "fls", "File System (Sleuth Kit)",
         "Lists files and directories in a file system image, including deleted entries.",
         [("List all files including deleted", "fls -r -p image.dd"),
          ("List deleted files only", "fls -r -d image.dd")], package="sleuthkit"),
    Tool("icat", "icat (extract inode)", "icat", "File System (Sleuth Kit)",
         "Extracts file contents by inode number (ideal for recovering deleted files).",
         [("Extract specific inode to file", "icat image.dd 12345 > recovered.bin")], package="sleuthkit"),
    Tool("fsstat", "fsstat", "fsstat", "File System (Sleuth Kit)",
         "Displays detailed file system type, block size, and structural metadata.",
         [("Show file system details", "fsstat image.dd")], package="sleuthkit"),
    Tool("mactime", "mactime (timeline)", "mactime", "File System (Sleuth Kit)",
         "Generates an ASCII MAC timestamp timeline from fls/ils bodyfile output.",
         [("Generate bodyfile and build timeline",
           "fls -r -m / image.dd > body.txt && mactime -b body.txt")], package="sleuthkit"),
    Tool("tsk_recover", "tsk_recover", "tsk_recover", "File System (Sleuth Kit)",
         "Recovers unallocated (deleted) files from a forensic image into a directory.",
         [("Recover deleted files to folder", "tsk_recover image.dd recovered/")], package="sleuthkit"),
    Tool("autopsy", "Autopsy", "autopsy", "File System (Sleuth Kit)",
         "Web-based graphical interface for The Sleuth Kit with case management and analysis.",
         [("Start Autopsy server (opens in browser)", "autopsy")], gui=True),

    # --- File Recovery & Carving ---
    Tool("photorec", "PhotoRec", "photorec", "File Recovery & Carving",
         "Signature-based file recovery even from severely damaged file systems (interactive).",
         [("Launch PhotoRec", "photorec")]),
    Tool("testdisk", "TestDisk", "testdisk", "File Recovery & Carving",
         "Recovers lost partitions and repairs non-booting disks (interactive).",
         [("Launch TestDisk", "testdisk")]),
    Tool("foremost", "Foremost", "foremost", "File Recovery & Carving",
         "Carves files from raw images using header and footer signatures.",
         [("Carve files from image", "foremost -i image.dd -o output/")]),
    Tool("scalpel", "Scalpel", "scalpel", "File Recovery & Carving",
         "Fast, configurable file carver for disk images.",
         [("Carve files from image", "scalpel image.dd -o output/")]),
    Tool("magicrescue", "Magic Rescue", "magicrescue", "File Recovery & Carving",
         "Scans block devices and images for magic byte patterns to recover files.",
         [("Recover JPEGs from image", "magicrescue -r jpeg-jfif -d output/ image.dd")]),
    Tool("bulk_extractor", "bulk_extractor", "bulk_extractor", "File Recovery & Carving",
         "Extracts emails, URLs, credit card numbers, and artifacts without parsing the file system.",
         [("Run bulk extraction on image", "bulk_extractor -o output/ image.dd")], package="bulk-extractor"),
    Tool("extundelete", "extundelete", "extundelete", "File Recovery & Carving",
         "Recovers deleted files from ext3/ext4 partitions using journal metadata.",
         [("Restore all deleted files", "sudo extundelete /dev/sdX1 --restore-all")], sudo=True),

    # --- Files & Metadata ---
    Tool("exiftool", "ExifTool", "exiftool", "Files & Metadata",
         "Reads and writes metadata (GPS, camera/device info, timestamps) in images and documents.",
         [("Show all file metadata", "exiftool photo.jpg"),
          ("List GPS coordinates recursively", "exiftool -gps:all -r folder/")]),
    Tool("binwalk", "Binwalk", "binwalk", "Files & Metadata",
         "Analyzes and extracts embedded files and executable code from firmware/binary images.",
         [("Scan for embedded content", "binwalk firmware.bin"),
          ("Extract embedded content", "binwalk -e firmware.bin")]),
    Tool("xxd", "xxd (hex dump)", "xxd", "Files & Metadata",
         "Creates a hexadecimal dump of a file or binary stream.",
         [("Show first 256 bytes in hex", "xxd -l 256 file.bin")]),
    Tool("strings", "strings", "strings", "Files & Metadata",
         "Extracts printable text sequences from binary files.",
         [("Show strings of at least 6 chars", "strings -n 6 file.bin")], package="binutils"),
    Tool("hexedit", "hexedit", "hexedit", "Files & Metadata",
         "Views and edits files in hexadecimal or ASCII directly in the terminal.",
         [("Open file in hex editor", "hexedit file.bin")]),

    # --- Hashing & Integrity ---
    Tool("md5deep", "md5deep / hashdeep", "md5deep", "Hashing & Integrity",
         "Recursively hashes directory trees and audits files against known hash sets.",
         [("Recursive MD5 hash of folder", "md5deep -r folder/"),
          ("Recursive SHA-256 (hashdeep)", "hashdeep -r folder/")], package="md5deep"),
    Tool("sha256", "sha256sum", "sha256sum", "Hashing & Integrity",
         "Computes the SHA-256 cryptographic integrity digest of an evidence file.",
         [("Compute SHA-256 digest", "sha256sum image.dd")], package="coreutils"),

    # --- Malware & Rules ---
    Tool("yara", "YARA", "yara", "Malware & Rules",
         "Pattern-matching engine for identifying malware families and IOCs with custom rules.",
         [("Scan directory with YARA rules", "yara -r rules.yar folder/")]),
    Tool("chkrootkit", "chkrootkit", "chkrootkit", "Malware & Rules",
         "Checks the local system for known rootkit signatures and anomalies.",
         [("Run rootkit check", "sudo chkrootkit")], sudo=True),
    Tool("clamscan", "ClamAV (clamscan)", "clamscan", "Malware & Rules",
         "Scans files and directories against antivirus malware signatures.",
         [("Recursively scan for infected files", "clamscan -r --infected folder/")], package="clamav"),

    # --- Windows & Browser Artifacts ---
    Tool("regripper", "RegRipper", "regripper", "Windows & Browser Artifacts",
         "Extracts forensic artifacts from Windows Registry hives using modular plugins.",
         [("Parse a registry hive", "regripper -r NTUSER.DAT -f ntuser")], package="regripper"),
    Tool("pasco", "pasco (IE history)", "pasco", "Windows & Browser Artifacts",
         "Parses Internet Explorer index.dat browsing history files into structured output.",
         [("Export index.dat to CSV", "pasco index.dat > history.csv")]),
    Tool("vinetto", "Vinetto (Thumbs.db)", "vinetto", "Windows & Browser Artifacts",
         "Extracts cached thumbnail images and metadata from Windows Thumbs.db files.",
         [("Extract Thumbs.db contents", "vinetto -o output/ Thumbs.db")]),
    Tool("dumpzilla", "Dumpzilla", "dumpzilla", "Windows & Browser Artifacts",
         "Extracts history, cookies, downloads, and form data from Firefox profiles.",
         [("Inspect Firefox profile", "dumpzilla ~/.mozilla/firefox/PROFILE.default")]),
]


STYLE = """
* { font-size: 10pt; }
QWidget { background: #12171f; color: #dfe6ee; }
QLineEdit, QComboBox, QListWidget, QTableWidget {
  background: #1a212c; border: 1px solid #2c3746; border-radius: 5px; padding: 4px; }
QLineEdit:focus, QComboBox:focus { border-color: #a05a2c; }
QComboBox QAbstractItemView { background: #1a212c; selection-background-color: #7a4722; }
QTableWidget::item { padding: 4px; }
QTableWidget::item:selected, QListWidget::item:selected { background: #7a4722; color: #fff; }
QHeaderView::section { background: #1a212c; border: 0; border-bottom: 1px solid #2c3746; padding: 6px; color: #9fb0c3; }
QPushButton { background: #263242; border: 1px solid #35455a; border-radius: 5px; padding: 6px 12px; }
QPushButton:hover { background: #30405a; } QPushButton:disabled { color: #66758a; }
QPushButton#primary { background: #b06a2c; border-color: #d2843c; color: #fff; font-weight: bold; }
QPushButton#primary:hover { background: #d2843c; }
QLabel#title { font-size: 15pt; font-weight: bold; } QLabel#muted { color: #9fb0c3; }
QLabel#error { color: #ff8f8f; }
QFrame#card { background: #1a212c; border: 1px solid #2c3746; border-radius: 8px; }
QFrame#card QLabel, QWidget#form { background: transparent; }
"""


def make_label(text="", obj_name=None, wrap=False):
    lbl = QLabel(text)
    lbl.setTextFormat(Qt.TextFormat.PlainText)
    if obj_name:
        lbl.setObjectName(obj_name)
    lbl.setWordWrap(wrap)
    return lbl


def make_button(text, handler, primary=False):
    btn = QPushButton(text)
    btn.clicked.connect(lambda: handler())
    if primary:
        btn.setObjectName("primary")
    return btn


def run_in_terminal(command_line):
    """Run a shell command inside a terminal window and wait for a key press upon exit."""
    term = shutil.which("x-terminal-emulator") or shutil.which("qterminal")
    if not term:
        raise OSError("No terminal emulator found (x-terminal-emulator or qterminal).")
    script = f"{command_line}; echo; read -n1 -r -p 'Press any key to close...'"
    line = "bash -lc " + shlex.quote(script)
    subprocess.Popen([term, "-e", line], start_new_session=True, cwd=Path.home(),
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.selected = None
        self.setWindowTitle(APP_NAME)
        self.resize(1120, 720)
        root = QWidget()
        self.setCentralWidget(root)
        layout = QVBoxLayout(root)

        top = QHBoxLayout()
        top.addWidget(make_label(APP_NAME, "title"))
        self.search = QLineEdit(placeholderText="Search tool name or description…", clearButtonEnabled=True)
        self.search.textChanged.connect(self.refresh_list)
        top.addWidget(self.search, 1)
        self.status_filter = QComboBox()
        self.status_filter.addItems(["All", "Installed", "Missing"])
        self.status_filter.currentIndexChanged.connect(self.refresh_list)
        top.addWidget(self.status_filter)
        layout.addLayout(top)

        splitter = QSplitter()
        self.category_list = QListWidget()
        self.category_list.addItem("All")
        for c in CATEGORIES:
            self.category_list.addItem(c)
        self.category_list.setCurrentRow(0)
        self.category_list.currentRowChanged.connect(self.refresh_list)
        self.category_list.setMaximumWidth(260)
        splitter.addWidget(self.category_list)

        right = QWidget()
        rlayout = QVBoxLayout(right)
        rlayout.setContentsMargins(0, 0, 0, 0)
        self.counter = make_label(obj_name="muted")
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Tool", "Purpose", "Status"])
        self.table.verticalHeader().hide()
        self.table.setShowGrid(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Interactive)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Interactive)
        self.table.setColumnWidth(0, 210)
        self.table.setColumnWidth(2, 95)
        self.table.itemSelectionChanged.connect(self.on_select)
        rlayout.addWidget(self.counter)
        rlayout.addWidget(self.table, 1)

        self.card = QFrame()
        self.card.setObjectName("card")
        clayout = QVBoxLayout(self.card)
        card_top = QHBoxLayout()
        self.card_name = make_label(obj_name="title")
        self.btn_help = make_button("Help", self.show_help)
        self.btn_install = make_button("Install", self.install_tool)
        self.btn_run = make_button("Run", self.run_tool, primary=True)
        card_top.addWidget(self.card_name)
        card_top.addStretch()
        for b in (self.btn_help, self.btn_install, self.btn_run):
            card_top.addWidget(b)
        clayout.addLayout(card_top)
        self.card_desc = make_label(obj_name="muted", wrap=True)
        clayout.addWidget(self.card_desc)
        form = QWidget()
        form.setObjectName("form")
        flayout = QFormLayout(form)
        flayout.setContentsMargins(0, 0, 0, 0)
        self.preset = QComboBox()
        self.preset.currentIndexChanged.connect(self.on_preset_selected)
        self.command = QLineEdit()
        flayout.addRow("Preset command", self.preset)
        flayout.addRow("Command", self.command)
        clayout.addWidget(form)
        self.card_error = make_label(obj_name="error", wrap=True)
        clayout.addWidget(self.card_error)
        rlayout.addWidget(self.card)
        self.card.hide()
        splitter.addWidget(right)
        splitter.setStretchFactor(1, 1)
        layout.addWidget(splitter, 1)

        self.refresh_list()
        self.installEventFilter(self)

    def eventFilter(self, obj, event):
        # Refresh tool install statuses automatically when returning to the window
        if event.type() == QEvent.Type.WindowActivate:
            self.refresh_list()
        return False

    def filtered_tools(self):
        cat = self.category_list.currentItem().text() if self.category_list.currentItem() else "All"
        query = self.search.text().strip().lower()
        status = self.status_filter.currentIndex()
        results = []
        for t in TOOLS:
            if cat != "All" and t.category != cat:
                continue
            installed = t.path() is not None
            if status == 1 and not installed:
                continue
            if status == 2 and installed:
                continue
            if query and query not in t.name.lower() and query not in t.description.lower() \
                    and query not in t.binary.lower():
                continue
            results.append(t)
        return results

    def refresh_list(self):
        prev_id = self.selected.id if self.selected else None
        items = self.filtered_tools()
        self.table.blockSignals(True)
        self.table.clearSelection()
        self.table.setRowCount(len(items))
        self._rows = items
        selected_idx = None
        for i, t in enumerate(items):
            installed = t.path() is not None
            for j, text in enumerate((t.name, t.description, "Installed" if installed else "Missing")):
                cell = QTableWidgetItem(text)
                cell.setToolTip(text)
                if j == 2:
                    cell.setForeground(QColor("#5fd3a6" if installed else "#e0a060"))
                self.table.setItem(i, j, cell)
            if t.id == prev_id:
                selected_idx = i
        self.table.blockSignals(False)
        self.counter.setText(f"{len(items)} tools" if items else "No tools match this filter.")
        if selected_idx is not None:
            self.table.selectRow(selected_idx)
        else:
            self.on_select()

    def on_select(self):
        rows = self.table.selectionModel().selectedRows()
        self.selected = t = self._rows[rows[0].row()] if rows else None
        self.card.setVisible(t is not None)
        self.card_error.setText("")
        if not t:
            return
        installed = t.path() is not None
        self.card_name.setText(t.name)
        self.card_desc.setText(t.description + ("" if installed else f"  (not installed — package: {t.apt_package()})"))
        self.btn_install.setVisible(not installed)
        self.btn_run.setEnabled(installed)
        self.btn_help.setEnabled(installed and not t.gui)
        self.preset.blockSignals(True)
        self.preset.clear()
        for label, cmd in t.examples:
            self.preset.addItem(label, cmd)
        self.preset.blockSignals(False)
        self.on_preset_selected()

    def on_preset_selected(self):
        cmd = self.preset.currentData()
        if cmd is not None:
            self.command.setText(cmd)

    def show_help(self):
        t = self.selected
        if t and t.path():
            run_in_terminal(f"{t.binary} --help 2>&1 | less")

    def run_tool(self):
        t = self.selected
        if not t or not t.path():
            return
        cmd = self.command.text().strip()
        if not cmd:
            self.card_error.setText("No command to run.")
            return
        if t.gui:
            try:
                subprocess.Popen(shlex.split(cmd), start_new_session=True, cwd=Path.home(),
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL)
            except (OSError, ValueError) as e:
                self.card_error.setText(str(e))
            return
        try:
            run_in_terminal(cmd)
        except OSError as e:
            self.card_error.setText(str(e))

    def install_tool(self):
        t = self.selected
        if not t:
            return
        # No -y flag: apt displays package changes and asks for confirmation
        run_in_terminal(f"sudo apt-get install {shlex.quote(t.apt_package())}")


def main():
    os.umask(0o077)
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setStyle("Fusion")
    app.setStyleSheet(STYLE)
    if os.geteuid() == 0:
        QMessageBox.critical(None, APP_NAME, "Do not run this application as root. Launch it with your regular user account.")
        return 1
    win = MainWindow()
    win.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
