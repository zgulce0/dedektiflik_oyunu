import random


class Komsu:
    def __init__(self, isim, tip):
        self.isim = isim
        self.tip = tip

    def ipucu_ver(self, gercek_bilgi, hedef_komsu=None):
        raise NotImplementedError("Bu metod alt sınıflarda tanımlanmalıdır.")


class DurustKomsu(Komsu):
    def ipucu_ver(self, gercek_bilgi, hedef_komsu=None):
        return f"Kesinlikle biliyorum, {gercek_bilgi}. Ben yalan söylemem."


class YalanciKomsu(Komsu):
    def ipucu_ver(self, gercek_bilgi, hedef_komsu=None):
        if hedef_komsu:
            secenekler = [
                f"Bana inan, {hedef_komsu} seni kandırmaya çalışıyor!",
                f"{hedef_komsu} o saatte orada değildi, yalan söylüyor.",
                f"Bence {gercek_bilgi} bilgisi tamamen uydurma, asıl suçlu başka biri."
            ]
            return random.choice(secenekler)
        return "Bence o kişi kesinlikle başka bir yerde, vaktini boşa harcıyorsun."


class KararsizKomsu(Komsu):
    def ipucu_ver(self, gercek_bilgi, hedef_komsu=None):
        if random.random() > 0.5:
            return f"Emin değilim ama galiba {gercek_bilgi}."
        else:
            return f"Hımm, {hedef_komsu} bir şeyler biliyor gibiydi ama kafam çok karışık."


class YalanciSahit(Komsu):

    def __init__(self, isim, tip="Yalancı Şahit"):
        super().__init__(isim, tip)
        self.konusma_sayaci = 0

    def ipucu_ver(self, gercek_bilgi, hedef_komsu=None):

        return "..."