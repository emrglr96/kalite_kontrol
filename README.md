# Kalite Kontrol - Saha Giriş Uygulaması

Bu uygulama, sahada yapılan kalite kontrollerin girilmesi, fotoğraf yüklenmesi, tolerans kontrolü yapılması ve sonuçların Google Sheets'e kaydedilmesini sağlayan bir Streamlit web uygulamasıdır.

## Özellikler

- **Kullanıcı Girişi**: İsim ve ekip/bölüm bilgileri ile giriş
- **Sipariş & Ürün Bilgisi**: Sipariş numarası, ürün seri numarası, lokasyon girilmesi
- **Ölçüm & Tolerans Kontrolü**: Ölçüm değerleri ve tolerans sınırları girilerek otomatik OK/NG kontrolü
- **Fotoğraf Yükleme**: Kalite kontrol için fotoğraf yükleyebilme ve önizleme
- **Çoklu Ürün Kaydı**: Birden fazla ürünü aynı parti içinde kaydetme
- **Google Sheets Entegrasyonu**: Verileri Google Sheets'e otomatik kaydetme
- **Veri Dışa Aktarma**: Excel, CSV ve JSON formatlarında veri dışa aktarma
- **Geçmiş Kayıtlar**: Google Sheets'ten geçmiş kayıtları çekme ve filtreleme

## Kurulum

1. Python yüklü olmalıdır (3.7 veya üstü önerilir)

2. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install streamlit pandas gspread google-auth openpyxl
   ```

3. Google Sheets API erişimi için:
   - [Google Cloud Console](https://console.cloud.google.com/)'dan bir proje oluşturun
   - Google Sheets API'yi etkinleştirin
   - Servis hesabı oluşturun ve JSON anahtar dosyasını indirin
   - İndirilen dosyayı `service_account.json` adıyla uygulama klasörüne kaydedin
   - Google Sheets dökümanınızı servis hesabı e-postası ile paylaşın

## Kullanım

1. Uygulamayı başlatın:
   ```bash
   streamlit run app.py
   ```

2. Web tarayıcınızda uygulama açılacaktır (varsayılan olarak http://localhost:8501)

3. Sol menüden kullanıcı girişi yapın

4. Google Sheets ayarlarınızı girin (Sheet ID ve sayfa adı)

5. Sipariş bilgilerini, ölçümleri ve fotoğrafları ekleyin

6. "Bu Ürünü Kaydet & Diğerine Geç" butonu ile ürünleri kaydedin

7. "Partiyi Bitir & Kaydet" butonu ile tüm kayıtları Google Sheets'e gönderin ve dışa aktarın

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

## Not

Bu uygulama, HTML tabanlı Kalite Kontrol uygulamasının Streamlit versiyonudur. Streamlit'in sağladığı avantajlarla daha kolay kullanım ve sunucu tarafı entegrasyonu sağlar.
