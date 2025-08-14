import streamlit as st
import pandas as pd
import numpy as np
import base64
import io
from datetime import datetime
import uuid
import json
import os

# Google Sheets entegrasyonu için
try:
    import gspread
    from google.oauth2.service_account import Credentials
    GSHEET_AVAILABLE = True
except ImportError:
    GSHEET_AVAILABLE = False

# --- Sayfa Yapılandırması ---
st.set_page_config(
    page_title="Kalite Kontrol – Saha Giriş",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CSS Stilleri ---
st.markdown("""
<style>
    .main {
        background-color: #0b1020;
        color: #e7ecff;
    }
    .stApp {
        background: linear-gradient(120deg, #0b1020, #0b142a 40%, #0e1733);
    }
    .card {
        background-color: #121936;
        border: 1px solid #1e2a57;
        border-radius: 16px;
        padding: 20px;
        margin: 10px 0;
    }
    .stButton button {
        border: 1px solid #1e2a57;
        background-color: #0f1a3d;
        color: #e7ecff;
        border-radius: 12px;
    }
    .stButton button:hover {
        background-color: #122055;
    }
    .accent-button button {
        background: linear-gradient(135deg, #6ea8fe, #8be9c7);
        color: #0a122a;
        border: none;
        font-weight: 600;
    }
    .danger-button button {
        background-color: #2a0f18;
        border: 1px solid #7a1e31;
        color: #ff98a4;
    }
    .ghost-button button {
        background-color: transparent;
        border: 1px dashed #1e2a57;
        color: #9aa4c3;
    }
    .ok-pill {
        background-color: rgba(46,204,113,0.12);
        color: #b3ffd3;
        border: 1px solid rgba(46,204,113,0.3);
        border-radius: 999px;
        padding: 2px 8px;
        display: inline-block;
    }
    .ng-pill {
        background-color: rgba(255,107,107,0.12);
        color: #ffc7c7;
        border: 1px solid rgba(255,107,107,0.35);
        border-radius: 999px;
        padding: 2px 8px;
        display: inline-block;
    }
    .warn-pill {
        background-color: rgba(243,201,105,0.12);
        color: #ffe4a3;
        border: 1px solid rgba(243,201,105,0.35);
        border-radius: 999px;
        padding: 2px 8px;
        display: inline-block;
    }
    .hint {
        font-size: 12px;
        color: #9aa4c3;
    }
    .stDataFrame {
        background-color: #121936;
    }
    .footer {
        text-align: center;
        margin-top: 20px;
        font-size: 12px;
        color: #9aa4c3;
    }
    div[data-testid="stVerticalBlock"] {
        gap: 0.5rem;
    }
    section[data-testid="stSidebar"] {
        background-color: #121936;
    }
    section[data-testid="stSidebar"] button {
        width: 100%;
    }
    div.stTabs button {
        background-color: transparent;
        color: #e7ecff;
    }
    div.stTabs button[aria-selected="true"] {
        background-color: #1e2a57;
    }
</style>
""", unsafe_allow_html=True)

# --- Oturum Durumu Ayarları ---
def initialize_session_state():
    if "user" not in st.session_state:
        st.session_state.user = None
    
    if "current_items" not in st.session_state:
        st.session_state.current_items = []
        
    if "current_rows" not in st.session_state:
        st.session_state.current_rows = []
        
    if "current_photos" not in st.session_state:
        st.session_state.current_photos = []
        
    if "gsheet_settings" not in st.session_state:
        st.session_state.gsheet_settings = {
            "endpoint": "",
            "api_key": "",
            "photo_mode": "urls",
            "sheet_id": "",
            "sheet_name": "Data"
        }

initialize_session_state()

# --- Helper Functions ---
def generate_uid():
    return str(uuid.uuid4())[:13]

def normalize_num(value):
    if value is None:
        return None
    
    # Virgülü noktaya çevir, boşlukları temizle
    if isinstance(value, str):
        value = value.replace(',', '.').strip()
        
    try:
        return float(value)
    except (ValueError, TypeError):
        return None

def check_ok(value, min_val, max_val):
    """Ölçüm değeri tolerans aralığında mı kontrol et"""
    value = normalize_num(value)
    min_val = normalize_num(min_val)
    max_val = normalize_num(max_val)
    
    if value is None or min_val is None or max_val is None:
        return None
        
    return min_val <= value <= max_val

# --- Google Sheets Entegrasyonu ---
def connect_to_gsheet():
    """Google Sheets bağlantısı için"""
    if not GSHEET_AVAILABLE:
        st.error("gspread ve google-auth-oauthlib kütüphaneleri yüklü değil! 'pip install gspread google-auth-oauthlib' komutunu çalıştırın.")
        return None
        
    try:
        # Önce Streamlit Cloud secrets kontrolü yap
        if 'gcp_service_account' in st.secrets:
            st.success("Streamlit Cloud servis hesabı bulundu!")
            creds = Credentials.from_service_account_info(
                st.secrets["gcp_service_account"],
                scopes=["https://www.googleapis.com/auth/spreadsheets"]
            )
        else:
            # Yerel dosya kontrolü
            credentials_file = "service_account.json"
            
            if not os.path.exists(credentials_file):
                st.warning(f"{credentials_file} bulunamadı. Google Sheets entegrasyonu çalışmayacak. Lütfen Google Cloud Console'dan indirdiğiniz servis hesabı anahtarını bu dosya adıyla kaydedin veya Streamlit Cloud'da secret olarak tanımlayın.")
                return None
            
            creds = Credentials.from_service_account_file(
                credentials_file,
                scopes=["https://www.googleapis.com/auth/spreadsheets"]
            )
        
        client = gspread.authorize(creds)
        return client
    except Exception as e:
        st.error(f"Google Sheets bağlantısı hatası: {str(e)}")
        return None

def append_to_gsheet(data_rows):
    """Google Sheets'e veri ekle"""
    if not st.session_state.gsheet_settings["sheet_id"]:
        st.error("Google Sheet ID girilmemiş!")
        return False
        
    client = connect_to_gsheet()
    if not client:
        return False
        
    try:
        sheet = client.open_by_key(st.session_state.gsheet_settings["sheet_id"])
        worksheet_name = st.session_state.gsheet_settings["sheet_name"] or "Data"
        
        try:
            worksheet = sheet.worksheet(worksheet_name)
        except:
            worksheet = sheet.add_worksheet(title=worksheet_name, rows=1000, cols=20)
        
        # Başlık satırı ekleyelim (yoksa)
        if worksheet.row_count == 0:
            headers = ['batchId', 'orderNo', 'serialNo', 'location', 'ts', 'user', 'param', 'unit', 'value', 'min', 'max', 'ok', 'itemOk', 'photos']
            worksheet.append_row(headers)
            
        # Verileri ekleyelim
        worksheet.append_rows(data_rows)
        return True
    except Exception as e:
        st.error(f"Google Sheets'e veri eklenirken hata: {str(e)}")
        return False

def fetch_from_gsheet():
    """Google Sheets'ten veri çek"""
    if not st.session_state.gsheet_settings["sheet_id"]:
        st.warning("Google Sheet ID girilmemiş! Geçmiş kayıtlar görüntülenemez.")
        return pd.DataFrame()
        
    client = connect_to_gsheet()
    if not client:
        return pd.DataFrame()
        
    try:
        sheet = client.open_by_key(st.session_state.gsheet_settings["sheet_id"])
        worksheet_name = st.session_state.gsheet_settings["sheet_name"] or "Data"
        
        try:
            worksheet = sheet.worksheet(worksheet_name)
            records = worksheet.get_all_records()
            if not records:
                return pd.DataFrame()
                
            return pd.DataFrame(records)
        except gspread.exceptions.WorksheetNotFound:
            st.info(f"'{worksheet_name}' adlı sayfa bulunamadı. İlk kayıtta otomatik oluşturulacaktır.")
            return pd.DataFrame()
            
    except Exception as e:
        st.error(f"Google Sheets'ten veri çekerken hata: {str(e)}")
        return pd.DataFrame()

# --- Kullanıcı Girişi ve Sidebar ---
def show_sidebar():
    with st.sidebar:
        st.title("Kalite Kontrol")
        
        if st.session_state.user:
            st.success(f"Giriş yapıldı: {st.session_state.user['name']}")
            
            with st.expander("🧑 Kullanıcı Bilgileri"):
                st.write(f"**Kullanıcı:** {st.session_state.user['name']}")
                if st.session_state.user['team']:
                    st.write(f"**Ekip:** {st.session_state.user['team']}")
                
                if st.button("Çıkış Yap", key="logout"):
                    st.session_state.user = None
                    st.experimental_rerun()
                    
            with st.expander("⚙️ Google Sheets Ayarları"):
                st.text_input("Google Sheet ID", 
                             key="sheet_id_input", 
                             value=st.session_state.gsheet_settings["sheet_id"],
                             help="Google Sheets döküman ID'si. URL'den alabilirsiniz: https://docs.google.com/spreadsheets/d/BURAYA_SHEET_ID_GELIR/edit")
                             
                st.text_input("Sheet Adı", 
                             key="sheet_name_input",
                             value=st.session_state.gsheet_settings["sheet_name"],
                             help="Google Sheets içindeki sayfa adı. Belirtmezseniz 'Data' kullanılır.")
                             
                photo_mode = st.radio("Fotoğraf Gönderimi", 
                                     ["urls", "none"],
                                     format_func=lambda x: "Base64 (küçük kopyalar)" if x == "urls" else "Gönderme",
                                     index=0 if st.session_state.gsheet_settings["photo_mode"] == "urls" else 1)
                                     
                if st.button("Ayarları Kaydet", key="save_sheet_settings"):
                    st.session_state.gsheet_settings["sheet_id"] = st.session_state.sheet_id_input
                    st.session_state.gsheet_settings["sheet_name"] = st.session_state.sheet_name_input
                    st.session_state.gsheet_settings["photo_mode"] = photo_mode
                    st.success("Ayarlar kaydedildi!")
                    
                if st.button("Bağlantıyı Test Et", key="test_sheet_connection"):
                    if connect_to_gsheet():
                        st.success("Bağlantı başarılı!")
                    else:
                        st.error("Bağlantı başarısız!")
                
            st.write("---")
                
            # Mevcut parti bilgisi
            if st.session_state.current_items:
                st.info(f"Mevcut partide {len(st.session_state.current_items)} ürün var.")
        else:
            with st.form("login_form"):
                st.subheader("Kullanıcı Girişi")
                username = st.text_input("Kullanıcı Adı", placeholder="ör. ahmet")
                team = st.text_input("Ekip / Bölüm (opsiyonel)", placeholder="ör. Kalite")
                submitted = st.form_submit_button("Giriş Yap")
                
                if submitted:
                    if not username:
                        st.error("Kullanıcı adı zorunludur!")
                    else:
                        st.session_state.user = {"name": username, "team": team}
                        st.experimental_rerun()

# --- Ölçüm Satırları ---
def add_measurement_row(param="", unit="", value=None, min_val=None, max_val=None):
    """Yeni bir ölçüm satırı ekle"""
    st.session_state.current_rows.append({
        "param": param,
        "unit": unit,
        "value": value,
        "min": min_val,
        "max": max_val
    })

def clear_measurement_rows():
    """Tüm ölçüm satırlarını temizle"""
    st.session_state.current_rows = []

# --- Form Sıfırlama ---
def reset_form():
    """Form verilerini sıfırla"""
    if "order_no" in st.session_state:
        st.session_state.order_no = ""
    if "serial_no" in st.session_state:
        st.session_state.serial_no = ""
    if "location" in st.session_state:
        st.session_state.location = ""
    
    st.session_state.current_rows = []
    st.session_state.current_photos = []
    
    # Eğer ilk defa çalıştırılıyorsa, örnek bir satır ekleyelim
    if len(st.session_state.current_rows) == 0:
        add_measurement_row("Örnek Parametre", "mm", None, 0, 100)

# --- Ürün Kayıtları ---
def save_current_as_item():
    """Mevcut formu ürün olarak kaydet"""
    order_no = st.session_state.order_no
    serial_no = st.session_state.serial_no
    location = st.session_state.location
    
    if not order_no:
        st.error("Sipariş No zorunlu!")
        return False
        
    # Ölçümleri topla
    measures = []
    for row in st.session_state.current_rows:
        param = row["param"]
        unit = row["unit"]
        value = normalize_num(row["value"])
        min_val = normalize_num(row["min"])
        max_val = normalize_num(row["max"])
        
        measures.append({
            "param": param,
            "unit": unit,
            "value": value,
            "min": min_val,
            "max": max_val,
            "ok": check_ok(value, min_val, max_val)
        })
    
    # Fotoğrafları topla
    photos = st.session_state.current_photos.copy()
    
    # Ürün nesnesini oluştur
    item = {
        "item_id": generate_uid(),
        "order_no": order_no,
        "serial_no": serial_no,
        "location": location,
        "ts": datetime.now().isoformat(),
        "user": st.session_state.user["name"],
        "measures": measures,
        "photos": photos
    }
    
    # Genel ürün durumunu belirle (tüm ölçümler OK ise OK, değilse NG)
    if measures:
        item["ok"] = all(m["ok"] for m in measures if m["ok"] is not None)
    else:
        item["ok"] = None
    
    # Ürünü ekle
    st.session_state.current_items.append(item)
    
    # Seri numarasını arttır
    try:
        serial_num = int(serial_no)
        st.session_state.serial_no = str(serial_num + 1)
    except:
        pass
    
    # Form verilerini temizle (sipariş no hariç)
    st.session_state.location = ""
    st.session_state.current_rows = []
    st.session_state.current_photos = []
    
    # Yeni bir örnek satır ekle
    add_measurement_row("Örnek Parametre", "mm", None, 0, 100)
    
    return True

def finish_batch():
    """Partiyi bitir ve Google Sheets'e kaydet"""
    if not st.session_state.current_items:
        st.error("Partide kayıtlı ürün yok!")
        return False
        
    # Parti bilgisi oluştur
    batch = {
        "batch_id": generate_uid(),
        "order_no": st.session_state.current_items[0]["order_no"],
        "user": st.session_state.user["name"],
        "ts": datetime.now().isoformat(),
        "items": st.session_state.current_items
    }
    
    # Google Sheets için düz satırlar oluştur
    flat_rows = []
    for item in batch["items"]:
        if item["measures"] and len(item["measures"]) > 0:
            for m in item["measures"]:
                photos_str = "|".join([p["name"] for p in item["photos"]]) if item["photos"] else ""
                flat_rows.append([
                    batch["batch_id"],
                    item["order_no"],
                    item["serial_no"],
                    item["location"],
                    item["ts"],
                    item["user"],
                    m["param"],
                    m["unit"],
                    m["value"],
                    m["min"],
                    m["max"],
                    m["ok"],
                    item["ok"],
                    photos_str
                ])
        else:
            photos_str = "|".join([p["name"] for p in item["photos"]]) if item["photos"] else ""
            flat_rows.append([
                batch["batch_id"],
                item["order_no"],
                item["serial_no"],
                item["location"],
                item["ts"],
                item["user"],
                None,
                None,
                None,
                None,
                None,
                None,
                item["ok"],
                photos_str
            ])
    
    # Google Sheets'e gönder
    if st.session_state.gsheet_settings["sheet_id"]:
        success = append_to_gsheet(flat_rows)
        if success:
            st.success("Kayıtlar Google Sheets'e başarıyla gönderildi!")
        else:
            st.error("Google Sheets'e gönderme başarısız!")
            return False
    
    # JSON ve CSV indir
    df = pd.DataFrame(flat_rows, columns=[
        'batch_id', 'order_no', 'serial_no', 'location', 'ts', 'user',
        'param', 'unit', 'value', 'min', 'max', 'ok', 'item_ok', 'photos'
    ])
    
    # İndirme düğmeleri göster
    st.download_button(
        "📄 CSV İndir",
        df.to_csv(index=False).encode('utf-8'),
        f"kalite_kontrol_{batch['order_no']}_{batch['batch_id']}.csv",
        "text/csv",
        key="download_csv"
    )
    
    # Excel
    excel_buffer = io.BytesIO()
    df.to_excel(excel_buffer, index=False, engine='openpyxl')
    excel_data = excel_buffer.getvalue()
    
    st.download_button(
        "📊 Excel İndir",
        excel_data,
        f"kalite_kontrol_{batch['order_no']}_{batch['batch_id']}.xlsx",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key="download_excel"
    )
    
    # JSON
    json_data = {
        "meta": {
            "batch_id": batch["batch_id"],
            "order_no": batch["order_no"],
            "user": batch["user"],
            "ts": batch["ts"],
            "item_count": len(batch["items"])
        },
        "rows": df.to_dict(orient="records")
    }
    
    st.download_button(
        "🔄 JSON İndir",
        json.dumps(json_data, indent=2, ensure_ascii=False),
        f"kalite_kontrol_{batch['order_no']}_{batch['batch_id']}.json",
        "application/json",
        key="download_json"
    )
    
    # Partiyi temizle
    st.session_state.current_items = []
    reset_form()
    
    return True

# --- Ana Uygulama ---
def main():
    # GitHub bilgisi göster
    st.markdown("""
    <div style="position: fixed; bottom: 10px; right: 10px; z-index: 1000; opacity: 0.7;">
    <a href="https://github.com/emrglr96/kalite_kontrol" target="_blank" style="text-decoration: none; color: #9aa4c3; font-size: 12px;">
    GitHub Repo</a>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar göster
    show_sidebar()
    
    # Kullanıcı girişi yapılmamışsa ana ekranı gösterme
    if not st.session_state.user:
        st.title("Kalite Kontrol – Saha Giriş")
        st.write("Lütfen sol menüden giriş yapın.")
        return
    
    # Ana sayfa
    st.title("Saha Kalite Kontrol")
    
    # Sekmeler
    tabs = st.tabs(["📝 Form", "📊 Kayıtlar", "📚 Geçmiş"])
    
    with tabs[0]:  # Form sekmesi
        col1, col2 = st.columns([2, 1])
        
        with col1:
            with st.container():
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.subheader("Sipariş & Ürün Bilgileri")
                
                col_a, col_b = st.columns(2)
                with col_a:
                    st.text_input("Sipariş No *", key="order_no", placeholder="ör. SO-2025-001")
                with col_b:
                    st.text_input("Ürün Sıra / Seri", key="serial_no", placeholder="ör. 1 / 20")
                
                col_c, col_d = st.columns(2)
                with col_c:
                    st.text_input("Lokasyon (ops.)", key="location", placeholder="ör. Hat-2 / Saha-A")
                with col_d:
                    st.date_input("Tarih", value=datetime.now(), key="date")
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Ölçümler
                st.markdown('<div class="card">', unsafe_allow_html=True)
                
                col_e, col_f, col_g = st.columns([3, 1, 1])
                with col_e:
                    st.subheader("Ölçümler")
                with col_f:
                    add_row_button = st.button("Satır Ekle", key="add_row")
                with col_g:
                    clear_rows_button = st.button("Satırları Temizle", key="clear_rows")
                
                st.markdown('<div class="hint">Değer girildiğinde tolerans kontrolü otomatik yapılır. Ondalıklar için nokta veya virgül kullanabilirsiniz.</div>', unsafe_allow_html=True)
                
                if add_row_button:
                    add_measurement_row()
                    
                if clear_rows_button:
                    if st.session_state.current_rows:
                        st.session_state.current_rows = []
                        add_measurement_row("Örnek Parametre", "mm", None, 0, 100)
                
                # Eğer hiç satır yoksa, bir örnek satır ekle
                if not st.session_state.current_rows:
                    add_measurement_row("Örnek Parametre", "mm", None, 0, 100)
                
                # Ölçüm satırlarını göster
                for i, row in enumerate(st.session_state.current_rows):
                    col_param, col_unit, col_value, col_min, col_max, col_result, col_del = st.columns([2, 1, 1, 1, 1, 1, 0.5])
                    
                    with col_param:
                        param = st.text_input("Parametre", key=f"param_{i}", value=row["param"], placeholder="ör. Genişlik")
                        row["param"] = param
                        
                    with col_unit:
                        unit = st.text_input("Birim", key=f"unit_{i}", value=row["unit"], placeholder="mm")
                        row["unit"] = unit
                        
                    with col_value:
                        value = st.number_input("Değer", key=f"value_{i}", value=normalize_num(row["value"]) if normalize_num(row["value"]) is not None else 0.0, format="%.3f", step=0.001)
                        row["value"] = value
                        
                    with col_min:
                        min_val = st.number_input("Min", key=f"min_{i}", value=normalize_num(row["min"]) if normalize_num(row["min"]) is not None else 0.0, format="%.3f", step=0.001)
                        row["min"] = min_val
                        
                    with col_max:
                        max_val = st.number_input("Maks", key=f"max_{i}", value=normalize_num(row["max"]) if normalize_num(row["max"]) is not None else 100.0, format="%.3f", step=0.001)
                        row["max"] = max_val
                    
                    with col_result:
                        ok = check_ok(value, min_val, max_val)
                        if ok is None:
                            st.markdown('<span class="warn-pill">Eksik</span>', unsafe_allow_html=True)
                        elif ok:
                            st.markdown('<span class="ok-pill">OK</span>', unsafe_allow_html=True)
                        else:
                            st.markdown('<span class="ng-pill">NG</span>', unsafe_allow_html=True)
                    
                    with col_del:
                        if st.button("❌", key=f"del_{i}"):
                            st.session_state.current_rows.pop(i)
                            st.experimental_rerun()
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Fotoğraflar
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.subheader("Fotoğraflar")
                
                uploaded_files = st.file_uploader("Fotoğraf Ekle", accept_multiple_files=True, type=["jpg", "jpeg", "png"], key="photo_upload")
                
                if uploaded_files:
                    for file in uploaded_files:
                        # Dosya içeriğini base64'e çevir
                        bytes_data = file.read()
                        base64_data = base64.b64encode(bytes_data).decode()
                        
                        # Fotoğrafı kaydet
                        st.session_state.current_photos.append({
                            "name": file.name,
                            "dataUrl": f"data:image/{file.type.split('/')[-1]};base64,{base64_data}"
                        })
                
                # Mevcut fotoğrafları göster
                if st.session_state.current_photos:
                    photo_cols = st.columns(4)
                    
                    for i, photo in enumerate(st.session_state.current_photos):
                        col_idx = i % 4
                        with photo_cols[col_idx]:
                            st.image(photo["dataUrl"], width=150, caption=photo["name"])
                            if st.button("Sil", key=f"del_photo_{i}"):
                                st.session_state.current_photos.pop(i)
                                st.experimental_rerun()
                
                if st.session_state.current_photos:
                    if st.button("Tüm Fotoğrafları Temizle"):
                        st.session_state.current_photos = []
                        st.experimental_rerun()
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Form butonları
                st.markdown('<div class="card">', unsafe_allow_html=True)
                col_btn1, col_btn2, col_btn3, col_btn4 = st.columns(4)
                
                with col_btn1:
                    st.markdown('<div class="accent-button">', unsafe_allow_html=True)
                    if st.button("Bu Ürünü Kaydet & Diğerine Geç", key="save_item"):
                        if save_current_as_item():
                            st.success("Ürün kaydedildi! Yeni ürün girişi için form hazır.")
                            st.experimental_rerun()
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                with col_btn2:
                    if st.button("Partiyi Bitir & Kaydet", key="finish_batch"):
                        if finish_batch():
                            st.success("Parti kaydedildi ve dışa aktarıldı!")
                            st.experimental_rerun()
                            
                with col_btn3:
                    st.markdown('<div class="ghost-button">', unsafe_allow_html=True)
                    if st.button("Formu Sıfırla", key="reset_form"):
                        reset_form()
                        st.experimental_rerun()
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                with col_btn4:
                    st.markdown('<div class="danger-button">', unsafe_allow_html=True)
                    if st.button("Partiyi İptal Et", key="cancel_batch"):
                        st.session_state.current_items = []
                        reset_form()
                        st.success("Parti iptal edildi!")
                        st.experimental_rerun()
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                st.markdown('<p class="hint">Her ürün için <em>Bu Ürünü Kaydet</em> butonuna basın. Tüm ürünler bittiğinde <em>Partiyi Bitir</em> ile kaydedebilirsiniz.</p>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
        with col2:
            # Mevcut partideki ürünler
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("Partideki Ürünler")
            
            if not st.session_state.current_items:
                st.info("Henüz ürün eklenmedi.")
            else:
                for i, item in enumerate(st.session_state.current_items):
                    with st.expander(f"Ürün #{i+1}: {item['order_no']} - {item['serial_no'] or 'Seri No Yok'}"):
                        st.write(f"**Sipariş No:** {item['order_no']}")
                        st.write(f"**Ürün Sıra/Seri:** {item['serial_no'] or '-'}")
                        st.write(f"**Lokasyon:** {item['location'] or '-'}")
                        st.write(f"**Tarih:** {item['ts']}")
                        st.write(f"**Kullanıcı:** {item['user']}")
                        
                        if item["measures"]:
                            st.write("**Ölçümler:**")
                            measures_data = []
                            for m in item["measures"]:
                                ok_text = "OK" if m["ok"] else "NG" if m["ok"] == False else "Eksik"
                                measures_data.append({
                                    "Parametre": m["param"],
                                    "Birim": m["unit"],
                                    "Değer": m["value"],
                                    "Min": m["min"],
                                    "Maks": m["max"],
                                    "Sonuç": ok_text
                                })
                            st.dataframe(pd.DataFrame(measures_data), hide_index=True)
                        
                        if item["photos"]:
                            st.write(f"**Fotoğraf Sayısı:** {len(item['photos'])}")
                        
                        overall_status = item["ok"]
                        if overall_status is None:
                            st.markdown('<span class="warn-pill">Eksik</span>', unsafe_allow_html=True)
                        elif overall_status:
                            st.markdown('<span class="ok-pill">OK</span>', unsafe_allow_html=True)
                        else:
                            st.markdown('<span class="ng-pill">NG</span>', unsafe_allow_html=True)
                
                st.info(f"Toplam {len(st.session_state.current_items)} ürün")
                
                # OK/NG özeti
                ok_count = sum(1 for i in st.session_state.current_items if i["ok"] is True)
                ng_count = sum(1 for i in st.session_state.current_items if i["ok"] is False)
                missing = sum(1 for i in st.session_state.current_items if i["ok"] is None)
                
                if ok_count + ng_count > 0:
                    ok_percent = ok_count / (ok_count + ng_count) * 100
                    st.write(f"**OK:** {ok_count} ({ok_percent:.1f}%)")
                    st.write(f"**NG:** {ng_count}")
                    
                if missing > 0:
                    st.write(f"**Eksik:** {missing}")
                    
            st.markdown('</div>', unsafe_allow_html=True)
            
    
    with tabs[1]:  # Kayıtlar sekmesi
        # Mevcut parti ve ürünleri tablo olarak göster
        st.subheader("Mevcut Parti")
        
        if not st.session_state.current_items:
            st.info("Henüz ürün eklenmedi.")
        else:
            # Ürün verilerini düz tablo haline getir
            flat_data = []
            for item in st.session_state.current_items:
                if item["measures"] and len(item["measures"]) > 0:
                    for m in item["measures"]:
                        status = "OK" if m["ok"] else "NG" if m["ok"] == False else "Eksik"
                        flat_data.append({
                            "Sipariş No": item["order_no"],
                            "Ürün No": item["serial_no"],
                            "Lokasyon": item["location"],
                            "Tarih": item["ts"],
                            "Kullanıcı": item["user"],
                            "Parametre": m["param"],
                            "Birim": m["unit"],
                            "Değer": m["value"],
                            "Min": m["min"],
                            "Maks": m["max"],
                            "Sonuç": status,
                            "Ürün Durumu": "OK" if item["ok"] else "NG" if item["ok"] == False else "Eksik",
                            "Fotoğraf Sayısı": len(item["photos"])
                        })
                else:
                    flat_data.append({
                        "Sipariş No": item["order_no"],
                        "Ürün No": item["serial_no"],
                        "Lokasyon": item["location"],
                        "Tarih": item["ts"],
                        "Kullanıcı": item["user"],
                        "Parametre": "-",
                        "Birim": "-",
                        "Değer": "-",
                        "Min": "-",
                        "Maks": "-",
                        "Sonuç": "-",
                        "Ürün Durumu": "OK" if item["ok"] else "NG" if item["ok"] == False else "Eksik",
                        "Fotoğraf Sayısı": len(item["photos"])
                    })
            
            df = pd.DataFrame(flat_data)
            st.dataframe(df, hide_index=True, use_container_width=True)
            
            # Dışa aktarma butonları
            col1, col2 = st.columns(2)
            
            with col1:
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    "📄 CSV İndir",
                    csv,
                    "kalite_kontrol_mevcut_parti.csv",
                    "text/csv"
                )
                
            with col2:
                excel_buffer = io.BytesIO()
                df.to_excel(excel_buffer, index=False, engine='openpyxl')
                excel_data = excel_buffer.getvalue()
                
                st.download_button(
                    "📊 Excel İndir",
                    excel_data,
                    "kalite_kontrol_mevcut_parti.xlsx",
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
                
    with tabs[2]:  # Geçmiş sekmesi
        st.subheader("Geçmiş Kayıtlar (Google Sheets)")
        
        # Filtreler
        col1, col2, col3 = st.columns(3)
        
        with col1:
            filter_order = st.text_input("Sipariş No ile Filtrele", key="filter_order", placeholder="ör. SO-2025-001")
        
        with col2:
            filter_user = st.text_input("Kullanıcı ile Filtrele", key="filter_user", placeholder="ör. ahmet")
            
        with col3:
            filter_date_start = st.date_input("Başlangıç Tarihi", key="filter_date_start", value=None)
            filter_date_end = st.date_input("Bitiş Tarihi", key="filter_date_end", value=None)
            
        # Veriyi çek
        if st.button("Kayıtları Getir", key="fetch_records"):
            with st.spinner("Veriler getiriliyor..."):
                df = fetch_from_gsheet()
                
                if df.empty:
                    st.info("Kayıt bulunamadı veya Google Sheets bağlantısı kurulamadı.")
                else:
                    # Filtreleri uygula
                    if filter_order:
                        df = df[df["orderNo"].str.contains(filter_order, na=False, case=False)]
                        
                    if filter_user:
                        df = df[df["user"].str.contains(filter_user, na=False, case=False)]
                        
                    if filter_date_start:
                        df["ts"] = pd.to_datetime(df["ts"])
                        df = df[df["ts"].dt.date >= filter_date_start]
                        
                    if filter_date_end:
                        if "ts" not in df or not pd.api.types.is_datetime64_any_dtype(df["ts"]):
                            df["ts"] = pd.to_datetime(df["ts"])
                        df = df[df["ts"].dt.date <= filter_date_end]
                    
                    if df.empty:
                        st.info("Filtrelere uygun kayıt bulunamadı.")
                    else:
                        # Özet istatistikler
                        batch_count = df["batchId"].nunique()
                        item_count = df[["batchId", "serialNo"]].drop_duplicates().shape[0]
                        
                        col_stat1, col_stat2, col_stat3 = st.columns(3)
                        with col_stat1:
                            st.metric("Toplam Parti", batch_count)
                        with col_stat2:
                            st.metric("Toplam Ürün", item_count)
                        with col_stat3:
                            if "ok" in df.columns:
                                ok_items = df[df["ok"] == True]["batchId"].nunique()
                                ok_percent = ok_items / batch_count * 100 if batch_count > 0 else 0
                                st.metric("OK Oranı", f"%{ok_percent:.1f}")
                        
                        # Sonuç tablosunu göster
                        st.dataframe(df, hide_index=True, use_container_width=True)
                        
                        # Dışa aktarma butonları
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            csv = df.to_csv(index=False).encode('utf-8')
                            st.download_button(
                                "📄 CSV İndir",
                                csv,
                                "kalite_kontrol_gecmis.csv",
                                "text/csv"
                            )
                            
                        with col2:
                            excel_buffer = io.BytesIO()
                            df.to_excel(excel_buffer, index=False, engine='openpyxl')
                            excel_data = excel_buffer.getvalue()
                            
                            st.download_button(
                                "📊 Excel İndir",
                                excel_data,
                                "kalite_kontrol_gecmis.xlsx",
                                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                            )
    
    # Footer
    st.markdown('<div class="footer">Kalite Kontrol – Saha Giriş v1.0.0</div>', unsafe_allow_html=True)

# Uygulamayı çalıştır
if __name__ == "__main__":
    main()
