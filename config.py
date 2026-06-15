# config.py

DATA_FILE = "data_mahasiswa.csv"
CREDENTIALS = {"dilah": "april"}  # demo credentials

# Warna tema (soft pink)
PAGE_BG = "#FFF6FA"       # very light pink background
CARD_BG = "#FFEAF2"       # card background
PRIMARY = "#FF6FA3"       # main button color (soft hot-pink)
ACCENT = "#FF85B9"        # accent (dipakai untuk judul card agar terlihat)
LOGOUT_BG = "#FF7F50"     # logout (coral-ish)
TEXT_PRIMARY = "#333333"

def get_css():
    """Mengembalikan string CSS kustom untuk styling Streamlit"""
    return f"""
    <style>
    /* page */
    .stApp {{
        background: linear-gradient(180deg, {PAGE_BG}, #FFFFFF);
    }}
    /* card containers */
    .card {{
        background: {CARD_BG};
        padding: 18px;
        border-radius: 12px;
        box-shadow: 0 4px 18px rgba(0,0,0,0.04);
        margin-bottom: 16px;
    }}
    /* headings */
    .header-title {{
        font-family: 'Helvetica', Arial, sans-serif;
        font-size: 26px;
        font-weight: 700;
        color: {TEXT_PRIMARY};
        margin: 0;
        padding: 0;
    }}
    .header-sub {{
        color: #6b6b6b;
        margin-top: 4px;
        margin-bottom: 0;
        font-size: 14px;
    }}
    /* card title (replaces subheader) */
    .card-title {{
        color: {ACCENT};
        font-family: 'Helvetica', Arial, sans-serif;
        font-size: 18px;
        font-weight: 700;
        margin: 0 0 8px 0;
    }}
    /* global buttons */
    .stButton>button, .stDownloadButton>button {{
        background-color: {PRIMARY};
        color: #fff;
        border-radius: 10px;
        padding: 8px 14px;
        border: none;
        box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }}
    .stButton>button:hover {{
        opacity: 0.95;
    }}
    /* logout button override */
    .logout-col .stButton>button {{
        background-color: {LOGOUT_BG} !important;
    }}
    /* inputs */
    input[type="text"], input[type="number"], .stTextArea textarea {{
        border-radius: 8px;
        padding: 8px;
    }}
    /* smaller muted text */
    .muted {{
        color: #6b6b6b;
        font-size: 0.95rem;
    }}
    /* table tweaks */
    .stDataFrame table {{
        border-radius: 8px;
        overflow: hidden;
    }}
    </style>
    """