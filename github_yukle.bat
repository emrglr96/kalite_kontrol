@echo off
echo Kalite Kontrol Uygulamasini GitHub'a Yukleme Yardimcisi
echo ------------------------------------------------------

echo Git yolu kontrol ediliyor...
where git >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Git bulunamadi. Lutfen Git'i yukleyin: https://git-scm.com/download/win
    echo Yukledikten sonra bu betiği tekrar calistirin.
    pause
    exit /b
)

echo.
echo Git kurulu bulundu, devam ediliyor...
echo.

echo 1. Git reposu olusturuluyor...
git init

echo.
echo 2. .gitignore dosyasi olusturuluyor...
(
echo # Gizli dosyalari haric tutun
echo service_account.json
echo *.pyc
echo __pycache__/
echo .env
echo .venv/
echo venv/
echo ENV/
echo env/
echo .streamlit/secrets.toml
echo.
echo # Sistem dosyalari
echo .DS_Store
echo Thumbs.db
) > .gitignore

echo.
echo 3. Dosyalar Git'e ekleniyor...
git add .

echo.
echo 4. Ilk commit yapiliyor...
git commit -m "Ilk commit: Kalite Kontrol Uygulamasi"

echo.
echo 5. GitHub'a yuklemek icin kullanici bilgilerini ayarlama...
set /p username=GitHub kullanici adinizi girin: 
set /p reponame=GitHub repo adini girin (varsayilan: kalite_kontrol): 
if "%reponame%"=="" set reponame=kalite_kontrol

echo.
echo 6. Uzak repo GitHub'a baglaniyor...
git remote add origin https://github.com/%username%/%reponame%.git

echo.
echo 7. GitHub'a yukleniyor...
git push -u origin main
if %ERRORLEVEL% NEQ 0 (
    echo Ana branch "main" degil gibi gorunuyor, "master" olarak tekrar deneniyor...
    git push -u origin master
)

echo.
echo Islem tamamlandi!
echo.
echo Simdi Streamlit Cloud'a giderek uygulamanizi deploy edebilirsiniz:
echo https://share.streamlit.io/
echo.
echo HATIRLATMA: Streamlit Cloud'da secrets.toml dosyasini ayarlamayi unutmayin!
echo.

pause
