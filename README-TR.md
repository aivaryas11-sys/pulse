# PulseLink — İlk geliştirme paketi

Bağımsız bir PC → Android titreşim kontrolü prototipi.

## Bu pakette çalışan ilk temel
- Windows masaüstü paneli (Python/Tkinter)
- Aynı Wi-Fi ağında telefona komut sunan yerel HTTP sunucusu
- Hazır titreşim desenleri ve döngü başlat/durdur
- Android tarafında ön plan servisi ve titreşim uygulama iskeleti

## Gereksinimler
- Windows 10/11
- Python 3.10+
- Android Studio, JDK 17 ve Android SDK (Android projesini derlemek için)
- Telefon ve bilgisayar aynı Wi-Fi ağında

## Windows'u çalıştırma
1. ZIP'i çıkarın.
2. `desktop` klasöründe terminal açın.
3. `python pulselink.py` komutunu çalıştırın.
4. Panelde görünen yerel IP ve eşleştirme kodunu Android uygulamasına girin.

İlk çalıştırmada Windows Güvenlik Duvarı Python için özel ağ erişimi sorabilir.
Yalnızca güvendiğiniz özel ağda izin verin. Modeminizde port yönlendirme yapmayın.

## Android
`android` klasörünü Android Studio ile açın. Gradle senkronizasyonundan sonra APK oluşturun.
Uygulamada PC adresi ve kodunu girip bağlanın, ardından servisi başlatın.

## Şu anki sınırlar
Bu bir başlangıç prototipidir; henüz bilgisayar sesini yakalayıp analiz etmez.
Bir sonraki geliştirme adımı Windows WASAPI loopback ses yakalama ve bas/orta/tiz analizidir.
Android üretici pil yönetimi arka plan servisini durdurabilir. Kesintisiz çalışma garanti edilemez.
Titreşim şiddeti değil, darbelerin süresi ve aralıkları kontrol edilir.

## GitHub üzerinden APK oluşturma

1. Bu klasörün tamamını bir GitHub deposuna yükle. `android` klasörü ve `.github/workflows/android-apk.yml` aynı depo kökünde bulunmalı.
2. GitHub deposunda **Actions** sekmesini aç.
3. Soldaki **Build PulseLink Android APK** iş akışını seç.
4. **Run workflow** düğmesine basıp tekrar **Run workflow** ile başlat. Android dosyalarında değişiklik yapıp gönderdiğinde de otomatik çalışır.
5. İşlem tamamlanınca ilgili çalıştırmanın sayfasındaki **Artifacts** bölümünden `PulseLink-debug-apk` dosyasını indir.
6. İnen ZIP dosyasını aç. İçindeki `app-debug.apk` dosyasını Android telefona aktar ve kur.

Bu iş akışı imzalı mağaza sürümü değil, test amaçlı debug APK üretir. Telefonda kurulum için Android'in dış kaynaklardan uygulama yükleme izni gerekebilir. İlk kurulumda yalnızca kendi oluşturduğun APK'yı kullan.
