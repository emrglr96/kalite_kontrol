# Kalite Kontrol - Saha Giriş uygulamasını çalıştırma scripti

# Gerekli paketleri kontrol et ve yükle
Write-Host "Gerekli paketler kontrol ediliyor ve yükleniyor..." -ForegroundColor Cyan

$packages = @("streamlit", "pandas", "openpyxl", "gspread", "google-auth")

foreach ($package in $packages) {
    try {
        $null = python -c "import $package"
        Write-Host "$package zaten yüklü" -ForegroundColor Green
    }
    catch {
        Write-Host "$package yükleniyor..." -ForegroundColor Yellow
        pip install $package
    }
}

# Uygulamayı çalıştır
Write-Host "`nKalite Kontrol - Saha Giriş uygulaması başlatılıyor..." -ForegroundColor Cyan
Write-Host "Uygulama tarayıcıda açılacak, lütfen bekleyin...`n" -ForegroundColor Cyan

streamlit run app.py
