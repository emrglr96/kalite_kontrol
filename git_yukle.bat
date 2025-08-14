@echo off
echo Kalite Kontrol Uygulamasini GitHub'a Yukleme
echo ---------------------------------------

cd C:\Users\z003z07r\Desktop\deneme2

echo 1. Git reposu olusturuluyor...
git init

echo 2. Dosyalar ekleniyor...
git add .

echo 3. Ilk commit olusturuluyor...
git commit -m "Ilk commit: Kalite Kontrol Uygulamasi"

echo 4. GitHub'a uzak repo olarak baglaniyor...
git remote add origin https://github.com/emrglr96/deneme.git

echo 5. GitHub'a push ediliyor...
echo NOT: GitHub kullanici adi ve kisisel erisim token'inizi girmeniz gerekecek.
git push -u origin main

if %ERRORLEVEL% NEQ 0 (
    echo Branch adi 'main' olmayabilir, 'master' olarak deneniyor...
    git push -u origin master
)

echo.
echo Islem tamamlandi! Reponuzu https://github.com/emrglr96/deneme adresinde gorebilirsiniz.
echo Streamlit Cloud'a giderek uygulamanizi deploy edebilirsiniz: https://share.streamlit.io/
echo.
pause
