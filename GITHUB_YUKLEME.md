# GitHub'a Uzak Repo ile Yükleme Kılavuzu

Bu kılavuz, projenizi yerel bir Git reposundan GitHub'a yüklemeniz için adım adım talimatlar içerir.

## Ön Koşullar

1. Git yüklü olmalıdır. Yüklü değilse [Git İndirme Sayfası](https://git-scm.com/downloads)'ndan indirip yükleyebilirsiniz.
2. GitHub hesabınız olmalıdır. Hesabınız yoksa [GitHub Kayıt](https://github.com/signup) sayfasından oluşturabilirsiniz.

## GitHub'a Yükleme Adımları

### 1. Yerel Git Reposu Oluşturun

```powershell
# Proje klasörüne gidin
cd C:\Users\z003z07r\Desktop\deneme2

# Git reposu oluşturun
git init
```

### 2. .gitignore Dosyası Ekleyin

Hassas bilgileri içeren dosyaları (örneğin API anahtarları) dışarıda tutmak için bir `.gitignore` dosyası oluşturun:

```powershell
# .gitignore dosyası oluşturun
@"
# Gizli dosyaları hariç tutun
service_account.json
*.pyc
__pycache__/
.env
.venv/
venv/
ENV/
env/
.streamlit/secrets.toml

# Sistem dosyaları
.DS_Store
Thumbs.db
"@ | Out-File -FilePath ".gitignore" -Encoding utf8
```

### 3. Dosyalarınızı Commit Edin

```powershell
# Tüm dosyaları ekleyin
git add .

# İlk commit'i oluşturun
git commit -m "İlk commit: Kalite Kontrol Uygulaması"
```

### 4. GitHub'da Boş Repo Oluşturun

1. [GitHub](https://github.com/) sitesine giriş yapın
2. Sağ üst köşeden "+" simgesine tıklayıp "New repository" seçin
3. Repo adını girin: "kalite_kontrol" (veya istediğiniz bir isim)
4. "Initialize this repository with a README" seçeneğini **işaretlemeyin**
5. "Create repository" butonuna tıklayın

### 5. Yerel Reponuzu GitHub'a Bağlayın

```powershell
# Uzak repoyu ekleyin (KULLANICI_ADI kısmını GitHub kullanıcı adınızla değiştirin)
git remote add origin https://github.com/KULLANICI_ADI/kalite_kontrol.git

# Yerel repoyu GitHub'a gönderin
git push -u origin main
```

Eğer Git "main" branch'ini tanımazsa, aşağıdaki komutu kullanın:

```powershell
git push -u origin master
```

### 6. GitHub Kimlik Doğrulaması

İlk push işleminde GitHub kimlik bilgilerinizi girmeniz istenecektir. Güvenlik nedeniyle token kullanmanız önerilir:

1. GitHub'da [Personal Access Token](https://github.com/settings/tokens) oluşturun
2. "repo" izinlerini seçin
3. Oluşturduğunuz token'ı kopyalayın
4. Push sırasında şifre olarak bu token'ı kullanın

## Sorun Giderme

### Branch İsimleri

Eğer `git push` komutuyla hata alırsanız, aşağıdaki komutu kullanarak mevcut branch adını kontrol edin:

```powershell
git branch
```

Sonra doğru branch adını kullanarak push yapın:

```powershell
git push -u origin BRANCH_ADI
```

### Kimlik Doğrulama Hataları

Windows kimlik bilgileri yöneticisinde GitHub kimlik bilgilerinizi temizlemek için:

```powershell
cmdkey /delete:git:https://github.com
```

## Streamlit Cloud İçin Son Adımlar

1. GitHub'a başarıyla yükledikten sonra [Streamlit Cloud](https://share.streamlit.io/)'a gidin
2. "New app" butonuna tıklayın
3. GitHub reponuzu seçin ve app.py dosyasını belirtin
4. "Deploy!" butonuna tıklayın

Artık uygulamanız GitHub ile senkronize ve Streamlit Cloud üzerinde çalışır durumda olacaktır!
