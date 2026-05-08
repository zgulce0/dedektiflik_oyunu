import sqlite3

def veritabani_hazirla():
    conn = sqlite3.connect('skorlar.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS skorlar (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            oyuncu_adi TEXT,
            hamle_sayisi INTEGER,
            sure_saniye INTEGER,
            zorluk TEXT
        )
    ''')
    conn.commit()
    conn.close()

def skor_kaydet(ad, hamle, sure, zorluk):
    conn = sqlite3.connect('skorlar.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO skorlar (oyuncu_adi, hamle_sayisi, sure_saniye, zorluk) VALUES (?, ?, ?, ?)",
        (ad, hamle, sure, zorluk)
    )
    conn.commit()
    conn.close()

def skorlari_getir():
    conn = sqlite3.connect('skorlar.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM skorlar ORDER BY hamle_sayisi ASC, sure_saniye ASC")
    satirlar = cursor.fetchall()
    conn.close()
    return satirlar