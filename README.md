<div align="center">

![Adli Bilişim Merkezi Kapak Görseli](docs/images/banner.jpg)

# Adli Bilişim Merkezi

**Kali Linux ve Debian/Ubuntu tabanlı sistemler için 33 temel adli bilişim aracını tek pencerede toplayan, hafif, yerel ve güvenli PyQt6 masaüstü başlatıcısı.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyQt6](https://img.shields.io/badge/GUI-PyQt6-41CD52?style=for-the-badge&logo=qt&logoColor=white)](https://riverbankcomputing.com/software/pyqt/)
[![Platform](https://img.shields.io/badge/Platform-Kali%20%7C%20Debian%20%7C%20Ubuntu-557C94?style=for-the-badge&logo=kalilinux&logoColor=white)](https://www.kali.org/)
[![Tools](https://img.shields.io/badge/Ara%C3%A7%20Say%C4%B1s%C4%B1-33%20Ara%C3%A7%20%2F%207%20Kategori-d2843c?style=for-the-badge)](#dahili-33-adli-bili%C5%9Fim-arac%C4%B1-katalo%C4%9Fu)
[![License: MIT](https://img.shields.io/badge/Lisans-MIT-5fd3a6?style=for-the-badge)](LICENSE)

[Özellikler](#-özellikler) • [Ekran Görüntüleri](#-arayüz-ve-ekran-görüntüleri) • [Kurulum](#-hızlı-kurulum) • [Kullanım](#-adım-adım-kullanım-rehberi) • [Araç Kataloğu](#dahili-33-adli-bilişim-aracı-kataloğu) • [Güvenlik Modeli](#-çalışma-mimarisi-ve-güvenlik-modeli)

</div>

---

## 🎯 Neden Adli Bilişim Merkezi?

Kali Linux ve benzeri güvenlik dağıtımlarında onlarca güçlü adli bilişim aracı (Sleuth Kit, Guymager, PhotoRec, ExifTool, Binwalk, YARA, RegRipper vb.) bulunur; ancak bu araçların doğru bayraklarını, paket adlarını ve kategorilerini her incelemede hatırlamak zaman alır.

**Adli Bilişim Merkezi**, tek bir hafif Python/PyQt6 betiği ile:
- Sisteminizde **hangi araçların kurulu, hangilerinin eksik** olduğunu anında tespit eder,
- **7 ana kategori altında 33 adli bilişim aracını** Türkçe açıklamalarıyla listeler,
- Her araç için **hazır, düzenlenebilir komut şablonları** sunar,
- Komutları doğrudan **etkileşimli terminalde** (veya GUI uygulamalarını doğrudan) çalıştırır,
- Eksik araçları tek tıkla `sudo apt-get install` üzerinden **onaylı** olarak kurmanıza yardımcı olur.

---

## ✨ Özellikler

| Özellik | Açıklama |
| :--- | :--- |
| **33 Hazır Adli Bilişim Aracı** | Disk imajlama, Sleuth Kit, dosya oyma (file carving), metaveri, hash, zararlı analiz ve Windows/tarayıcı yapıları tek çatı altında. |
| **Otomatik Durum Algılama** | `/usr/bin`, `/usr/sbin`, `/sbin` ve `$PATH` dizinlerini tarayarak her aracı **Kurulu** (yeşil) veya **Eksik** (amber) olarak işaretler. |
| **Anlık Arama & Filtreleme** | Araç adı, çalıştırılabilir komut adı, Türkçe açıklama, kategori ve kurulum durumuna (`Tümü` / `Kurulu` / `Eksik`) göre anında süzme. |
| **Hazır Komut Şablonları** | Her araç seçildiğinde kullanıma hazır örnek komutlar gelir; çalıştırmadan önce dosya/disk yolunu kutucuktan düzenleyebilirsiniz. |
| **Tek Tıkla Yardım (`--help`)** | CLI araçlarının yardım çıktısını doğrudan terminalde `less` ile açar. |
| **Onaylı Paket Kurulumu** | Kurulu olmayan araçlar için `Kur` düğmesi görünür; kurulum sonrası pencereye döndüğünüzde durum listesi **otomatik tazelenir**. |
| **Koyu Tema (Göz Yormayan Arayüz)** | Uzun adli inceleme oturumları için koyu lacivert/arduvaz (`#12171f`) ve amber (`#d2843c`) vurgulu sade tasarım. |
| **Sıfır Ağ Portu, Root Olmadan Çalışma** | Arka planda sunucu/port açmaz; `root` olarak başlatılmayı reddeder. |

---

## 🖼️ Arayüz ve Ekran Görüntüleri

### 1. Ana Ekran — Tüm Kategoriler ve Kurulum Durumu
Sol panelde 7 adli bilişim kategorisi, üstte anlık arama ve durum filtresi (`Tümü / Kurulu / Eksik`), ortada ise tüm araçların kısa açıklamaları ve sistemdeki kurulum durumları yer alır.

![Ana Ekran](docs/images/01-ana-ekran.png)

### 2. Araç Detay Kartı ve Hazır Komut Şablonları
Listeden herhangi bir araca tıklandığında alt bölümde detay kartı açılır. **Hazır komut** açılır menüsünden bir senaryo seçebilir, **Komut** alanını kendi delil dosyanıza göre düzenleyebilir, **Yardım** ile belgelerine bakabilir veya **Çalıştır** ile doğrudan başlatabilirsiniz.

![Araç Detay Kartı](docs/images/02-arac-detay.png)

### 3. Kategori Bazlı İnceleme (Örn. Dosya Sistemi — Sleuth Kit)
Sol menüden yalnızca ilgili inceleme aşamasına odaklanabilirsiniz (örneğin `fls`, `icat`, `fsstat`, `mactime`, `tsk_recover` ve `Autopsy`).

![Kategori Filtreleme](docs/images/03-kategori-sleuthkit.png)

### 4. Anlık Arama ve Grafik (GUI) Araç Başlatma
Üstteki arama çubuğuna `imaj`, `gps`, `silinmiş` veya bir araç adı yazdığınızda liste anında filtrelenir. `Guymager` ve `Autopsy` gibi grafik araçlar doğrudan kendi arayüzleriyle başlatılır.

![Arama ve Filtreleme](docs/images/04-arama-filtreleme.png)

---

## 🔒 Çalışma Mimarisi ve Güvenlik Modeli

Adli bilişim ortamlarında araç başlatıcısının kendisinin saldırı yüzeyi oluşturmaması kritik önemdedir. Uygulama kasıtlı olarak sade ve denetlenebilir tek bir Python dosyası (`app.py`) olarak tasarlanmıştır.

```mermaid
flowchart LR
    U["Kullanıcı (Normal Hesap)"] --> APP["Adli Bilişim Merkezi (PyQt6)\numask 0o077 • Root Reddi • Port Açmaz"]
    APP --> CHK["PATH & /sbin Kontrolü\n(Kurulu / Eksik)"]
    APP -->|"CLI Aracı veya Kur"| TERM["Sistem Terminali\n(x-terminal-emulator / qterminal)"]
    APP -->|"GUI Aracı (Guymager, Autopsy)"| GUI["Doğrudan Grafik Uygulama"]
    TERM -->|"sudo gerekiyorsa"| SUDO["Terminalde Parola İstemi\n(Uygulama parola tutmaz)"]
    TERM -->|"Eksik paketse"| APT["sudo apt-get install paket\n(-y yok, kullanıcı onayı gerekir)"]
```

### Temel Güvenlik Garantileri
- **Root olarak çalışmaz:** `os.geteuid() == 0` kontrolü ile root olarak açılmayı engeller.
- **Ağ portu açmaz:** Herhangi bir web sunucusu, API soketi veya telemetri bağlantısı yoktur.
- **Parola saklamaz / iletmez:** `sudo` gerektiren komutlar (ör. `dc3dd`, `ddrescue`, `chkrootkit`) kullanıcının gördüğü yerel terminalde açılır ve parolayı doğrudan sistem `sudo` istemi sorar.
- **Kısıtlı dosya izinleri:** Başlangıçta `os.umask(0o077)` uygular.
- **Onaysız paket yüklemez:** `Kur` düğmesi `apt-get install -y` **kullanmaz**; kurulacak bağımlılıkları terminalde gösterip açık onayınızı ister.

---

## 🚀 Hızlı Kurulum

### Gereksinimler
- **İşletim Sistemi:** Kali Linux, Debian, Ubuntu veya Debian tabanlı Linux dağıtımı
- **Python:** Python 3.10 veya üzeri
- **Arayüz Kütüphanesi:** `PyQt6` (`python3-pyqt6`)
- **Terminal:** `x-terminal-emulator` (Debian/Kali/Ubuntu varsayılanı) veya `qterminal`

### 1. PyQt6 Bağımlılığını Kurun
```bash
sudo apt-get update
sudo apt-get install -y python3-pyqt6
```
*(Alternatif olarak sanal ortamda pip ile kurmak isterseniz: `pip install -r requirements.txt`)*

### 2. Depoyu Klonlayın ve Kurulum Betiğini Çalıştırın
```bash
git clone https://github.com/muthisansiklopedi/adli-bilisim-merkezi.git
cd adli-bilisim-merkezi
./install.sh
```

> **Not:** `./install.sh` betiğini `sudo` ile **değil**, kendi normal kullanıcınızla çalıştırın. Betik:
> - Uygulamayı `~/.local/share/adli-bilisim/app.py` konumuna kopyalar,
> - Uygulama menüsüne (`~/.local/share/applications/adli-bilisim.desktop`) ekler,
> - Masaüstünüzde (`~/Desktop` veya `~/Masaüstü`) çift tıklanabilir kısayol oluşturur.

### Kurulum Yapmadan Doğrudan Çalıştırma
```bash
python3 app.py
```

### Kaldırma
```bash
./uninstall.sh
```
*(Kaldırma betiği yalnızca başlatıcıyı ve kısayolları siler; sisteminizdeki adli bilişim paketlerine dokunmaz.)*

---

## 📖 Adım Adım Kullanım Rehberi

1. **Başlatın:** Masaüstünüzdeki **Adli Bilişim Merkezi** simgesine çift tıklayın veya uygulama menüsünden açın.
2. **Aracı Bulun:**
   - Sol menüden bir kategori seçin (ör. *Dosya Kurtarma & Oyma*), **veya**
   - Üst arama çubuğuna ne yapmak istediğinizi yazın (ör. `silinmiş`, `gps`, `hash`, `registry`, `imaj`).
3. **Kurulum Durumunu Kontrol Edin:**
   - Sağ üstteki açılır menüden **Eksik** seçeneğini seçerek sisteminizde henüz yüklü olmayan araçları görebilirsiniz.
   - Eksik bir araca tıklayıp **Kur** düğmesine bastığınızda açılan terminalde `sudo apt-get install <paket>` çalışır. Kurulum bittikten sonra uygulama penceresine geri döndüğünüzde durum otomatik olarak **Kurulu** olur.
4. **Komutu Düzenleyin ve Çalıştırın:**
   - Alt karttaki **Hazır komut** listesinden senaryoyu seçin.
   - **Komut** alanındaki örnek yolları (`/dev/sdX`, `imaj.dd`, `resim.jpg`, `klasor/`) gerçek delil yollarınızla değiştirin.
   - **Çalıştır** düğmesine tıklayın. Terminal işlemi bitirdiğinde çıktıyı rahatça okuyabilmeniz için pencere hemen kapanmaz (`Kapatmak için bir tuşa basın...`).
5. **Parametreleri İnceleyin:** Aracın tüm bayraklarını görmek için **Yardım** düğmesine basın (`<araç> --help | less`).

---

## 🧰 Dahili 33 Adli Bilişim Aracı Kataloğu

### 1. Disk & İmaj Alma (6 Araç)

| Araç | Komut | APT Paketi | Yetki / Tip | Açıklama | Örnek Komut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Guymager** | `guymager` | `guymager` | GUI • `sudo` | Grafik disk imajlama aracı (`dd`/`E01` + doğrulama hash'i). | `guymager` |
| **dc3dd** | `dc3dd` | `dc3dd` | CLI • `sudo` | Hash doğrulamalı, ilerleme gösteren gelişmiş `dd`. | `sudo dc3dd if=/dev/sdX of=imaj.dd hash=sha256 log=imaj.log` |
| **dcfldd** | `dcfldd` | `dcfldd` | CLI • `sudo` | Anlık hash hesaplayan adli `dd` türevi. | `sudo dcfldd if=/dev/sdX of=imaj.dd hash=sha256 hashlog=imaj.hash` |
| **GNU ddrescue** | `ddrescue` | `gddrescue` | CLI • `sudo` | Hasarlı/okunamayan diskten azami veriyi kurtararak imaj alır. | `sudo ddrescue -d -r3 /dev/sdX imaj.dd imaj.map` |
| **EWF Araçları (E01)** | `ewfacquire` | `ewf-tools` | CLI • `sudo` | EnCase `E01` formatında sıkıştırmalı, doğrulamalı imaj alır. | `sudo ewfacquire /dev/sdX` |
| **mmls (bölüm tablosu)** | `mmls` | `sleuthkit` | CLI | Disk/imaj içindeki bölüm düzenini ve başlangıç sektörlerini listeler. | `mmls imaj.dd` |

### 2. Dosya Sistemi — Sleuth Kit (6 Araç)

| Araç | Komut | APT Paketi | Yetki / Tip | Açıklama | Örnek Komut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **fls (dosya listesi)** | `fls` | `sleuthkit` | CLI | Dosya ve dizinleri (silinmiş olanlar dahil) listeler. | `fls -r -p imaj.dd` / `fls -r -d imaj.dd` |
| **icat (dosya çıkar)** | `icat` | `sleuthkit` | CLI | Inode numarasından dosya içeriğini çıkarır. | `icat imaj.dd 12345 > kurtarilan.bin` |
| **fsstat** | `fsstat` | `sleuthkit` | CLI | Dosya sistemi türü, blok boyutu ve yapısını gösterir. | `fsstat imaj.dd` |
| **mactime (zaman çizelgesi)** | `mactime` | `sleuthkit` | CLI | `fls`/`ils` çıktısından MAC zaman damgası çizelgesi üretir. | `fls -r -m / imaj.dd > govde.txt && mactime -b govde.txt` |
| **tsk_recover** | `tsk_recover` | `sleuthkit` | CLI | İmajdaki ayrılmış/silinmiş dosyaları klasöre kurtarır. | `tsk_recover imaj.dd kurtarilan/` |
| **Autopsy** | `autopsy` | `autopsy` | GUI | Sleuth Kit için web tabanlı vaka yönetimi ve inceleme arayüzü. | `autopsy` |

### 3. Dosya Kurtarma & Oyma (7 Araç)

| Araç | Komut | APT Paketi | Yetki / Tip | Açıklama | Örnek Komut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PhotoRec** | `photorec` | `photorec` | CLI | Bozuk dosya sistemlerinde bile imza tabanlı etkileşimli kurtarma. | `photorec` |
| **TestDisk** | `testdisk` | `testdisk` | CLI | Kaybolan disk bölümlerini ve önyükleme kayıtlarını kurtarır. | `testdisk` |
| **Foremost** | `foremost` | `foremost` | CLI | Dosya başlık/altlık imzalarına göre veri oyma (file carving). | `foremost -i imaj.dd -o cikti/` |
| **Scalpel** | `scalpel` | `scalpel` | CLI | Yapılandırılabilir, yüksek hızlı dosya oyma aracı. | `scalpel imaj.dd -o cikti/` |
| **Magic Rescue** | `magicrescue` | `magicrescue` | CLI | Sihirli bayt kalıplarıyla aygıttan dosya kurtarır. | `magicrescue -r jpeg-jfif -d cikti/ imaj.dd` |
| **bulk_extractor** | `bulk_extractor` | `bulk-extractor` | CLI | Dosya sistemini ayrıştırmadan e-posta, URL, kart vb. çıkarır. | `bulk_extractor -o cikti/ imaj.dd` |
| **extundelete** | `extundelete` | `extundelete` | CLI • `sudo` | `ext3`/`ext4` dosya sistemlerinde silinmiş dosyaları kurtarır. | `sudo extundelete /dev/sdX1 --restore-all` |

### 4. Dosya & Metaveri (5 Araç)

| Araç | Komut | APT Paketi | Yetki / Tip | Açıklama | Örnek Komut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ExifTool** | `exiftool` | `exiftool` | CLI | Resim, belge ve medyadaki metaveriyi (GPS, cihaz, tarih) okur. | `exiftool resim.jpg` / `exiftool -gps:all -r klasor/` |
| **Binwalk** | `binwalk` | `binwalk` | CLI | İkili/firmware dosyalarındaki gömülü içerikleri tarar ve çıkarır. | `binwalk firmware.bin` / `binwalk -e firmware.bin` |
| **xxd (hex döküm)** | `xxd` | `xxd` | CLI | Dosyanın onaltılık (hex) dökümünü görüntüler. | `xxd -l 256 dosya.bin` |
| **strings** | `strings` | `binutils` | CLI | İkili dosyalardaki okunabilir metin dizilerini çıkarır. | `strings -n 6 dosya.bin` |
| **hexedit** | `hexedit` | `hexedit` | CLI | Terminalde dosyaları onaltılık olarak inceler ve düzenler. | `hexedit dosya.bin` |

### 5. Hash & Bütünlük (2 Araç)

| Araç | Komut | APT Paketi | Yetki / Tip | Açıklama | Örnek Komut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **md5deep/hashdeep** | `md5deep` | `md5deep` | CLI | Klasörleri özyinelemeli hash'ler ve bilinen kümelerle karşılaştırır. | `md5deep -r klasor/` / `hashdeep -r klasor/` |
| **sha256sum** | `sha256sum` | `coreutils` | CLI | Delil dosyasının SHA-256 bütünlük özetini hesaplar. | `sha256sum imaj.dd` |

### 6. Kötü Amaçlı Yazılım & Kural (3 Araç)

| Araç | Komut | APT Paketi | Yetki / Tip | Açıklama | Örnek Komut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **YARA** | `yara` | `yara` | CLI | Kural tabanlı kalıp eşleştirmeyle zararlı/gösterge (IOC) tarar. | `yara -r kurallar.yar klasor/` |
| **chkrootkit** | `chkrootkit` | `chkrootkit` | CLI • `sudo` | Sistemde bilinen rootkit izlerini kontrol eder. | `sudo chkrootkit` |
| **ClamAV (clamscan)** | `clamscan` | `clamav` | CLI | Dosya ve klasörleri antivirüs imzalarıyla tarar. | `clamscan -r --infected klasor/` |

### 7. Windows & Tarayıcı Yapıları (4 Araç)

| Araç | Komut | APT Paketi | Yetki / Tip | Açıklama | Örnek Komut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RegRipper** | `regripper` | `regripper` | CLI | Windows kayıt defteri (registry) kovanlarından adli veri çıkarır. | `regripper -r NTUSER.DAT -f ntuser` |
| **pasco (IE geçmişi)** | `pasco` | `pasco` | CLI | Internet Explorer `index.dat` geçmiş dosyalarını CSV'ye çevirir. | `pasco index.dat > gecmis.csv` |
| **Vinetto (Thumbs.db)** | `vinetto` | `vinetto` | CLI | Windows `Thumbs.db` küçük resim önbelleğinden görselleri çıkarır. | `vinetto -o cikti/ Thumbs.db` |
| **Dumpzilla** | `dumpzilla` | `dumpzilla` | CLI | Firefox profilinden geçmiş, çerez, indirme ve form verilerini çıkarır. | `dumpzilla ~/.mozilla/firefox/PROFIL.default` |

---

## ⚠️ Adli Bilişim İlkeleri ve Yasal Uyarı

- **Asıl delil üzerinde çalışmayın:** İncelemelerinizi her zaman orijinal medyanın yazma korumalı (write-blocker) bir kopyası / adli imajı (`dd`, `E01`) üzerinde gerçekleştirin.
- **Bütünlüğü doğrulayın:** İmaj alma öncesi ve sonrasında `sha256sum` veya `hashdeep` ile delil bütünlüğünü kayıt altına alın.
- **`/dev/sdX` yollarını mutlaka kontrol edin:** Disk imajlama komutlarını çalıştırmadan önce `lsblk` ile kaynak diski doğrulayın.
- **Yasal kullanım:** Bu araç seti yalnızca kendi sistemlerinizde, eğitim/laboratuvar ortamlarında veya açık yazılı yetkiye sahip olduğunuz adli incelemelerde kullanılmalıdır.

---

## 📁 Proje Yapısı

```text
adli-bilisim-merkezi/
├── app.py                     # Ana PyQt6 uygulaması (33 araç, 7 kategori)
├── install.sh                 # Yerel kullanıcı kurulum ve masaüstü kısayol betiği
├── uninstall.sh               # Temiz kaldırma betiği
├── adli-bilisim.desktop.in    # XDG masaüstü başlatıcı şablonu
├── requirements.txt           # Python bağımlılığı (PyQt6)
├── CONTRIBUTING.md            # Yeni araç ekleme ve katkı rehberi
├── LICENSE                    # MIT Lisansı
└── docs/
    └── images/
        ├── banner.jpg                  # Proje kapak görseli
        ├── 01-ana-ekran.png            # Ana pencere ekran görüntüsü
        ├── 02-arac-detay.png           # Araç detay ve hazır komut kartı
        ├── 03-kategori-sleuthkit.png   # Kategori filtresi görünümü
        └── 04-arama-filtreleme.png     # Anlık arama ve GUI aracı görünümü
```

---

## 🛠️ Sorun Giderme

- **`ModuleNotFoundError: No module named 'PyQt6'`:**
  `sudo apt-get install -y python3-pyqt6` komutunu çalıştırın.
- **`Terminal programı bulunamadı.` uyarısı:**
  Sistemde `x-terminal-emulator` veya `qterminal` tanımlı olmalıdır. `sudo update-alternatives --config x-terminal-emulator` ile varsayılan terminalinizi seçebilirsiniz.
- **Masaüstü kısayolu açılırken "Güvenilmiyor" uyarısı (XFCE/GNOME):**
  Kısayola sağ tıklayıp **"Başlatmaya İzin Ver / Allow Launching"** seçeneğini işaretleyin veya `chmod +x ~/Desktop/adli-bilisim.desktop` komutunu çalıştırın.

---

## 🤝 Katkıda Bulunma

Yeni adli bilişim araçları, hazır komut şablonları veya hata düzeltmeleri için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına göz atabilir ve Pull Request gönderebilirsiniz.

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.
