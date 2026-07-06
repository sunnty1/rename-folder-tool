# 📂 Toplu Dosya ve Klasör İsim Değiştirici

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Karmaşık dosya arşivlerini, düzensiz indirilenleri veya büyük veri setlerini saniyeler içinde organize etmenizi sağlayan profesyonel bir konsol aracıdır. Excel tabanlı toplu yeniden adlandırma, otomatik kategori klasörleme ve güvenli önizleme sistemi ile dosya yönetimini hatasız hale getirir.

---

## ✨ Özellikler

* **📊 Excel Entegrasyonu:** `Eski İsim` ve `Yeni İsim` eşleştirmelerini içeren bir Excel dosyasından okuma yaparak binlerce dosyayı tek seferde yeniden adlandırır.
* **🧹 Akıllı İsim Temizleme:** Türkçe karakterleri (ç, ğ, vb.) dönüştürür ve işletim sistemi için geçersiz olan özel karakterleri otomatik temizler.
* **📁 Otomatik Klasör Organizasyonu:** Dosyaları uzantılarına göre (Görseller, Belgeler, Videolar vb.) otomatik olarak alt klasörlere ayırır.
* **🔍 Önizleme ve Onay Sistemi:** İşlem yapmadan önce değişikliklerin tam bir listesini konsolda gösterir ve onayınızı ister.
* **🛡️ Çakışma ve Hata Yönetimi:** Aynı isimde dosya varsa üzerine yazmaz, zaman damgası ekler. Olası hataları yakalar ve çökmeyi engeller.
* **📝 Detaylı Loglama:** Yapılan tüm başarılı/başarısız işlemleri `dosya_islemleri.log` dosyasına kaydeder.
* **🎨 Renkli Konsol Arayüzü:** Kullanıcı dostu ve okunabilir terminal çıktıları sunar.

---

## ⚙️ Gereksinimler ve Kurulum

Projeyi çalıştırmak için bilgisayarınızda **Python 3.8 veya üzeri** bir sürümün yüklü olması gerekmektedir. 

### 1. Projeyi Klonlayın
```bash
git clone [https://github.com/kullaniciadiniz/toplu-dosya-organizer.git](https://github.com/kullaniciadiniz/toplu-dosya-organizer.git)
cd toplu-dosya-organizer