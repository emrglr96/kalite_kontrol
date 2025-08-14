# Kalite Kontrol - Saha Giriş Uygulaması Kullanım Kılavuzu

Bu doküman, Kalite Kontrol - Saha Giriş uygulamasının nasıl kurulup kullanılacağını adım adım açıklamaktadır.

## 1. Kurulum

### 1.1. Gerekli Yazılımlar

- **Python 3.7+**: https://www.python.org/downloads/
- **Gerekli Python Kütüphaneleri**: streamlit, pandas, gspread, google-auth, openpyxl

### 1.2. Kurulum Adımları

1. Uygulamayı bilgisayarınızda istediğiniz bir klasöre açın.

2. Gerekli kütüphaneleri terminal veya PowerShell üzerinden yükleyin:
   ```
   pip install streamlit pandas gspread google-auth openpyxl
   ```
   
   Not: Sağlanan `calistir.ps1` dosyası gerekli kütüphaneleri otomatik olarak kontrol eder ve eksik olanları yükler.

### 1.3. Google Sheets API Ayarları (Google Sheets entegrasyonu için)

1. [Google Cloud Console](https://console.cloud.google.com/) adresine gidin ve oturum açın.

2. Yeni bir proje oluşturun ve projeye bir ad verin.

3. Projenizde Google Sheets API'yi etkinleştirin:
   - Sol menüden "APIs & Services" > "Library" seçeneğine gidin
   - "Google Sheets API" aratın ve seçin
   - "Enable" butonuna tıklayın

4. Servis hesabı oluşturun:
   - Sol menüden "APIs & Services" > "Credentials" seçeneğine gidin
   - "Create Credentials" > "Service Account" seçin
   - Servis hesabı için bir ad ve açıklama girin, "Create and Continue" tıklayın
   - "Role" olarak "Editor" seçin ve "Continue" tıklayın
   - "Done" diyerek servis hesabı oluşturma işlemini tamamlayın

5. Servis hesabı için anahtar oluşturun:
   - Oluşturduğunuz servis hesabına tıklayın
   - "Keys" tabına geçin
   - "Add Key" > "Create new key" seçin
   - "JSON" formatını seçin ve "Create" tıklayın
   - JSON anahtar dosyası bilgisayarınıza indirilecektir
   - Bu dosyayı uygulamanın klasörüne `service_account.json` adıyla kopyalayın

6. Google Sheets dosyanızı hazırlayın:
   - Yeni bir Google Sheets dosyası oluşturun (veya mevcut birini kullanın)
   - Dosyanın "Share" düğmesine tıklayın
   - Servis hesabının e-posta adresini ekleyin (genellikle `something@project-id.iam.gserviceaccount.com` formatındadır)
   - Bu e-postaya "Editor" izni verin

7. Google Sheets ID'nizi alın:
   - Sheets dokümanınızın URL'sinden ID'yi alın
   - URL örneği: `https://docs.google.com/spreadsheets/d/BURAYA_SHEET_ID_GELIR/edit`
   - Bu ID'yi uygulama içinde kullanacaksınız

## 2. Uygulamayı Çalıştırma

### 2.1. Otomatik Çalıştırma

Uygulamayı çalıştırmak için `calistir.ps1` dosyasına çift tıklayın. Bu script gerekli kütüphaneleri kontrol edecek ve uygulamayı başlatacaktır.

### 2.2. Manuel Çalıştırma

Terminal veya PowerShell'de, uygulama klasörüne gidin ve şu komutu çalıştırın:

```
streamlit run app.py
```

Uygulama başlatıldığında web tarayıcınızda otomatik olarak açılacaktır (varsayılan: `http://localhost:8501`).

## 3. Kullanım Kılavuzu

### 3.1. Giriş Yapma

1. Sol menüdeki "Kullanıcı Girişi" formunu kullanarak giriş yapın:
   - Kullanıcı Adı (zorunlu)
   - Ekip/Bölüm (opsiyonel)
   - "Giriş Yap" butonuna tıklayın

### 3.2. Google Sheets Ayarları

1. Giriş yaptıktan sonra sol menüdeki "Google Sheets Ayarları" bölümünü açın:
   - Google Sheet ID: Dokümanınızın ID'sini girin
   - Sheet Adı: Veri saklanacak sayfa adını girin (ör. "Data")
   - Fotoğraf Gönderimi seçeneğini belirleyin
   - "Ayarları Kaydet" butonuna tıklayın

2. "Bağlantıyı Test Et" butonu ile bağlantınızı kontrol edin.

### 3.3. Ürün Kaydetme

1. "Form" sekmesinde sipariş ve ürün bilgilerini girin:
   - Sipariş No (zorunlu)
   - Ürün Sıra/Seri No
   - Lokasyon (opsiyonel)
   - Tarih

2. Ölçümleri girin:
   - "Satır Ekle" butonu ile yeni ölçüm satırları ekleyebilirsiniz
   - Her satır için Parametre, Birim, Değer, Min ve Maks tolerans değerlerini girin
   - Tolerans sınırları içindeyse otomatik olarak "OK", değilse "NG" gösterilir

3. Fotoğraf yükleyin (opsiyonel):
   - "Fotoğraf Ekle" bölümünden dosya seçin
   - Yüklenen fotoğraflar önizleme olarak gösterilir
   - İstenmeyen fotoğrafları "Sil" butonu ile kaldırabilirsiniz

4. Ürünü kaydedin:
   - "Bu Ürünü Kaydet & Diğerine Geç" butonuna tıklayın
   - Kayıt başarılıysa form temizlenir ve sağ tarafta ürün listenizde yeni ürün görünür

### 3.4. Parti İşlemleri

1. Birden fazla ürün kaydettikten sonra:
   - "Partiyi Bitir & Kaydet" butonu ile tüm kayıtları Google Sheets'e gönderebilirsiniz
   - Excel, CSV ve JSON formatlarında dışa aktarma seçenekleri sunulur
   - "Formu Sıfırla" butonu ile formu temizleyebilirsiniz
   - "Partiyi İptal Et" butonu ile mevcut partideki tüm ürünleri iptal edebilirsiniz

### 3.5. Kayıtları İnceleme

1. "Kayıtlar" sekmesinde:
   - Mevcut partideki tüm ürünleri tabloda görebilirsiniz
   - Verileri CSV veya Excel olarak indirebilirsiniz

2. "Geçmiş" sekmesinde:
   - Google Sheets'ten geçmiş kayıtları çekebilirsiniz
   - Sipariş No, Kullanıcı ve Tarih aralığı ile filtreleyebilirsiniz
   - Sonuçları CSV veya Excel olarak indirebilirsiniz

## 4. Sorun Giderme

### 4.1. Bağlantı Sorunları

- Google Sheets bağlantı sorunu yaşıyorsanız:
  - Servis hesabı JSON dosyasının `service_account.json` adıyla uygulama klasöründe olduğunu kontrol edin
  - Google Sheets dokümanınızın servis hesabı ile paylaşıldığını kontrol edin
  - Sheet ID'nin doğru girildiğini kontrol edin

### 4.2. Genel Hatalar

- Streamlit çalışmazsa:
  - Python'un doğru şekilde yüklü olduğunu kontrol edin
  - Gerekli kütüphanelerin yüklü olduğunu kontrol edin
  - Terminal veya PowerShell'de `pip list` komutu ile yüklü kütüphaneleri görebilirsiniz

## 5. Notlar

- Bu uygulama tamamen yerel olarak çalışır, verileriniz Google Sheets dışında herhangi bir yere gönderilmez.
- Fotoğrafların base64 formatında gönderimi Google Sheets'in hücre boyutu limitlerine takılabilir. Büyük boyutlu veya çok fazla fotoğraf yüklemesi durumunda "Fotoğraf Gönderimi" ayarını "Gönderme" olarak değiştirebilirsiniz.
