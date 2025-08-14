# GitHub Desktop ile Projeyi GitHub'a Yükleme Kılavuzu

Bu kılavuz, GitHub Desktop kullanarak projenizi GitHub'a yüklemeniz için adım adım talimatlar içerir.

## Ön Koşullar

1. [GitHub Desktop](https://desktop.github.com/) yüklü olmalıdır.
2. GitHub hesabınız olmalıdır.

## GitHub Desktop ile Yükleme Adımları

### 1. GitHub Desktop'u Açın

GitHub Desktop uygulamasını açın ve GitHub hesabınızla giriş yapın.

### 2. Yerel Projeyi GitHub'a Ekleyin

1. "File > Add local repository" seçeneğini tıklayın
2. `C:\Users\z003z07r\Desktop\deneme2` klasörünü seçin
3. Eğer Git repository bulunmadığına dair bir uyarı alırsanız, "create a repository" seçeneğini tıklayın

### 3. Repository Oluşturun

1. "Name" kısmında "deneme" olarak bırakın
2. "Description" kısmını doldurabilirsiniz (opsiyonel)
3. "Local path" kısmında `C:\Users\z003z07r\Desktop\deneme2` olduğundan emin olun
4. "Initialize this repository with a README" seçeneğini İŞARETLEMEYİN
5. ".gitignore" menüsünden "Python" seçin
6. "License" kısmını isterseniz seçin (örn: MIT)
7. "Create repository" butonuna tıklayın

### 4. İlk Commit Yapın

1. Sol taraftaki değişiklik listesini kontrol edin
2. Hassas dosyaların (örn: service_account.json) seçili olmadığından emin olun
3. "Summary" kısmına "İlk commit: Kalite Kontrol Uygulaması" yazın
4. "Commit to main" butonuna tıklayın

### 5. GitHub'a Publish Edin

1. "Publish repository" butonuna tıklayın
2. "Name" kısmında "deneme" olarak bırakın
3. "Keep this code private" seçeneğini tercihlerinize göre ayarlayın
4. "Organization" menüsünde "emrglr96" (GitHub kullanıcı adınız) seçili olduğundan emin olun
5. "Publish repository" butonuna tıklayın

### 6. Hassas Bilgileri Koruma (Önemli!)

Projenizdeki hassas dosyalar hakkında bir not:
- service_account.json dosyası GİZLİ kalmalı ve GitHub'a YÜKLENMEMELİ
- .streamlit/secrets.toml dosyası GİZLİ kalmalı ve GitHub'a YÜKLENMEMELİ

Bu dosyaların GitHub'a yüklenmediğinden emin olmak için:
1. GitHub Desktop'ta ilgili dosyalar seçili ise SEÇİMİ KALDIRIN
2. .gitignore dosyasının bu dosyaları içerdiğinden emin olun

## Streamlit Cloud Deployment

1. GitHub'a başarıyla yükledikten sonra [Streamlit Cloud](https://share.streamlit.io/)'a gidin
2. GitHub hesabınızla giriş yapın
3. "New app" butonuna tıklayın
4. Repository olarak "emrglr96/deneme" seçin
5. Main file olarak "app.py" seçin
6. "Advanced settings" kısmında Python versiyonunu ve gereken gizli değerleri ayarlayın
7. "Deploy!" butonuna tıklayın

## Google Sheets Entegrasyonu için Secret Ayarları

Streamlit Cloud'da "Settings > Secrets" bölümünde, aşağıdaki bilgileri JSON formatında ekleyin:

```json
{
  "type": "service_account",
  "project_id": "PROJE_ID",
  "private_key_id": "OZEL_ANAHTAR_ID",
  "private_key": "-----BEGIN PRIVATE KEY-----\nOZEL_ANAHTAR\n-----END PRIVATE KEY-----\n",
  "client_email": "EMAIL@ADRES.iam.gserviceaccount.com",
  "client_id": "CLIENT_ID",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/EMAIL%40ADRES.iam.gserviceaccount.com",
  "universe_domain": "googleapis.com"
}
```

Bu bilgileri service_account.json dosyanızdan alabilirsiniz.
