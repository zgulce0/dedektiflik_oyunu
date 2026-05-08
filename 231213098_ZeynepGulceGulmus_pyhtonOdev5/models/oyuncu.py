class Oyuncu:
    def __init__(self, ad, zorluk="Orta"):
        self.ad = ad
        self.zorluk = zorluk
        self.hamle_sayisi = 0
        self.notlar = []
        self.baslangic_zamani = None


        if zorluk == "Kolay":
            self.kalan_hak = 10
        elif zorluk == "Orta":
            self.kalan_hak = 6
        else:  # Zor
            self.kalan_hak = 3

    def not_ekle(self, ipucu):
        self.notlar.append(ipucu)
        self.hamle_sayisi += 1
        self.kalan_hak -= 1  # Her ipucu bir hak yer

    def hak_bitti_mi(self):
        return self.kalan_hak <= 0