@echo off
:: GitHub'a yükleme batch dosyası
echo Kalite Kontrol Uygulamasini GitHub'a Yukleme (Portable Git ile)
echo ------------------------------------------------------

:: Kullanıcı bilgilerini al
set /p username=GitHub kullanici adinizi girin: 
set /p token=GitHub kisisel erisim token'inizi girin: 

:: İlerleme mesajı
echo.
echo GitHub'a yukleme islemi baslatiliyor...
echo Kullanici: %username%
echo Token: %token:~0,4%***********

:: Portable Git'i indir
echo.
echo 1. Portable Git indiriliyor...
powershell -Command "Invoke-WebRequest -Uri 'https://github.com/git-for-windows/git/releases/download/v2.42.0.windows.2/PortableGit-2.42.0.2-64-bit.7z.exe' -OutFile '%TEMP%\PortableGit.exe'"

:: Portable Git'i kur
echo.
echo 2. Portable Git kuruluyor...
mkdir "%TEMP%\PortableGit" 2>nul
"%TEMP%\PortableGit.exe" -o"%TEMP%\PortableGit" -y

:: Git yolunu ayarla
set GITPATH=%TEMP%\PortableGit\bin

:: Git global ayarlarını yap
echo.
echo 3. Git ayarlari yapiliyor...
"%GITPATH%\git.exe" config --global user.name "%username%"
"%GITPATH%\git.exe" config --global user.email "%username%@users.noreply.github.com"

:: Repo URL'si
set REPO_URL=https://github.com/emrglr96/kalite_kontrol.git
set REPO_URL_CREDS=https://%username%:%token%@github.com/emrglr96/kalite_kontrol.git

:: Git repository oluştur
echo.
echo 4. Git repository olusturuluyor...
"%GITPATH%\git.exe" init

:: .gitignore oluştur
echo.
echo 5. .gitignore dosyasi olusturuluyor...
(
echo # Gizli dosyalar
echo service_account.json
echo .streamlit/secrets.toml
echo.
echo # Python
echo *.pyc
echo __pycache__/
echo *.py[cod]
echo *$py.class
echo .env
echo venv/
echo ENV/
echo env/
echo.
echo # Sistem dosyalari
echo .DS_Store
echo Thumbs.db
) > .gitignore

:: Dosyaları ekle
echo.
echo 6. Dosyalar Git'e ekleniyor...
"%GITPATH%\git.exe" add .

:: Commit yap
echo.
echo 7. Ilk commit olusturuluyor...
"%GITPATH%\git.exe" commit -m "Ilk commit: Kalite Kontrol Uygulamasi"

:: Remote ekle
echo.
echo 8. Remote repository ekleniyor...
"%GITPATH%\git.exe" remote remove origin 2>nul
"%GITPATH%\git.exe" remote add origin "%REPO_URL_CREDS%"

:: Push yap
echo.
echo 9. GitHub'a push yapiliyor...
"%GITPATH%\git.exe" push -u origin master
if %ERRORLEVEL% NEQ 0 (
    echo master branch bulunamadi, main olarak deneniyor...
    "%GITPATH%\git.exe" push -u origin main
)

:: Sonuç
echo.
echo Islem tamamlandi!
echo.
echo Reponuzu su adreste gorebilirsiniz:
echo https://github.com/emrglr96/kalite_kontrol
echo.
echo Streamlit Cloud'a deploy etmek icin su adrese gidin:
echo https://share.streamlit.io/
echo.
pause
