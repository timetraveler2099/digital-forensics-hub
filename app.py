#!/usr/bin/env python3
"""Adli Bilişim Merkezi — Kali adli bilişim araçları için yerel başlatıcı.
Ağ portu açmaz, root olarak çalışmaz. Araçlar bir terminalde başlatılır;
sudo gerektirenler parolayı terminalde sizden ister."""
import os
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

from PyQt6.QtCore import Qt, QEvent
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import (
    QAbstractItemView, QApplication, QComboBox, QFormLayout, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QListWidget, QMainWindow, QMessageBox,
    QPushButton, QSplitter, QStackedWidget, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget,
)

APP_ADI = "Adli Bilişim Merkezi"


@dataclass(frozen=True)
class Arac:
    id: str
    ad: str
    ikili: str          # çalıştırılabilir komut adı (which ile aranır)
    kategori: str
    aciklama: str
    ornekler: list       # (etiket, komut)
    gui: bool = False    # grafik uygulama (terminalsiz başlat)
    sudo: bool = False    # yönetici yetkisi gerekir
    paket: str = ""      # apt paket adı (ikiliden farklıysa)

    def yol(self):
        p = shutil.which(self.ikili)
        if p:
            return p
        for d in ("/usr/sbin", "/sbin", "/usr/local/sbin", "/usr/local/bin"):
            c = Path(d) / self.ikili
            if c.exists() and os.access(c, os.X_OK):
                return str(c)
        return None

    def apt_paketi(self):
        return self.paket or self.ikili


KATEGORILER = [
    "Disk & İmaj Alma",
    "Dosya Sistemi (Sleuth Kit)",
    "Dosya Kurtarma & Oyma",
    "Dosya & Metaveri",
    "Hash & Bütünlük",
    "Kötü Amaçlı Yazılım & Kural",
    "Windows & Tarayıcı Yapıları",
]

ARACLAR = [
    # --- Disk & İmaj Alma ---
    Arac("guymager", "Guymager", "guymager", "Disk & İmaj Alma",
         "Grafik disk imajlama aracı. Bir diski adli imaj (dd/E01) olarak, doğrulama hash'iyle kopyalar.",
         [("Guymager'ı başlat", "guymager")], gui=True, sudo=True),
    Arac("dc3dd", "dc3dd", "dc3dd", "Disk & İmaj Alma",
         "Hash doğrulamalı, ilerleme gösteren gelişmiş dd; adli imaj almada tercih edilir.",
         [("Diski imaja al (örnek: önce kaynağı /dev/sdX ile değiştirin)",
           "sudo dc3dd if=/dev/sdX of=imaj.dd hash=sha256 log=imaj.log")], sudo=True),
    Arac("dcfldd", "dcfldd", "dcfldd", "Disk & İmaj Alma",
         "Anlık hash hesaplayan dd türevi; imaj alırken bütünlüğü doğrular.",
         [("Diski imaja al (kaynağı /dev/sdX ile değiştirin)",
           "sudo dcfldd if=/dev/sdX of=imaj.dd hash=sha256 hashlog=imaj.hash")], sudo=True),
    Arac("ddrescue", "GNU ddrescue", "ddrescue", "Disk & İmaj Alma",
         "Hasarlı/okunamayan diskten mümkün olan en çok veriyi kurtararak imaj alır.",
         [("Hasarlı diskten imaj al (kaynağı /dev/sdX ile değiştirin)",
           "sudo ddrescue -d -r3 /dev/sdX imaj.dd imaj.map")], sudo=True, paket="gddrescue"),
    Arac("ewfacquire", "EWF Araçları (E01)", "ewfacquire", "Disk & İmaj Alma",
         "EnCase E01 formatında sıkıştırmalı, doğrulamalı adli imaj alır.",
         [("E01 imaj al (kaynağı /dev/sdX ile değiştirin)", "sudo ewfacquire /dev/sdX")],
         sudo=True, paket="ewf-tools"),
    Arac("mmls", "mmls (bölüm tablosu)", "mmls", "Disk & İmaj Alma",
         "Bir disk/imaj içindeki bölüm düzenini (başlangıç sektörleri dahil) listeler.",
         [("İmajın bölümlerini göster", "mmls imaj.dd")], paket="sleuthkit"),

    # --- Dosya Sistemi (Sleuth Kit) ---
    Arac("fls", "fls (dosya listesi)", "fls", "Dosya Sistemi (Sleuth Kit)",
         "Bir dosya sistemindeki dosya ve dizinleri, silinmiş olanlar dahil listeler.",
         [("Silinenler dahil tüm dosyaları listele", "fls -r -p imaj.dd"),
          ("Yalnızca silinmiş dosyalar", "fls -r -d imaj.dd")], paket="sleuthkit"),
    Arac("icat", "icat (dosya çıkar)", "icat", "Dosya Sistemi (Sleuth Kit)",
         "Inode numarasından dosya içeriğini çıkarır (silinmiş dosyaları kurtarmak için).",
         [("Belirli inode'u dosyaya yaz", "icat imaj.dd 12345 > kurtarilan.bin")], paket="sleuthkit"),
    Arac("fsstat", "fsstat", "fsstat", "Dosya Sistemi (Sleuth Kit)",
         "Dosya sistemi türü, blok boyutu ve düzeni hakkında ayrıntılı bilgi verir.",
         [("Dosya sistemi bilgisi", "fsstat imaj.dd")], paket="sleuthkit"),
    Arac("mactime", "mactime (zaman çizelgesi)", "mactime", "Dosya Sistemi (Sleuth Kit)",
         "fls/ils çıktısından dosya zaman damgası (MAC) çizelgesi üretir.",
         [("Önce gövde dosyası üret, sonra çizelge",
           "fls -r -m / imaj.dd > govde.txt && mactime -b govde.txt")], paket="sleuthkit"),
    Arac("tsk_recover", "tsk_recover", "tsk_recover", "Dosya Sistemi (Sleuth Kit)",
         "Bir imajdan ayrılmış (silinmiş) dosyaları bir klasöre kurtarır.",
         [("Silinen dosyaları klasöre kurtar", "tsk_recover imaj.dd kurtarilan/")], paket="sleuthkit"),
    Arac("autopsy", "Autopsy", "autopsy", "Dosya Sistemi (Sleuth Kit)",
         "Sleuth Kit için web tabanlı grafik arayüz; vaka yönetimi ve inceleme sağlar.",
         [("Autopsy sunucusunu başlat (tarayıcıda açılır)", "autopsy")], gui=True),

    # --- Dosya Kurtarma & Oyma ---
    Arac("photorec", "PhotoRec", "photorec", "Dosya Kurtarma & Oyma",
         "Dosya sistemi bozuk olsa bile imza tabanlı dosya kurtarma (etkileşimli).",
         [("PhotoRec'i başlat", "photorec")]),
    Arac("testdisk", "TestDisk", "testdisk", "Dosya Kurtarma & Oyma",
         "Kaybolan bölümleri ve önyükleme kayıtlarını kurtarır (etkileşimli).",
         [("TestDisk'i başlat", "testdisk")]),
    Arac("foremost", "Foremost", "foremost", "Dosya Kurtarma & Oyma",
         "Dosya başlık/altlık imzalarına göre veri oyar (file carving).",
         [("İmajdan dosya oy", "foremost -i imaj.dd -o cikti/")]),
    Arac("scalpel", "Scalpel", "scalpel", "Dosya Kurtarma & Oyma",
         "Yapılandırılabilir, hızlı dosya oyma aracı.",
         [("İmajdan dosya oy", "scalpel imaj.dd -o cikti/")]),
    Arac("magicrescue", "Magic Rescue", "magicrescue", "Dosya Kurtarma & Oyma",
         "Sihirli bayt kalıplarıyla aygıttan dosya kurtarır.",
         [("Aygıttan jpeg kurtar", "magicrescue -r jpeg-jfif -d cikti/ imaj.dd")]),
    Arac("bulk_extractor", "bulk_extractor", "bulk_extractor", "Dosya Kurtarma & Oyma",
         "Bir imajdan e-posta, URL, kart numarası gibi verileri dosya sistemini ayrıştırmadan çıkarır.",
         [("İmajdan toplu çıkarım", "bulk_extractor -o cikti/ imaj.dd")], paket="bulk-extractor"),
    Arac("extundelete", "extundelete", "extundelete", "Dosya Kurtarma & Oyma",
         "ext3/ext4 dosya sisteminde silinmiş dosyaları kurtarır.",
         [("Silinen tüm dosyaları kurtar", "sudo extundelete /dev/sdX1 --restore-all")], sudo=True),

    # --- Dosya & Metaveri ---
    Arac("exiftool", "ExifTool", "exiftool", "Dosya & Metaveri",
         "Resim, belge ve medya dosyalarındaki metaveriyi (GPS, cihaz, tarih) okur/yazar.",
         [("Dosyanın tüm metaverisini göster", "exiftool resim.jpg"),
          ("Klasördeki GPS bilgilerini listele", "exiftool -gps:all -r klasor/")]),
    Arac("binwalk", "Binwalk", "binwalk", "Dosya & Metaveri",
         "İkili/firmware dosyalarındaki gömülü dosya ve verileri bulur ve çıkarır.",
         [("Gömülü içerikleri tara", "binwalk firmware.bin"),
          ("Gömülü içerikleri çıkar", "binwalk -e firmware.bin")]),
    Arac("xxd", "xxd (hex döküm)", "xxd", "Dosya & Metaveri",
         "Bir dosyanın onaltılık (hex) dökümünü gösterir.",
         [("İlk 256 baytı hex göster", "xxd -l 256 dosya.bin")]),
    Arac("strings", "strings", "strings", "Dosya & Metaveri",
         "İkili bir dosyadaki okunabilir metin dizilerini çıkarır.",
         [("En az 6 karakterlik dizileri göster", "strings -n 6 dosya.bin")], paket="binutils"),
    Arac("hexedit", "hexedit", "hexedit", "Dosya & Metaveri",
         "Terminalde dosyaları onaltılık olarak görüntüleyip düzenler.",
         [("Dosyayı hex düzenleyicide aç", "hexedit dosya.bin")]),

    # --- Hash & Bütünlük ---
    Arac("md5deep", "md5deep/hashdeep", "md5deep", "Hash & Bütünlük",
         "Dosyaları özyinelemeli hash'ler, bilinen hash kümeleriyle karşılaştırır.",
         [("Klasörü özyinelemeli MD5'le", "md5deep -r klasor/"),
          ("SHA-256 (hashdeep)", "hashdeep -r klasor/")], paket="md5deep"),
    Arac("sha256", "sha256sum", "sha256sum", "Hash & Bütünlük",
         "Delil dosyasının SHA-256 bütünlük özetini hesaplar.",
         [("Dosyanın SHA-256 özeti", "sha256sum imaj.dd")], paket="coreutils"),

    # --- Kötü Amaçlı Yazılım & Kural ---
    Arac("yara", "YARA", "yara", "Kötü Amaçlı Yazılım & Kural",
         "Kural tabanlı kalıp eşleştirmeyle dosyalarda kötü amaçlı yazılım/gösterge arar.",
         [("Kural dosyasıyla klasörü tara", "yara -r kurallar.yar klasor/")]),
    Arac("chkrootkit", "chkrootkit", "chkrootkit", "Kötü Amaçlı Yazılım & Kural",
         "Sistemde bilinen rootkit izlerini arar.",
         [("Rootkit taraması", "sudo chkrootkit")], sudo=True),
    Arac("clamscan", "ClamAV (clamscan)", "clamscan", "Kötü Amaçlı Yazılım & Kural",
         "Dosya ve klasörleri virüs imzalarıyla tarar.",
         [("Klasörü özyinelemeli tara", "clamscan -r --infected klasor/")], paket="clamav"),

    # --- Windows & Tarayıcı Yapıları ---
    Arac("regripper", "RegRipper", "regripper", "Windows & Tarayıcı Yapıları",
         "Windows kayıt defteri (registry) kovanlarından adli değer taşıyan verileri çıkarır.",
         [("Bir kovanı işle", "regripper -r NTUSER.DAT -f ntuser")], paket="regripper"),
    Arac("pasco", "pasco (IE geçmişi)", "pasco", "Windows & Tarayıcı Yapıları",
         "Internet Explorer index.dat geçmiş dosyalarını çözümler.",
         [("index.dat'ı CSV olarak çöz", "pasco index.dat > gecmis.csv")]),
    Arac("vinetto", "Vinetto (Thumbs.db)", "vinetto", "Windows & Tarayıcı Yapıları",
         "Windows Thumbs.db küçük resim önbelleğinden görselleri çıkarır.",
         [("Thumbs.db içeriğini çıkar", "vinetto -o cikti/ Thumbs.db")]),
    Arac("dumpzilla", "Dumpzilla", "dumpzilla", "Windows & Tarayıcı Yapıları",
         "Firefox profilinden geçmiş, çerez, indirme ve form verilerini çıkarır.",
         [("Firefox profilini incele", "dumpzilla ~/.mozilla/firefox/PROFIL.default")]),
]


STIL = """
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
QPushButton#ana { background: #b06a2c; border-color: #d2843c; color: #fff; font-weight: bold; }
QPushButton#ana:hover { background: #d2843c; }
QLabel#baslik { font-size: 15pt; font-weight: bold; } QLabel#soluk { color: #9fb0c3; }
QLabel#hata { color: #ff8f8f; }
QFrame#kart { background: #1a212c; border: 1px solid #2c3746; border-radius: 8px; }
QFrame#kart QLabel, QWidget#form { background: transparent; }
"""


def etiket(metin="", ad=None, sar=False):
    e = QLabel(metin)
    e.setTextFormat(Qt.TextFormat.PlainText)
    if ad:
        e.setObjectName(ad)
    e.setWordWrap(sar)
    return e


def dugme(metin, islev, ana=False):
    d = QPushButton(metin)
    d.clicked.connect(lambda: islev())
    if ana:
        d.setObjectName("ana")
    return d


def terminalde_calistir(komut_satiri):
    """Komutu bir terminalde çalıştırır ve bitince bekletir. Kabuk satırı metni alır."""
    term = shutil.which("x-terminal-emulator") or shutil.which("qterminal")
    if not term:
        raise OSError("Terminal programı bulunamadı.")
    betik = f"{komut_satiri}; echo; read -n1 -r -p 'Kapatmak için bir tuşa basın...'"
    satir = "bash -lc " + shlex.quote(betik)
    subprocess.Popen([term, "-e", satir], start_new_session=True, cwd=Path.home(),
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class Pencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.secili = None
        self.setWindowTitle(APP_ADI)
        self.resize(1120, 720)
        kok = QWidget()
        self.setCentralWidget(kok)
        yer = QVBoxLayout(kok)

        ust = QHBoxLayout()
        ust.addWidget(etiket(APP_ADI, "baslik"))
        self.ara = QLineEdit(placeholderText="Araç adı veya açıklama ara…", clearButtonEnabled=True)
        self.ara.textChanged.connect(self.listele)
        ust.addWidget(self.ara, 1)
        self.durum = QComboBox()
        self.durum.addItems(["Tümü", "Kurulu", "Eksik"])
        self.durum.currentIndexChanged.connect(self.listele)
        ust.addWidget(self.durum)
        yer.addLayout(ust)

        bol = QSplitter()
        self.kategori = QListWidget()
        self.kategori.addItem("Tümü")
        for k in KATEGORILER:
            self.kategori.addItem(k)
        self.kategori.setCurrentRow(0)
        self.kategori.currentRowChanged.connect(self.listele)
        self.kategori.setMaximumWidth(260)
        bol.addWidget(self.kategori)

        sag = QWidget()
        syer = QVBoxLayout(sag)
        syer.setContentsMargins(0, 0, 0, 0)
        self.sayac = etiket(ad="soluk")
        self.tablo = QTableWidget(0, 3)
        self.tablo.setHorizontalHeaderLabels(["Araç", "Ne işe yarar", "Durum"])
        self.tablo.verticalHeader().hide()
        self.tablo.setShowGrid(False)
        self.tablo.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tablo.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tablo.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        bas = self.tablo.horizontalHeader()
        bas.setSectionResizeMode(0, QHeaderView.ResizeMode.Interactive)
        bas.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        bas.setSectionResizeMode(2, QHeaderView.ResizeMode.Interactive)
        self.tablo.setColumnWidth(0, 200)
        self.tablo.setColumnWidth(2, 90)
        self.tablo.itemSelectionChanged.connect(self.secildi)
        syer.addWidget(self.sayac)
        syer.addWidget(self.tablo, 1)

        self.kart = QFrame()
        self.kart.setObjectName("kart")
        kyer = QVBoxLayout(self.kart)
        bst = QHBoxLayout()
        self.k_ad = etiket(ad="baslik")
        self.d_yardim = dugme("Yardım", self.yardim)
        self.d_kur = dugme("Kur", self.kur)
        self.d_calistir = dugme("Çalıştır", self.calistir, ana=True)
        bst.addWidget(self.k_ad)
        bst.addStretch()
        for d in (self.d_yardim, self.d_kur, self.d_calistir):
            bst.addWidget(d)
        kyer.addLayout(bst)
        self.k_acik = etiket(ad="soluk", sar=True)
        kyer.addWidget(self.k_acik)
        form = QWidget()
        form.setObjectName("form")
        f = QFormLayout(form)
        f.setContentsMargins(0, 0, 0, 0)
        self.ornek = QComboBox()
        self.ornek.currentIndexChanged.connect(self.ornek_secildi)
        self.komut = QLineEdit()
        f.addRow("Hazır komut", self.ornek)
        f.addRow("Komut", self.komut)
        kyer.addWidget(form)
        self.k_hata = etiket(ad="hata", sar=True)
        kyer.addWidget(self.k_hata)
        syer.addWidget(self.kart)
        self.kart.hide()
        bol.addWidget(sag)
        bol.setStretchFactor(1, 1)
        yer.addWidget(bol, 1)

        self.listele()
        self.installEventFilter(self)

    def eventFilter(self, nesne, olay):
        # pencere yeniden etkinleşince (kurulumdan dönünce) durumları tazele
        if olay.type() == QEvent.Type.WindowActivate:
            self.listele()
        return False

    def suzulmus(self):
        kat = self.kategori.currentItem().text() if self.kategori.currentItem() else "Tümü"
        aranan = self.ara.text().strip().lower()
        d = self.durum.currentIndex()
        sonuc = []
        for a in ARACLAR:
            if kat != "Tümü" and a.kategori != kat:
                continue
            kurulu = a.yol() is not None
            if d == 1 and not kurulu:
                continue
            if d == 2 and kurulu:
                continue
            if aranan and aranan not in a.ad.lower() and aranan not in a.aciklama.lower() \
                    and aranan not in a.ikili.lower():
                continue
            sonuc.append(a)
        return sonuc

    def listele(self):
        onceki = self.secili.id if self.secili else None
        liste = self.suzulmus()
        self.tablo.blockSignals(True)
        self.tablo.clearSelection()
        self.tablo.setRowCount(len(liste))
        self._satir = liste
        sec = None
        for i, a in enumerate(liste):
            kurulu = a.yol() is not None
            for j, m in enumerate((a.ad, a.aciklama, "Kurulu" if kurulu else "Eksik")):
                h = QTableWidgetItem(m)
                h.setToolTip(m)
                if j == 2:
                    h.setForeground(QColor("#5fd3a6" if kurulu else "#e0a060"))
                self.tablo.setItem(i, j, h)
            if a.id == onceki:
                sec = i
        self.tablo.blockSignals(False)
        self.sayac.setText(f"{len(liste)} araç" if liste else "Bu ölçüte uyan araç yok.")
        if sec is not None:
            self.tablo.selectRow(sec)
        else:
            self.secildi()

    def secildi(self):
        satir = self.tablo.selectionModel().selectedRows()
        self.secili = a = self._satir[satir[0].row()] if satir else None
        self.kart.setVisible(a is not None)
        self.k_hata.setText("")
        if not a:
            return
        kurulu = a.yol() is not None
        self.k_ad.setText(a.ad)
        self.k_acik.setText(a.aciklama + ("" if kurulu else f"  (kurulu değil — paket: {a.apt_paketi()})"))
        self.d_kur.setVisible(not kurulu)
        self.d_calistir.setEnabled(kurulu)
        self.d_yardim.setEnabled(kurulu and not a.gui)
        self.ornek.blockSignals(True)
        self.ornek.clear()
        for etk, kom in a.ornekler:
            self.ornek.addItem(etk, kom)
        self.ornek.blockSignals(False)
        self.ornek_secildi()

    def ornek_secildi(self):
        kom = self.ornek.currentData()
        if kom is not None:
            self.komut.setText(kom)

    def yardim(self):
        a = self.secili
        if a and a.yol():
            terminalde_calistir(f"{a.ikili} --help 2>&1 | less")

    def calistir(self):
        a = self.secili
        if not a or not a.yol():
            return
        kom = self.komut.text().strip()
        if not kom:
            self.k_hata.setText("Çalıştırılacak bir komut yok.")
            return
        if a.gui:
            try:
                subprocess.Popen(shlex.split(kom), start_new_session=True, cwd=Path.home(),
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL)
            except (OSError, ValueError) as e:
                self.k_hata.setText(str(e))
            return
        try:
            terminalde_calistir(kom)
        except OSError as e:
            self.k_hata.setText(str(e))

    def kur(self):
        a = self.secili
        if not a:
            return
        # -y yok: apt değişiklikleri gösterip onay ister
        terminalde_calistir(f"sudo apt-get install {shlex.quote(a.apt_paketi())}")


def main():
    os.umask(0o077)
    uyg = QApplication(sys.argv)
    uyg.setApplicationName(APP_ADI)
    uyg.setStyle("Fusion")
    uyg.setStyleSheet(STIL)
    if os.geteuid() == 0:
        QMessageBox.critical(None, APP_ADI, "Bu uygulamayı root olarak değil, kendi kullanıcınızla açın.")
        return 1
    p = Pencere()
    p.show()
    return uyg.exec()


if __name__ == "__main__":
    sys.exit(main())
