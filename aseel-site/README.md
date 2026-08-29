# ASEEL GROUP — Kurumsal Web Sitesi

`aseel.yavcode.net` sitesinin profesyonel, yeniden tasarlanmış statik HTML versiyonu.
Fuar konaklama ve kurumsal seyahat yönetimi teması üzerine kuruludur.

## Sayfalar
| Dosya | Sayfa |
|-------|-------|
| `index.html` | Anasayfa |
| `hakkimizda.html` | Hakkımızda |
| `hizmetler.html` | Hizmetler & Paketler |
| `fuarlar.html` | Fuar Konaklama + SSS |
| `galeri.html` | Galeri |
| `iletisim.html` | İletişim & Teklif Formu |

## Özellikler
- Tamamen statik — herhangi bir sunucu gerektirmez, çift tıkla açılır.
- Duyarlı (responsive) tasarım, mobil menü.
- Scroll ile içerik animasyonu ve sayaç efektleri (`assets/main.js`).
- Paylaşılan tasarım sistemi (`assets/style.css`) — kolay tema değişimi.
- Erişilebilir, hızlı yüklenen; dış görsel bağımlılığı yok (yalnızca Google Fonts).

## Çalıştırma
Dosyalar statiktir. Yerel önizleme için:

```bash
cd aseel-site
python3 -m http.server 8000
# tarayıcı: http://localhost:8000
```

## Notlar / Sonraki adımlar
- İletişim formu şu an **demo**dur; canlıda bir e-posta servisi veya CRM'e bağlanmalıdır.
- İçerik (marka adı, telefon, e-posta, adres, hizmet detayları) örnek/temsilîdir.
  Orijinal `aseel.yavcode.net` içeriği bu ortamda ağ politikası nedeniyle çekilemedi;
  gerçek metin ve görseller elde edildiğinde ilgili alanlar güncellenmelidir.
- Kurumsal görseller `galeri.html` içinde renk blokları ile temsil edilmiştir.
