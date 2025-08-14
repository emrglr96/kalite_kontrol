@echo off
echo Kalite Kontrol - Saha Giris uygulamasi baslatiliyor...
echo.
echo Uygulama tarayicida acilacak, lutfen bekleyin...
echo.
pip install streamlit pandas openpyxl gspread google-auth
streamlit run app.py
pause
