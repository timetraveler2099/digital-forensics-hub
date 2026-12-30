# Katkıda Bulunma Rehberi

**Adli Bilişim Merkezi** projesine katkıda bulunmak istediğiniz için teşekkürler!

## Yeni Bir Adli Bilişim Aracı Ekleme

Araçlar `app.py` içindeki `ARACLAR` listesinde `Arac(...)` veri sınıfı ile tanımlanır:

```python
Arac(
    id="arac_kimligi",
    ad="Görünen Ad",
    ikili="calistirilabilir_komut",
    kategori="Dosya & Metaveri",
    aciklama="Aracın ne işe yaradığına dair kısa ve anlaşılır açıklama.",
    ornekler=[
        ("Hazır komut etiketi", "calistirilabilir_komut --ornek dosya.bin"),
    ],
    gui=False,     # Grafik uygulama ise True
    sudo=False,    # Yönetici yetkisi gerektiriyorsa True
    paket="",      # apt paket adı ikili addan farklıysa belirtin
)
```

## Güvenlik İlkeleri

Pull Request açarken aşağıdaki temel ilkelerin korunduğundan emin olun:

1. **Ağ portu açılmamalıdır:** Uygulama tamamen yerel çalışır.
2. **Root olarak çalıştırılmamalıdır:** `sudo` gerektiren komutlar yalnızca kullanıcının gördüğü ve onayladığı terminal penceresinde çalışmalıdır.
3. **Otomatik onaysız paket kurulumu (`apt-get install -y`) yapılmamalıdır:** Kullanıcı kurulacak paketleri terminalde görüp kendisi onaylamalıdır.
4. **Hafif ve bağımlılıksız kalınmalıdır:** Yalnızca Python 3 standart kütüphanesi ve `PyQt6` kullanılır.

## Gönderim Adımları

1. Depoyu fork edin ve yeni bir dal oluşturun (`git checkout -b ozellik/yeni-arac`).
2. Değişikliklerinizi test edin (`python3 app.py`).
3. Açıklayıcı bir commit mesajı ile Pull Request açın.
