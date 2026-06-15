# data_manager.py

import pandas as pd
import os
import re
from config import DATA_FILE

def ensure_file():
    """Memastikan file CSV tersedia, jika belum maka dibuat baru dengan header"""
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=["NIM", "NAMA", "JENIS KELAMIN", "JURUSAN", "SEMESTER", "IPK"])
        df.to_csv(DATA_FILE, index=False)

def read_data():
    """Membaca data mahasiswa dari file CSV"""
    ensure_file()
    return pd.read_csv(DATA_FILE, dtype=str).fillna("")

def save_data(df: pd.DataFrame):
    """Menyimpan DataFrame kembali ke file CSV"""
    df.to_csv(DATA_FILE, index=False)

def valid_nim(nim):
    """Validasi NIM harus berupa 12 digit angka"""
    return bool(re.fullmatch(r'\d{12}', nim))

def valid_ipk(ipk_str):
    """Validasi nilai IPK harus berada di rentang 0.0 - 4.0"""
    try:
        v = float(ipk_str)
        return 0.0 <= v <= 4.0
    except:
        return False