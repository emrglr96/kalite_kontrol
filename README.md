# Kalite Kontrol - Saha Giriş Uygulaması

Bu uygulama, sahada yapılan kalite kontrollerin girilmesi, fotoğraf yüklenmesi, tolerans kontrolü yapılması ve sonuçların Google Sheets'e kaydedilmesini sağlayan bir Streamlit web uygulamasıdır.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://kalite-kontrol.streamlit.app/)

## Özellikler

- **Kullanıcı Girişi**: İsim ve ekip/bölüm bilgileri ile giriş
- **Sipariş & Ürün Bilgisi**: Sipariş numarası, ürün seri numarası, lokasyon girilmesi
- **Ölçüm & Tolerans Kontrolü**: Ölçüm değerleri ve tolerans sınırları girilerek otomatik OK/NG kontrolü
- **Fotoğraf Yükleme**: Kalite kontrol için fotoğraf yükleyebilme ve önizleme
- **Çoklu Ürün Kaydı**: Birden fazla ürünü aynı parti içinde kaydetme
- **Google Sheets Entegrasyonu**: Verileri Google Sheets'e otomatik kaydetme
- **Veri Dışa Aktarma**: Excel, CSV ve JSON formatlarında veri dışa aktarma
- **Geçmiş Kayıtlar**: Google Sheets'ten geçmiş kayıtları çekme ve filtreleme

## Demo

Uygulamayı [Streamlit Cloud](https://kalite-kontrol.streamlit.app/) üzerinde test edebilirsiniz.

## Kurulum

### Yerel Kurulum

1. Python yüklü olmalıdır (3.7 veya üstü önerilir)

2. Repoyu klonlayın:
   ```bash
   git clone https://github.com/emrglr96/kalite_kontrol.git
   cd kalite_kontrol
   ```

3. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

4. Google Sheets API erişimi için:
   - [Google Cloud Console](https://console.cloud.google.com/)'dan bir proje oluşturun
   - Google Sheets API'yi etkinleştirin
   - Servis hesabı oluşturun ve JSON anahtar dosyasını indirin
   - İndirilen dosyayı `service_account.json` adıyla uygulama klasörüne kaydedin
   - Google Sheets dökümanınızı servis hesabı e-postası ile paylaşın

5. Uygulamayı başlatın:
   ```bash
   streamlit run app.py
   ```

### Streamlit Cloud Deployment

1. GitHub'a reponuzu yükleyin
2. [Streamlit Cloud](https://share.streamlit.io/)'a gidin
3. "New app" butonu ile uygulamanızı deploy edin
4. Google Sheets entegrasyonu için Secrets bölümüne servis hesabı bilgilerini ekleyin

Detaylı adımlar için `DEPLOYMENT.md` dosyasına bakabilirsiniz.

## Kullanım

1. Web tarayıcınızda uygulama açılacaktır (yerel kurulumda http://localhost:8501)
2. Sol menüden kullanıcı girişi yapın
3. Google Sheets ayarlarınızı girin (Sheet ID ve sayfa adı)
4. Sipariş bilgilerini, ölçümleri ve fotoğrafları ekleyin
5. "Bu Ürünü Kaydet & Diğerine Geç" butonu ile ürünleri kaydedin
6. "Partiyi Bitir & Kaydet" butonu ile tüm kayıtları Google Sheets'e gönderin ve dışa aktarın

## Google Sheets Entegrasyonu

Uygulama, aşağıdaki sütunlara sahip bir Google Sheets sayfası oluşturur:

- batchId (Parti ID)
- orderNo (Sipariş No)
- serialNo (Ürün No)
- location (Lokasyon)
- ts (Tarih/Saat)
- user (Kullanıcı)
- param (Parametre)
- unit (Birim)
- value (Değer)
- min (Min Tolerans)
- max (Maks Tolerans)
- ok (Sonuç OK/NG)
- itemOk (Ürün Durumu)
- photos (Fotoğraflar)

Google Sheets entegrasyonu için Apps Script örneği `google_sheets_integration.py` dosyasında bulunmaktadır.

## Ekran Görüntüleri

![Kullanıcı Girişi](https://raw.githubusercontent.com/emrglr96/kalite_kontrol/main/screenshots/login.png)
![Form](https://raw.githubusercontent.com/emrglr96/kalite_kontrol/main/screenshots/form.png)
![Geçmiş Kayıtlar](https://raw.githubusercontent.com/emrglr96/kalite_kontrol/main/screenshots/history.png)

## Lisans

MIT

## Not

Bu uygulama, HTML tabanlı Kalite Kontrol uygulamasının Streamlit versiyonudur. Streamlit'in sağladığı avantajlarla daha kolay kullanım ve sunucu tarafı entegrasyonu sağlar.
