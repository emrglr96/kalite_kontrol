#!/bin/bash
# Git Yükleme Betik Dosyası

# Geçerli dizine git
cd C:/Users/z003z07r/Desktop/deneme2

# Git reposu oluştur
echo "1. Git reposu oluşturuluyor..."
git init

# Dosyaları ekle
echo "2. Dosyalar ekleniyor..."
git add .

# İlk commit'i oluştur
echo "3. İlk commit oluşturuluyor..."
git commit -m "İlk commit: Kalite Kontrol Uygulaması"

# GitHub'a uzak repo olarak bağlan
echo "4. GitHub'a uzak repo olarak bağlanılıyor..."
git remote add origin https://github.com/emrglr96/deneme.git

# GitHub'a push et
echo "5. GitHub'a push ediliyor..."
echo "NOT: GitHub kullanıcı adı ve kişisel erişim token'ınızı girmeniz gerekecek."
git push -u origin main

# Eğer main branch'i tanınmadıysa master branch'ini dene
if [ $? -ne 0 ]; then
    echo "Branch adı 'main' olmayabilir, 'master' olarak deneniyor..."
    git push -u origin master
fi

echo ""
echo "İşlem tamamlandı! Reponuzu https://github.com/emrglr96/deneme adresinde görebilirsiniz."
echo "Streamlit Cloud'a giderek uygulamanızı deploy edebilirsiniz: https://share.streamlit.io/"
echo ""
