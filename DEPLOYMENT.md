# Streamlit Cloud Deployment için yapılması gerekenler

## 1. GitHub'a Kod Yükleme

GitHub reposuna kodunuzu yüklemek için GitHub Desktop adımları:

1. GitHub Desktop'u açın
2. "File" > "Clone repository" seçin
3. URL sekmesine tıklayın
4. URL: https://github.com/emrglr96/kalite_kontrol.git yazın
5. Local Path: Projenizin yerel konumu
6. "Clone" butonuna tıklayın
7. Değişiklikleri seçin
8. Commit mesajını yazın ve "Commit to main" tıklayın
9. "Push origin" tıklayarak GitHub'a yükleyin

## 2. Streamlit Cloud Deployment

1. https://share.streamlit.io/ adresine gidin
2. GitHub hesabınızla giriş yapın
3. "New app" butonuna tıklayın
4. Reponuzu seçin: emrglr96/kalite_kontrol
5. Branch: main
6. Main file path: app.py
7. "Deploy!" butonuna tıklayın

## 3. Google Sheets Entegrasyonu

Streamlit Cloud'da Google Sheets entegrasyonu için:

1. App sayfasında "Settings" menüsünü açın
2. "Secrets" seçeneğini seçin
3. Servis hesabı bilgilerini ekleyin:

```toml
[gcp_service_account]
type = "service_account"
project_id = "YOUR_PROJECT_ID"
private_key_id = "YOUR_PRIVATE_KEY_ID"
private_key = "-----BEGIN PRIVATE KEY-----\nYOUR_PRIVATE_KEY\n-----END PRIVATE KEY-----\n"
client_email = "YOUR_SERVICE_ACCOUNT_EMAIL"
client_id = "YOUR_CLIENT_ID"
auth_uri = "https://accounts.google.com/o/oauth2/auth"
token_uri = "https://oauth2.googleapis.com/token"
auth_provider_x509_cert_url = "https://www.googleapis.com/oauth2/v1/certs"
client_x509_cert_url = "https://www.googleapis.com/robot/v1/metadata/x509/YOUR_SERVICE_ACCOUNT_EMAIL"
```

4. "Save" butonuna tıklayın
