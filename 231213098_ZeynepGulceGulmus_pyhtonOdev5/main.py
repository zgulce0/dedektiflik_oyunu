import tkinter as tk
from tkinter import messagebox
import random
import time

from database import veritabani_hazirla, skorlari_getir
from models.senaryo import Senaryo
from models.oyuncu import Oyuncu
from models.komsu import DurustKomsu, YalanciKomsu, KararsizKomsu
from ui.harita import HaritaEkrani
from models.komsu import DurustKomsu, YalanciKomsu, KararsizKomsu, YalanciSahit


class AnaEkran:
    def __init__(self, root):
        self.root = root
        self.root.title("Kayıp Komşu: Dedektiflik Macerası")
        self.root.geometry("520x620")
        self.root.configure(bg="#0d0d1a")
        self.root.resizable(False, False)
        self.root.eval('tk::PlaceWindow . center')
        self.arayuz_kur()

    def arayuz_kur(self):

        header = tk.Frame(self.root, bg="#0d0d1a", pady=30)
        header.pack(fill="x")

        tk.Label(
            header, text="🕵️",
            font=("Segoe UI", 48),
            bg="#0d0d1a", fg="white"
        ).pack()

        tk.Label(
            header, text="KAYIP KOMŞU",
            font=("Segoe UI", 26, "bold"),
            bg="#0d0d1a", fg="#e94560"
        ).pack()

        tk.Label(
            header, text="Dedektiflik Macerası",
            font=("Segoe UI", 11, "italic"),
            bg="#0d0d1a", fg="#555577"
        ).pack(pady=(2, 0))


        tk.Frame(self.root, bg="#1e1e3a", height=1).pack(fill="x", padx=40, pady=15)


        kart = tk.Frame(self.root, bg="#13132b", padx=40, pady=30)
        kart.pack(padx=40, fill="x")


        tk.Label(
            kart, text="DEDEKTİF ADI",
            font=("Segoe UI", 9, "bold"),
            bg="#13132b", fg="#7777aa",
            anchor="w"
        ).pack(fill="x")

        self.ad_giris = tk.Entry(
            kart,
            font=("Segoe UI", 13),
            bg="#1e1e3a", fg="white",
            insertbackground="#e94560",
            relief="flat",
            justify="center"
        )
        self.ad_giris.pack(fill="x", ipady=10, pady=(4, 20))
        self.ad_giris.insert(0, f"Dedektif_{random.randint(100, 999)}")

        # Zorluk
        tk.Label(
            kart, text="ZORLUK SEVİYESİ",
            font=("Segoe UI", 9, "bold"),
            bg="#13132b", fg="#7777aa",
            anchor="w"
        ).pack(fill="x")

        self.zorluk_var = tk.StringVar(value="Orta")

        zorluk_cerceve = tk.Frame(kart, bg="#13132b")
        zorluk_cerceve.pack(fill="x", pady=(4, 0))

        zorluk_renkleri = {
            "Kolay": "#27ae60",
            "Orta":  "#e67e22",
            "Zor":   "#e94560"
        }

        self.zorluk_butonlar = {}
        for seviye, renk in zorluk_renkleri.items():
            btn = tk.Button(
                zorluk_cerceve,
                text=seviye,
                font=("Segoe UI", 10, "bold"),
                bg="#1e1e3a", fg="#aaaacc",
                activebackground=renk,
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                width=8,
                pady=8,
                command=lambda s=seviye: self.zorluk_sec(s)
            )
            btn.pack(side="left", padx=3, expand=True, fill="x")
            self.zorluk_butonlar[seviye] = btn

        self.zorluk_sec("Orta")  # Varsayılan seçim


        tk.Frame(self.root, bg="#0d0d1a").pack(pady=5)

        basla_btn = tk.Button(
            self.root,
            text="▶  MACERAYA BAŞLA",
            command=self.oyunu_baslat,
            bg="#e94560", fg="white",
            font=("Segoe UI", 13, "bold"),
            relief="flat",
            cursor="hand2",
            activebackground="#c0392b",
            activeforeground="white"
        )
        basla_btn.pack(padx=40, pady=15, fill="x", ipady=12)

        # ── Skor tablosu butonu ────────────────────────────────
        skor_btn = tk.Button(
            self.root,
            text="🏆  En İyi Dedektifler",
            command=self.skorlari_goster,
            bg="#0d0d1a", fg="#555577",
            font=("Segoe UI", 10),
            relief="flat",
            cursor="hand2",
            activebackground="#0d0d1a",
            activeforeground="#aaaacc"
        )
        skor_btn.pack(pady=(0, 20))

    def zorluk_sec(self, secilen):
        self.zorluk_var.set(secilen)
        renkler = {"Kolay": "#27ae60", "Orta": "#e67e22", "Zor": "#e94560"}
        for seviye, btn in self.zorluk_butonlar.items():
            if seviye == secilen:
                btn.config(bg=renkler[seviye], fg="white")
            else:
                btn.config(bg="#1e1e3a", fg="#aaaacc")

    def oyunu_baslat(self):
        ad = self.ad_giris.get().strip()
        if not ad:
            messagebox.showwarning("Eksik Bilgi", "Lütfen bir dedektif adı gir!", parent=self.root)
            return

        zorluk = self.zorluk_var.get()
        ayarlar = {
            "Kolay": {"sayi": 4, "hak": 8},
            "Orta": {"sayi": 6, "hak": 6},
            "Zor": {"sayi": 9, "hak": 9},  # Her kapıya 1 hak
        }
        secilen = ayarlar[zorluk]

        isimler = ["Ahmet", "Merve", "Zeki", "Leyla", "Nuri", "Selin", "Can", "Ece", "Sarp"]
        random.shuffle(isimler)

        komsular = []

        if zorluk == "Zor":
            # Zor modda komşu dağılımı:
            # 1 garantili dürüst, 1 hain (sonradan atanacak), 3 yalancı şahit, 4 karışık
            for i in range(secilen["sayi"]):
                if i == 0:
                    komsular.append(DurustKomsu(isimler[i], "Dürüst"))
                elif i < 4:
                    # İlk 3 dinamik slot: yalancı şahit olabilir
                    tip = random.choice([DurustKomsu, YalanciSahit, YalanciSahit])
                    komsular.append(tip(isimler[i], "Dinamik"))
                else:
                    tip = random.choice([DurustKomsu, YalanciKomsu, KararsizKomsu])
                    komsular.append(tip(isimler[i], "Dinamik"))
        else:
            for i in range(secilen["sayi"]):
                if i == 0:
                    komsular.append(DurustKomsu(isimler[i], "Dürüst"))
                else:
                    tip = random.choice([DurustKomsu, YalanciKomsu, KararsizKomsu])
                    komsular.append(tip(isimler[i], "Dinamik"))

        random.shuffle(komsular)

        senaryo = Senaryo(komsular)
        oyuncu = Oyuncu(ad, zorluk)
        oyuncu.kalan_hak = secilen["hak"]
        oyuncu.baslangic_zamani = time.time()

        HaritaEkrani(self.root, oyuncu, senaryo, komsular)

    def skorlari_goster(self):
        skorlar = skorlari_getir()

        pencere = tk.Toplevel(self.root)
        pencere.title("En İyi Dedektifler")
        pencere.geometry("460x400")
        pencere.configure(bg="#0d0d1a")
        pencere.resizable(False, False)
        pencere.grab_set()

        tk.Label(
            pencere, text="🏆  SKOR TABLOSU",
            font=("Segoe UI", 16, "bold"),
            bg="#0d0d1a", fg="#f1c40f"
        ).pack(pady=20)

        tablo = tk.Frame(pencere, bg="#13132b", padx=20, pady=15)
        tablo.pack(padx=20, fill="both", expand=True)

        basliklar = ["#", "Dedektif", "Zorluk", "Hamle", "Süre"]
        genislikler = [3, 14, 8, 6, 8]
        for j, (b, g) in enumerate(zip(basliklar, genislikler)):
            tk.Label(
                tablo, text=b,
                font=("Consolas", 9, "bold"),
                bg="#13132b", fg="#7777aa",
                width=g, anchor="w"
            ).grid(row=0, column=j, pady=(0, 8))

        if not skorlar:
            tk.Label(
                tablo, text="Henüz kayıt yok. İlk vakayı sen çöz!",
                font=("Segoe UI", 10, "italic"),
                bg="#13132b", fg="#555577"
            ).grid(row=1, column=0, columnspan=5, pady=20)
        else:
            for i, skor in enumerate(skorlar[:10]):
                ad, hamle, sure, zorluk = skor[1], skor[2], skor[3], skor[4]
                dakika, saniye = divmod(sure, 60)
                sure_str = f"{dakika}d {saniye}s"
                satirlar = [str(i + 1), ad, zorluk, str(hamle), sure_str]
                renk = "#f1c40f" if i == 0 else "white"
                for j, (deger, g) in enumerate(zip(satirlar, genislikler)):
                    tk.Label(
                        tablo, text=deger,
                        font=("Consolas", 10),
                        bg="#13132b", fg=renk,
                        width=g, anchor="w"
                    ).grid(row=i + 1, column=j, pady=2)

        tk.Button(
            pencere, text="Kapat",
            command=pencere.destroy,
            bg="#1e1e3a", fg="#aaaacc",
            relief="flat", cursor="hand2",
            font=("Segoe UI", 10)
        ).pack(pady=15)


def main():
    veritabani_hazirla()
    root = tk.Tk()
    AnaEkran(root)
    root.mainloop()


if __name__ == "__main__":
    main()