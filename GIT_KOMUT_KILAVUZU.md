# Git ile Uzak Repo Yükleme Talimatlari

Bu belge, Git komutları kullanarak projenizi GitHub'a yükleme adımlarını açıklar.

## Adım 1: Git'i Yükleyin

Git kurulumu tamamlandıktan sonra, Git Bash veya PowerShell açın.

## Adım 2: Git Repository Oluşturun

Proje klasörüne gidin ve Git repository'si oluşturun:

```
cd C:\Users\z003z07r\Desktop\deneme2
git init
```

## Adım 3: Dosyaları Ekleyin ve Commit Edin

```
git add .
git commit -m "İlk commit: Kalite Kontrol Uygulaması"
```

## Adım 4: GitHub'a Uzak Repo Olarak Bağlanın

```
git remote add origin https://github.com/emrglr96/deneme.git
```

## Adım 5: GitHub'a Push Edin

```
git push -u origin main
```

Eğer yukarıdaki komut hata verirse, aşağıdaki komutu deneyin:

```
git push -u origin master
```

## Adım 6: GitHub Kimlik Doğrulaması

GitHub kimlik doğrulaması için:
- GitHub kullanıcı adınızı girin
- Şifre yerine GitHub'dan oluşturduğunuz kişisel erişim token'ını kullanın

Kişisel erişim token'ı oluşturmak için:
1. GitHub'da sağ üst köşedeki profil resminize tıklayın ve "Settings" seçin
2. Sol menüden "Developer settings" seçin
3. Sol menüden "Personal access tokens" ve "Tokens (classic)" seçin
4. "Generate new token" ve "Generate new token (classic)" butonlarına tıklayın
5. Bir not girin ve "repo" iznini seçin
6. "Generate token" butonuna tıklayın
7. Oluşturulan token'ı kopyalayın ve güvenli bir yerde saklayın

## Otomatik Yükleme Betikleri

Bu repository'de iki otomatik yükleme betiği bulunmaktadır:
- `git_yukle.bat` (Windows için)
- `git_yukle.sh` (Bash/Linux için)

Bu betikleri çalıştırarak tüm adımları otomatik olarak gerçekleştirebilirsiniz.

Windows için:
```
git_yukle.bat
```

Bash/Linux için:
```
chmod +x git_yukle.sh
./git_yukle.sh
```

## Streamlit Cloud Deployment

GitHub'a yükleme tamamlandıktan sonra, Streamlit Cloud'a deploy etmek için:

1. https://share.streamlit.io/ adresine gidin
2. GitHub hesabınızla giriş yapın
3. "New app" butonuna tıklayın
4. Repository olarak "emrglr96/deneme" seçin
5. Main file olarak "app.py" seçin
6. "Deploy!" butonuna tıklayın

## Streamlit Cloud Secrets

Streamlit Cloud'da "Settings > Secrets" bölümünde, service_account.json dosyanızın içeriğini ekleyin.
