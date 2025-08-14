param (
    [Parameter(Mandatory=$true)]
    [string]$Username,
    
    [Parameter(Mandatory=$true)]
    [string]$Token
)

# Bilgilendirme
Write-Host "GitHub'a yükleme işlemi başlatılıyor..." -ForegroundColor Green
Write-Host "Kullanıcı: $Username" -ForegroundColor Cyan
Write-Host "Token: $('*' * $Token.Length)" -ForegroundColor Cyan

# Portable Git'i indir
Write-Host "1. Portable Git indiriliyor..." -ForegroundColor Yellow
$portableGitUrl = "https://github.com/git-for-windows/git/releases/download/v2.42.0.windows.2/PortableGit-2.42.0.2-64-bit.7z.exe"
$portableGitPath = "$env:TEMP\PortableGit.exe"
Invoke-WebRequest -Uri $portableGitUrl -OutFile $portableGitPath -UseBasicParsing

# Portable Git'i çıkar
Write-Host "2. Portable Git çıkarılıyor..." -ForegroundColor Yellow
$portableGitDir = "$env:TEMP\PortableGit"
if (-not (Test-Path $portableGitDir)) {
    New-Item -ItemType Directory -Path $portableGitDir | Out-Null
}
Start-Process -FilePath $portableGitPath -ArgumentList "-o$portableGitDir", "-y" -Wait

# Git yolunu ayarla
$gitExe = "$portableGitDir\bin\git.exe"
if (-not (Test-Path $gitExe)) {
    Write-Host "Git çıkarma işlemi başarısız oldu!" -ForegroundColor Red
    exit 1
}

# Git global ayarlarını yap
Write-Host "3. Git ayarları yapılıyor..." -ForegroundColor Yellow
& $gitExe config --global user.name "$Username"
& $gitExe config --global user.email "$Username@users.noreply.github.com"

# Repo URL'si
$repoUrl = "https://github.com/emrglr96/deneme.git"
$repoUrlWithCreds = "https://$Username`:$Token@github.com/emrglr96/deneme.git"

# Proje klasörüne git
Set-Location "C:\Users\z003z07r\Desktop\deneme2"

# Git repository oluştur
Write-Host "4. Git repository oluşturuluyor..." -ForegroundColor Yellow
& $gitExe init

# .gitignore oluştur
Write-Host "5. .gitignore oluşturuluyor..." -ForegroundColor Yellow
@"
# Gizli dosyalar
service_account.json
.streamlit/secrets.toml

# Python
*.pyc
__pycache__/
*.py[cod]
*$py.class
.env
venv/
ENV/
env/

# Sistem dosyaları
.DS_Store
Thumbs.db
"@ | Out-File -FilePath ".gitignore" -Encoding utf8

# Dosyaları ekle
Write-Host "6. Dosyalar Git'e ekleniyor..." -ForegroundColor Yellow
& $gitExe add .

# Commit yap
Write-Host "7. İlk commit oluşturuluyor..." -ForegroundColor Yellow
& $gitExe commit -m "İlk commit: Kalite Kontrol Uygulaması"

# Remote ekle
Write-Host "8. Remote repository ekleniyor..." -ForegroundColor Yellow
& $gitExe remote add origin $repoUrlWithCreds

# Push yap
Write-Host "9. GitHub'a push yapılıyor..." -ForegroundColor Yellow
$pushResult = & $gitExe push -u origin master
if ($LASTEXITCODE -ne 0) {
    Write-Host "master branch bulunamadı, main olarak deneniyor..." -ForegroundColor Yellow
    & $gitExe push -u origin main
}

# Sonuç
Write-Host "`nİşlem tamamlandı!" -ForegroundColor Green
Write-Host "`nReponuzu şu adreste görebilirsiniz:" -ForegroundColor Cyan
Write-Host "https://github.com/emrglr96/deneme" -ForegroundColor Cyan
Write-Host "`nStreamlit Cloud'a deploy etmek için şu adrese gidin:" -ForegroundColor Cyan
Write-Host "https://share.streamlit.io/" -ForegroundColor Cyan

Write-Host "`nDevam etmek için bir tuşa basın..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
