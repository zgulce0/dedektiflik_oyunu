import tkinter as tk
from tkinter import scrolledtext
import time
from database import skor_kaydet


class HaritaEkrani:
    def __init__(self, root, oyuncu, senaryo, komsular):
        self.root = root
        self.oyuncu = oyuncu
        self.senaryo = senaryo
        self.komsular = komsular
        self.daire_sayisi = len(komsular)
        self.secili_daire = None
        self.kronometre_aktif = False
        self.gecen_sure = 0
        self.ifade_satirlari = []

        self.window = tk.Toplevel(root)
        self.window.title("DEDEKTİF PANELİ")
        self.window.geometry("1100x780")
        self.window.configure(bg="#0d0d1a")
        self.window.resizable(False, False)
        self.window.grab_set()

        self._acilis_animasyonu()


    def _acilis_animasyonu(self):
        self.anim_frame = tk.Frame(self.window, bg="#0d0d1a")
        self.anim_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

        tk.Label(
            self.anim_frame,
            text="🗂️",
            font=("Segoe UI", 56),
            bg="#0d0d1a"
        ).pack(expand=True, pady=(180, 10))

        self.anim_label = tk.Label(
            self.anim_frame,
            text="VAKA DOSYASI AÇILIYOR...",
            font=("Consolas", 16, "bold"),
            bg="#0d0d1a", fg="#e94560"
        )
        self.anim_label.pack()

        self.anim_alt = tk.Label(
            self.anim_frame,
            text=f"'{self.senaryo.gercek_kisi}' vakası yükleniyor",
            font=("Segoe UI", 10, "italic"),
            bg="#0d0d1a", fg="#555577"
        )
        self.anim_alt.pack(pady=(8, 0))


        tk.Label(
            self.anim_frame,
            text=self.senaryo.vaka_arka_plani,
            font=("Segoe UI", 10, "italic"),
            bg="#0d0d1a", fg="#7777aa",
            wraplength=500
        ).pack(pady=(20, 0))


        self._nokta_sayaci = 0
        self._nokta_animasyonu()


        self.window.after(2500, self._animasyonu_kapat)

    def _nokta_animasyonu(self):
        # Frame silinmişse dur
        try:
            if not self.anim_frame.winfo_exists():
                return
        except:
            return

        noktalar = [".", "..", "..."]
        self._nokta_sayaci = (self._nokta_sayaci + 1) % 3

        try:
            self.anim_label.config(
                text=f"VAKA DOSYASI AÇILIYOR{noktalar[self._nokta_sayaci]}"
            )
            self.window.after(400, self._nokta_animasyonu)
        except:
            return

    def _animasyonu_kapat(self):
        self.anim_frame.destroy()
        self.arayuz_kur()
        self.kronometre_aktif = True
        self._kronometre_guncelle()


    def arayuz_kur(self):

        header = tk.Frame(self.window, bg="#13132b", pady=12)
        header.pack(fill="x")

        sol = tk.Frame(header, bg="#13132b")
        sol.pack(side="left", padx=20)

        tk.Label(
            sol, text="🕵️  AKTİF VAKA",
            font=("Segoe UI", 9, "bold"),
            bg="#13132b", fg="#555577"
        ).pack(anchor="w")

        tk.Label(
            sol,
            text=f"{self.senaryo.gercek_kisi}  {self.senaryo.gercek_neden}",
            font=("Segoe UI", 13, "bold"),
            bg="#13132b", fg="#e94560"
        ).pack(anchor="w")


        tk.Label(
            sol,
            text=self.senaryo.vaka_arka_plani,
            font=("Segoe UI", 8, "italic"),
            bg="#13132b", fg="#555577",
            wraplength=400, justify="left"
        ).pack(anchor="w")

        sag = tk.Frame(header, bg="#13132b")
        sag.pack(side="right", padx=20)


        self.sure_label = tk.Label(
            sag,
            text="⏱  00:00",
            font=("Consolas", 13, "bold"),
            bg="#13132b", fg="#aaaacc"
        )
        self.sure_label.pack(anchor="e")

        self.hak_label = tk.Label(
            sag,
            text=f"🔍  {self.oyuncu.kalan_hak}  sorgu hakkı kaldı",
            font=("Segoe UI", 11, "bold"),
            bg="#13132b", fg="#f1c40f"
        )
        self.hak_label.pack(anchor="e")

        self.oyuncu_label = tk.Label(
            sag,
            text=f"👤  {self.oyuncu.ad}   •   {self.oyuncu.zorluk}",
            font=("Segoe UI", 9),
            bg="#13132b", fg="#555577"
        )
        self.oyuncu_label.pack(anchor="e")


        govde = tk.Frame(self.window, bg="#0d0d1a")
        govde.pack(fill="both", expand=True, padx=15, pady=15)


        sol_panel = tk.Frame(govde, bg="#0d0d1a")
        sol_panel.pack(side="left", fill="both")

        tk.Label(
            sol_panel,
            text="🏢  APARTMAN",
            font=("Segoe UI", 9, "bold"),
            bg="#0d0d1a", fg="#555577"
        ).pack(anchor="w", pady=(0, 6))

        self.canvas = tk.Canvas(
            sol_panel,
            width=480, height=560,
            bg="#0d0d1a",
            highlightthickness=0
        )
        self.canvas.pack()
        self.apartmani_ciz()


        sag_panel = tk.Frame(govde, bg="#0d0d1a", padx=15)
        sag_panel.pack(side="right", fill="both", expand=True)

        tk.Label(
            sag_panel,
            text="📋  İFADE KAYITLARI",
            font=("Segoe UI", 9, "bold"),
            bg="#0d0d1a", fg="#555577"
        ).pack(anchor="w", pady=(0, 6))


        self.notlar_cerceve = tk.Frame(sag_panel, bg="#0d0d1a")
        self.notlar_cerceve.pack(fill="both", expand=True)

        self.notlar_canvas = tk.Canvas(
            self.notlar_cerceve,
            bg="#0d0d1a",
            highlightthickness=0
        )
        scrollbar = tk.Scrollbar(
            self.notlar_cerceve,
            orient="vertical",
            command=self.notlar_canvas.yview
        )
        self.notlar_canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self.notlar_canvas.pack(side="left", fill="both", expand=True)

        self.notlar_ic = tk.Frame(self.notlar_canvas, bg="#0d0d1a")
        self.notlar_canvas_pencere = self.notlar_canvas.create_window(
            (0, 0), window=self.notlar_ic, anchor="nw"
        )

        self.notlar_ic.bind("<Configure>", lambda e: self.notlar_canvas.configure(
            scrollregion=self.notlar_canvas.bbox("all")
        ))
        self.notlar_canvas.bind("<Configure>", lambda e: self.notlar_canvas.itemconfig(
            self.notlar_canvas_pencere, width=e.width
        ))


        alt_bar = tk.Frame(self.window, bg="#0d0d1a")
        alt_bar.pack(side="bottom", fill="x", padx=15, pady=15)

        tk.Button(
            alt_bar,
            text="🚨   DOSYAYI KAPAT VE KARAR VER",
            command=self.final_tahmin,
            bg="#e94560", fg="white",
            font=("Segoe UI", 12, "bold"),
            relief="flat",
            cursor="hand2",
            activebackground="#c0392b",
            activeforeground="white"
        ).pack(fill="x", ipady=12)


    def _kronometre_guncelle(self):
        if not self.kronometre_aktif:
            return
        self.gecen_sure += 1
        dakika = self.gecen_sure // 60
        saniye = self.gecen_sure % 60
        self.sure_label.config(text=f"⏱  {dakika:02d}:{saniye:02d}")
        self.window.after(1000, self._kronometre_guncelle)


    def apartmani_ciz(self):
        c = self.canvas
        cols = 2 if self.daire_sayisi <= 4 else 3

        satirlar = -(-self.daire_sayisi // cols)
        bina_w = cols * 148 + 20
        bina_h = satirlar * 158 + 60
        bina_x = (480 - bina_w) // 2

        c.create_rectangle(
            bina_x + 6, 36,
            bina_x + bina_w + 6, 36 + bina_h,
            fill="#090916", outline=""
        )
        c.create_rectangle(
            bina_x, 30,
            bina_x + bina_w, 30 + bina_h,
            fill="#13132b", outline="#1e1e3a", width=2
        )
        c.create_rectangle(
            bina_x - 10, 22,
            bina_x + bina_w + 10, 32,
            fill="#1e1e3a", outline=""
        )
        c.create_text(
            bina_x + bina_w // 2, 14,
            text="APARTMAN NO: 42",
            font=("Consolas", 8, "bold"),
            fill="#555577"
        )

        for i in range(self.daire_sayisi):
            r = i // cols
            col = i % cols
            self._daire_ciz(i, r, col, bina_x, cols)

    def _daire_ciz(self, idx, r, col, bina_x, cols):
        c = self.canvas
        komsu = self.komsular[idx]

        pad_x = 14
        pad_y = 46
        daire_w = 120
        daire_h = 130
        bosluk_x = 14
        bosluk_y = 14

        x1 = bina_x + pad_x + col * (daire_w + bosluk_x)
        y1 = pad_y + r * (daire_h + bosluk_y)
        x2 = x1 + daire_w
        y2 = y1 + daire_h

        tag_all  = f"daire_{idx}"
        tag_kart = f"kart_{idx}"
        tag_kapi = f"kapi_{idx}"
        tag_isim = f"isim_{idx}"

        c.create_rectangle(x1+4, y1+4, x2+4, y2+4, fill="#090916", outline="", tags=tag_all)
        c.create_rectangle(x1, y1, x2, y2, fill="#1a1a35", outline="#2a2a50", width=1, tags=(tag_kart, tag_all))
        c.create_rectangle(x1, y1, x2, y1+22, fill="#0f0f28", outline="", tags=tag_all)
        c.create_text(x1+60, y1+11, text=f"DAİRE  {idx+1}", font=("Consolas", 7, "bold"), fill="#555577", tags=tag_all)

        kapi_x1 = x1 + 30
        kapi_y1 = y1 + 32
        kapi_x2 = x1 + 90
        kapi_y2 = y2 - 10
        orta_y  = (kapi_y1 + kapi_y2) // 2

        c.create_rectangle(kapi_x1-3, kapi_y1-3, kapi_x2+3, kapi_y2+3, fill="#0f0f28", outline="", tags=(tag_kapi, tag_all))
        c.create_rectangle(kapi_x1, kapi_y1, kapi_x2, kapi_y2, fill="#2a1a4a", outline="#3d2a6e", width=2, tags=(tag_kapi, tag_all))
        c.create_rectangle(kapi_x1+5, kapi_y1+5, kapi_x2-5, orta_y-3, fill="", outline="#3d2a6e", width=1, tags=(tag_kapi, tag_all))
        c.create_rectangle(kapi_x1+5, orta_y+3, kapi_x2-5, kapi_y2-5, fill="", outline="#3d2a6e", width=1, tags=(tag_kapi, tag_all))
        c.create_oval(kapi_x2-15, orta_y-4, kapi_x2-8, orta_y+4, fill="#f1c40f", outline="", tags=(tag_kapi, tag_all))
        c.create_text(x1+60, y2-6, text=komsu.isim, font=("Segoe UI", 8, "bold"), fill="#7777aa", tags=(tag_isim, tag_all))

        c.tag_bind(tag_all, "<Enter>",    lambda e, k=tag_kart, ki=tag_kapi, ii=tag_isim: self._hover_ac(k, ki, ii))
        c.tag_bind(tag_all, "<Leave>",    lambda e, k=tag_kart, ki=tag_kapi, ii=tag_isim: self._hover_kapat(k, ki, ii))
        c.tag_bind(tag_all, "<Button-1>", lambda e, i=idx: self.komsuyla_konus(i))

    def _hover_ac(self, kart, kapi, isim):
        self.canvas.itemconfig(kart, fill="#2a1a4a", outline="#e94560")
        self.canvas.itemconfig(kapi, fill="#3d2a6e", outline="#e94560")
        self.canvas.itemconfig(isim, fill="#e94560")
        self.canvas.config(cursor="hand2")

    def _hover_kapat(self, kart, kapi, isim):
        self.canvas.itemconfig(kart, fill="#1a1a35", outline="#2a2a50")
        self.canvas.itemconfig(kapi, fill="#2a1a4a", outline="#3d2a6e")
        self.canvas.itemconfig(isim, fill="#7777aa")
        self.canvas.config(cursor="")


    def komsuyla_konus(self, index):
        if self.oyuncu.kalan_hak <= 0:
            self._uyari("SORGULAMA BİTTİ", "Artık karar verme zamanı!")
            return

        komsu = self.komsular[index]
        self.oyuncu.kalan_hak -= 1
        self.oyuncu.hamle_sayisi += 1

        kalan = self.oyuncu.kalan_hak
        self.hak_label.config(
            text=f"🔍  {kalan}  sorgu hakkı kaldı",
            fg="#e94560" if kalan <= 2 else "#f1c40f"
        )

        ipucu = self.senaryo.ipucu_uret(komsu, self.komsular)
        self._not_ekle(index, komsu.isim, ipucu)

    def _not_ekle(self, idx, isim, ipucu):
        # Her ifade için ayrı bir kart oluştur
        kart = tk.Frame(self.notlar_ic, bg="#13132b", pady=8, padx=10)
        kart.pack(fill="x", pady=4, padx=4)

        # Üst satır: daire + isim + işaret butonları
        ust = tk.Frame(kart, bg="#13132b")
        ust.pack(fill="x")

        tk.Label(
            ust,
            text=f"DAİRE {idx+1}  —  {isim}",
            font=("Consolas", 9, "bold"),
            bg="#13132b", fg="#e94560"
        ).pack(side="left")

        # İşaret butonları (sağ tarafa)
        isaret_frame = tk.Frame(ust, bg="#13132b")
        isaret_frame.pack(side="right")

        isaret_label = tk.Label(
            isaret_frame,
            text="❓",
            font=("Arial", 13),
            bg="#13132b", fg="#f1c40f",
            cursor="hand2"
        )
        isaret_label.pack(side="right", padx=2)

        def isaret_degistir(label=isaret_label):
            mevcut = label.cget("text")
            siradaki = {"❓": "✅", "✅": "❌", "❌": "❓"}
            renkler  = {"❓": "#f1c40f", "✅": "#27ae60", "❌": "#e94560"}
            yeni = siradaki[mevcut]
            label.config(text=yeni, fg=renkler[yeni])

        isaret_label.bind("<Button-1>", lambda e: isaret_degistir())

        # İfade metni
        tk.Label(
            kart,
            text=ipucu,
            font=("Consolas", 10),
            bg="#13132b", fg="#ccccee",
            wraplength=320, justify="left", anchor="w"
        ).pack(fill="x", pady=(5, 0))

        # Scroll'u en alta getir
        self.notlar_ic.update_idletasks()
        self.notlar_canvas.yview_moveto(1.0)


    def final_tahmin(self):
        if self.oyuncu.hamle_sayisi < 1:
            self._uyari(
                "Henüz Hazır Değilsin",
                "En az bir komşuyla konuşmadan karar veremezsin!\nGit kapı çal dedektif. 🚪"
            )
            return

        self.kronometre_aktif = False  # Kronometreyi durdur

        pencere = tk.Toplevel(self.window)
        pencere.title("Son Karar")
        pencere.geometry("420x420")
        pencere.configure(bg="#0d0d1a")
        pencere.resizable(False, False)
        pencere.grab_set()

        tk.Label(pencere, text="⚖️  KARAR ANI",
                 font=("Segoe UI", 18, "bold"),
                 bg="#0d0d1a", fg="#e94560").pack(pady=(25, 5))

        tk.Label(pencere,
                 text="Tüm ipuçlarını değerlendirdin.\nŞimdi hükmünü ver.",
                 font=("Segoe UI", 10, "italic"),
                 bg="#0d0d1a", fg="#555577").pack(pady=(0, 20))

        kart = tk.Frame(pencere, bg="#13132b", padx=30, pady=25)
        kart.pack(padx=30, fill="x")

        tk.Label(kart, text="KAYIP KİŞİ NEREDE?",
                 font=("Segoe UI", 9, "bold"),
                 bg="#13132b", fg="#7777aa", anchor="w").pack(fill="x")

        self.mekan_var = tk.StringVar(value=self.senaryo.mekanlar[0])
        mekan_menu = tk.OptionMenu(kart, self.mekan_var, *self.senaryo.mekanlar)
        mekan_menu.config(bg="#1e1e3a", fg="white", activebackground="#2a2a50",
                          activeforeground="white", font=("Segoe UI", 10),
                          relief="flat", width=22, highlightthickness=0)
        mekan_menu["menu"].config(bg="#1e1e3a", fg="white")
        mekan_menu.pack(fill="x", pady=(5, 20))

        tk.Label(kart, text="ŞÜPHELİ KİM?",
                 font=("Segoe UI", 9, "bold"),
                 bg="#13132b", fg="#7777aa", anchor="w").pack(fill="x")

        daire_listesi = [f"Daire {i+1}  —  {self.komsular[i].isim}"
                         for i in range(len(self.komsular))]
        self.daire_var = tk.StringVar(value=daire_listesi[0])
        daire_menu = tk.OptionMenu(kart, self.daire_var, *daire_listesi)
        daire_menu.config(bg="#1e1e3a", fg="white", activebackground="#2a2a50",
                          activeforeground="white", font=("Segoe UI", 10),
                          relief="flat", width=22, highlightthickness=0)
        daire_menu["menu"].config(bg="#1e1e3a", fg="white")
        daire_menu.pack(fill="x", pady=(5, 0))

        def sonuclandir():
            secilen_mekan = self.mekan_var.get()
            daire_no = int(self.daire_var.get().split()[1]) - 1
            secilen_hain = self.komsular[daire_no].isim
            pencere.destroy()
            self.vaka_kapanis_ekrani(secilen_mekan, secilen_hain)

        tk.Button(pencere, text="🔨  HÜKMÜ VER", command=sonuclandir,
                  bg="#e94560", fg="white", font=("Segoe UI", 13, "bold"),
                  relief="flat", cursor="hand2",
                  activebackground="#c0392b", activeforeground="white"
                  ).pack(padx=30, pady=25, fill="x", ipady=12)


    def vaka_kapanis_ekrani(self, tahmin_mekan, tahmin_hain):
        mekan_dogru = tahmin_mekan.strip().lower() == self.senaryo.gercek_mekan.lower()
        hain_dogru  = tahmin_hain.strip().lower()  == self.senaryo.kostebek_komsu.isim.lower()

        sure = self.gecen_sure  # Kronometreden alıyoruz
        if mekan_dogru and hain_dogru:
            skor_kaydet(self.oyuncu.ad, self.oyuncu.hamle_sayisi, sure, self.oyuncu.zorluk)

        if mekan_dogru and hain_dogru:
            ikon, baslik, renk = "🏆", "TAM BAŞARI", "#27ae60"
            mesaj = "Harika iş dedektif! Adalet yerini buldu."
        elif mekan_dogru or hain_dogru:
            ikon, baslik, renk = "🔍", "KISMİ BAŞARI", "#f1c40f"
            mesaj = "Neredeyse! Bir ipucunu kaçırdın."
        else:
            ikon, baslik, renk = "💀", "BAŞARISIZ", "#e94560"
            mesaj = "Hain izini kaybettirdi. Daha çok çalış."

        sonuc = tk.Toplevel(self.window)
        sonuc.title("Vaka Kapandı")
        sonuc.geometry("400x460")
        sonuc.configure(bg="#0d0d1a")
        sonuc.resizable(False, False)
        sonuc.grab_set()

        tk.Label(sonuc, text=ikon, font=("Arial", 52), bg="#0d0d1a").pack(pady=(30, 5))
        tk.Label(sonuc, text=baslik, font=("Segoe UI", 20, "bold"),
                 bg="#0d0d1a", fg=renk).pack()
        tk.Label(sonuc, text=mesaj, font=("Segoe UI", 10, "italic"),
                 bg="#0d0d1a", fg="#555577").pack(pady=(5, 20))

        bilgi = tk.Frame(sonuc, bg="#13132b", padx=25, pady=18)
        bilgi.pack(padx=30, fill="x")

        dakika, saniye = divmod(sure, 60)
        for etiket, deger in [
            ("Gerçek Mekan",  self.senaryo.gercek_mekan),
            ("Gerçek Hain",   self.senaryo.kostebek_komsu.isim),
            ("Hamle Sayısı",  str(self.oyuncu.hamle_sayisi)),
            ("Geçen Süre",    f"{dakika:02d}:{saniye:02d}"),
        ]:
            satir = tk.Frame(bilgi, bg="#13132b")
            satir.pack(fill="x", pady=3)
            tk.Label(satir, text=etiket, font=("Consolas", 9),
                     bg="#13132b", fg="#555577", width=14, anchor="w").pack(side="left")
            tk.Label(satir, text=deger, font=("Consolas", 10, "bold"),
                     bg="#13132b", fg="white", anchor="w").pack(side="left")

        tk.Button(
            sonuc, text="Oyunu Bitir",
            command=self.window.destroy,
            bg=renk, fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat", cursor="hand2",
            activeforeground="white"
        ).pack(padx=30, pady=20, fill="x", ipady=10)

    def _uyari(self, baslik, mesaj):
        from tkinter import messagebox
        messagebox.showwarning(baslik, mesaj, parent=self.window)