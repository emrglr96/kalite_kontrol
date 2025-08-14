# Git yüklü mü kontrol et
$gitExists = $null -ne (Get-Command git -ErrorAction SilentlyContinue)

if (-not $gitExists) {
    Write-Host "Git bulunamadi. Git'i yuklemeniz gerekiyor." -ForegroundColor Red
    Write-Host "Git'i https://git-scm.com/download/win adresinden indirebilirsiniz." -ForegroundColor Yellow
    Write-Host "Yukledikten sonra PowerShell'i yeniden baslatip bu scripti tekrar calistirin." -ForegroundColor Yellow
    pause
    exit
}

Write-Host "Git kurulu bulundu, devam ediliyor..." -ForegroundColor Green

# Mevcut klasörde Git reposu oluştur
Write-Host "1. Git reposu olusturuluyor..." -ForegroundColor Cyan
git init

# .gitignore dosyası oluştur
Write-Host "2. .gitignore dosyasi olusturuluyor..." -ForegroundColor Cyan
@"
# Gizli dosyalari haric tut
service_account.json
*.pyc
__pycache__/
.env
.venv/
venv/
ENV/
env/
.streamlit/secrets.toml

# Sistem dosyalari
.DS_Store
Thumbs.db
"@ | Out-File -FilePath ".gitignore" -Encoding utf8

# Dosyaları Git'e ekle
Write-Host "3. Dosyalar Git'e ekleniyor..." -ForegroundColor Cyan
git add .

# İlk commit'i oluştur
Write-Host "4. Ilk commit yapiliyor..." -ForegroundColor Cyan
git commit -m "Ilk commit: Kalite Kontrol Uygulamasi"

# GitHub bilgilerini ayarla
Write-Host "5. GitHub bilgileri ayarlaniyor..." -ForegroundColor Cyan
$username = "emrglr96"
$reponame = "deneme"
Write-Host "GitHub kullanıcı adı: $username" -ForegroundColor Green
Write-Host "GitHub repo adı: $reponame" -ForegroundColor Green

# Uzak repoyu ekle
Write-Host "6. Uzak repo GitHub'a baglaniyor..." -ForegroundColor Cyan
git remote add origin "https://github.com/emrglr96/deneme.git"

# GitHub'a push yap
Write-Host "7. GitHub'a yukleniyor..." -ForegroundColor Cyan
git push -u origin main

if ($LASTEXITCODE -ne 0) {
    Write-Host "Ana branch 'main' degil gibi gorunuyor, 'master' olarak tekrar deneniyor..." -ForegroundColor Yellow
    git push -u origin master
}

Write-Host "`nIslem tamamlandi!" -ForegroundColor Green
Write-Host "`nSimdi Streamlit Cloud'a giderek uygulamanizi deploy edebilirsiniz:" -ForegroundColor Cyan
Write-Host "https://share.streamlit.io/" -ForegroundColor Cyan
Write-Host "`nHATIRLATMA: Streamlit Cloud'da secrets.toml dosyasini ayarlamayi unutmayin!" -ForegroundColor Yellow

pause
