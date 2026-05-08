import tkinter as tk
from tkinter import messagebox
import random
import time


class AnaEkran:
    def __init__(self, root):
        self.root = root
        self.root.title("Kayıp Komşu: Dedektiflik Macerası")
        self.root.geometry("600x550")
        self.root.configure(bg="#1a1a2e")  # Gece mavisi/Siyah arka plan


        self.root.eval('tk::PlaceWindow . center')

        self.arayuz_kur()

    def arayuz_kur(self):

        header_frame = tk.Frame(self.root, bg="#16213e", pady=20)
        header_frame.pack(fill="x")

        tk.Label(
            header_frame,
            text="🕵️ KAYIP KOMŞU",
            font=("Segoe UI", 28, "bold"),
            bg="#16213e",
            fg="#e94560"  # Canlı kırmızımtırak pembe
        ).pack()

        tk.Label(
            header_frame,
            text="Gizemi çözmek için ipuçlarını topla!",
            font=("Segoe UI", 10, "italic"),
            bg="#16213e",
            fg="#95a5a6"
        ).pack()


        main_content = tk.Frame(self.root, bg="#1a1a2e", pady=30)
        main_content.pack()


        tk.Label(main_content, text="DEDEKTİF ADI", font=("Segoe UI", 10, "bold"), bg="#1a1a2e", fg="#ecf0f1").pack()
        self.ad_giris = tk.Entry(
            main_content,
            font=("Segoe UI", 14),
            bg="#0f3460",
            fg="white",
            insertbackground="white",
            borderwidth=0,
            justify="center"
        )
        self.ad_giris.pack(pady=(5, 20), ipady=8, ipadx=10)
        self.ad_giris.insert(0, f"Dedektif_{random.randint(100, 999)}")


        tk.Label(main_content, text="ZORLUK SEVİYESİ", font=("Segoe UI", 10, "bold"), bg="#1a1a2e", fg="#ecf0f1").pack()
        self.zorluk_var = tk.StringVar(self.root)
        self.zorluk_var.set("Orta")


        zorluk_secenekleri = ["Kolay", "Orta", "Zor"]
        self.zorluk_menu = tk.OptionMenu(main_content, self.zorluk_var, *zorluk_secenekleri)
        self.zorluk_menu.config(
            bg="#e94560", fg="white",
            activebackground="#0f3460",
            activeforeground="white",
            highlightthickness=0,
            font=("Segoe UI", 11, "bold"),
            width=15
        )
        self.zorluk_menu["menu"].config(bg="#16213e", fg="white")
        self.zorluk_menu.pack(pady=5)


        button_frame = tk.Frame(self.root, bg="#1a1a2e")
        button_frame.pack(pady=20)


        basla_btn = tk.Button(
            button_frame,
            text="MACERAYA BAŞLA",
            command=self.oyunu_baslat,
            bg="#27ae60",
            fg="white",
            font=("Segoe UI", 12, "bold"),
            width=20,
            activebackground="#2ecc71",
            borderwidth=0,
            cursor="hand2"
        )
        basla_btn.pack(pady=10, ipady=5)


        skor_btn = tk.Button(
            button_frame,
            text="🏆 Skor Tablosu",
            command=self.skorlari_goster,
            bg="#16213e",
            fg="#95a5a6",
            font=("Segoe UI", 10),
            borderwidth=1,
            relief="flat",
            cursor="hand2"
        )
        skor_btn.pack(pady=5)

    def oyunu_baslat(self):
        oyuncu_adi = self.ad_giris.get()
        if oyuncu_adi == "" or oyuncu_adi == "İsminizi Girin":
            messagebox.showwarning("Hata", "Gizemi çözmek için önce bir isim belirlemelisin!")
            return


        secilen_zorluk = self.zorluk_var.get()
        print(f"Oyun Başlıyor: {oyuncu_adi} | Zorluk: {secilen_zorluk}")

