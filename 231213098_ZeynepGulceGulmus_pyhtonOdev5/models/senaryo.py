import random
from models.komsu import YalanciSahit


class Senaryo:
    def __init__(self, komsular_listesi):
        self.kayip_kisiler = ["Melih Abuaf Bey", "Nazlı Hanım", "Küçük Emrah", "Mimar Selim Bey"]
        self.mekanlar = ["Bodrum", "Çatı Katı", "Komşu Deposu", "Arka Bahçe"]

        self.hikaye_sablonlari = [
            {"neden": "kayboldu",         "arka_plan": "Komşular son birkaç gündür kendisini görmemiş. Kapısı kilitli, ışıkları kapalı."},
            {"neden": "sırra kadem bastı","arka_plan": "Geçen ay büyük bir borç meselesi yaşadığı kulaktan kulağa yayılmıştı."},
            {"neden": "zorla götürüldü",  "arka_plan": "Komşulardan biri gece geç saatlerde bir tartışma sesi duyduğunu söyledi."},
            {"neden": "saklanıyor",       "arka_plan": "Apartman yöneticisi kendisini bulmak için günlerdir çabalıyor."},
            {"neden": "ortadan yok oldu", "arka_plan": "Masasında yarım bırakılmış bir çay ve açık bir kitap bulundu."},
            {"neden": "kaçırıldı",        "arka_plan": "Posta kutusunda birikmiş mektuplar var. Günlerdir kimse görmemiş."},
        ]

        secilen_hikaye = random.choice(self.hikaye_sablonlari)
        self.gercek_kisi    = random.choice(self.kayip_kisiler)
        self.gercek_mekan   = random.choice(self.mekanlar)
        self.gercek_neden   = secilen_hikaye["neden"]
        self.vaka_arka_plani = secilen_hikaye["arka_plan"]
        self.kostebek_komsu = random.choice(komsular_listesi)

        self.sorgu_hafizasi = {}
        self.hain_ilk_yalani = None


        self.durustlere_atanan_tipler = {}
        bilgi_tipleri = ["mekan", "kisi", "hain_ipucu", "tasvir"]
        durustler = [k for k in komsular_listesi
                     if k.isim != self.kostebek_komsu.isim
                     and not isinstance(k, YalanciSahit)]

        for i, komsu in enumerate(durustler):
            self.durustlere_atanan_tipler[komsu.isim] = bilgi_tipleri[i % len(bilgi_tipleri)]

    def ipucu_uret(self, konusan_komsu, tum_komsular):
        isim = konusan_komsu.isim
        self.sorgu_hafizasi[isim] = self.sorgu_hafizasi.get(isim, 0) + 1
        sayac = self.sorgu_hafizasi[isim]


        if isim == self.kostebek_komsu.isim:
            return self._hain_ipucu(sayac, tum_komsular)


        if isinstance(konusan_komsu, YalanciSahit):
            return self._yalanci_sahit_ipucu(sayac, tum_komsular)


        return self._durust_ipucu(isim, sayac, tum_komsular)


    def _yalanci_sahit_ipucu(self, sayac, tum_komsular):

        yanlis_mekanlar = [m for m in self.mekanlar if m != self.gercek_mekan]
        yanlis_mekan = random.choice(yanlis_mekanlar)

        masumlar = [k for k in tum_komsular if k.isim != self.kostebek_komsu.isim
                    and not isinstance(k, YalanciSahit)]
        yanlis_supheli = random.choice(masumlar).isim if masumlar else "diğer komşu"

        if sayac == 1:

            secenekler = [
                # Doğru mekan + yanlış şüpheli
                f"Dedektif bey, {self.gercek_mekan} tarafında kesinlikle bir şeyler var. "
                f"Ama asıl dikkat etmeniz gereken kişi {yanlis_supheli}, o saatlerde çok şüpheli davranıyordu.",

                # Yanlış mekan + doğru şüpheli ipucu (ama üstü kapalı)
                f"Ben her sabah erken kalkarım, {yanlis_mekan} tarafından sesler geldiğini duydum. "
                f"Ama {self.kostebek_komsu.isim} ile konuşmanızı tavsiye etmem, o size yardım etmez.",

                # Hem mekan hem şüpheli karıştırılmış
                f"Size dürüst söyleyeyim: {self.gercek_kisi}'yi {yanlis_mekan} yakınında gördüm. "
                f"{yanlis_supheli} da oradaydı, ikisi konuşuyordu.",
            ]
            return random.choice(secenekler)

        elif sayac == 2:

            secenekler = [
                f"Az önce söylediklerimin arkasındayım. Ama şunu da ekleyeyim: "
                f"{yanlis_supheli} bana '{self.gercek_mekan}'a gitme' dedi. Neden dedi acaba?",

                f"Bir de şunu hatırladım: {self.kostebek_komsu.isim} o gece evdeydi, "
                f"ama {yanlis_mekan} kapısının önünde bir süre bekledi. Bunu not edin.",

                f"Aslında tam emin değilim. Belki {yanlis_mekan}, belki {self.gercek_mekan}... "
                f"Karanlıktı, net göremedim. Ama {yanlis_supheli}'nın orada işi ne diye soruyorum.",
            ]
            return random.choice(secenekler)

        else:

            secenekler = [
                f"Çok soruyorsunuz dedektif, kafam karıştı. Belki de hiçbir şey görmedim. "
                f"Ama {yanlis_supheli}'ya bir sorun derim yine de.",

                f"Ben sadece gördüklerimi anlattım. Yoruma siz karar verin. "
                f"{self.gercek_mekan} mı, {yanlis_mekan} mı — bilmiyorum artık.",
            ]
            return random.choice(secenekler)


    def _hain_ipucu(self, sayac, tum_komsular):
        yanlis_mekanlar = [m for m in self.mekanlar if m != self.gercek_mekan]
        masum_komsular  = [k for k in tum_komsular if k.isim != self.kostebek_komsu.isim]

        if sayac == 1:
            self.hain_ilk_yalani = random.choice(yanlis_mekanlar)
            secenekler = [
                f"Ben bu apartmanda en uzun süredir oturuyorum, kesinlikle {self.hain_ilk_yalani} tarafında bir şeyler döndüğünü biliyorum.",
                f"Sabah erken saatlerde {self.hain_ilk_yalani} yakınında garip sesler duydum. Oraya bakmanızı öneririm.",
                f"Kimseye söyleme ama {self.gercek_kisi}'yi son {self.hain_ilk_yalani} civarında gördüm.",
            ]
            return random.choice(secenekler)

        elif sayac == 2:
            yeni_yalan   = random.choice([m for m in yanlis_mekanlar if m != self.hain_ilk_yalani])
            hedef        = random.choice(masum_komsular) if masum_komsular else None
            hedef_isim   = hedef.isim if hedef else "diğer komşular"
            secenekler = [
                f"Şey... aslında {self.hain_ilk_yalani} dedim ama yanılmış olabilirim. {yeni_yalan} daha mantıklı. {hedef_isim} sana yanlış yönlendiriyor olabilir!",
                f"Dur bir dakika, {hedef_isim} ile konuştun mu? O her şeyi biliyor ama sana söylemiyor. Ben {yeni_yalan} diyorum ama ona sor.",
                f"Kafam karıştı dedektif, çok stres altındayım. Belki {yeni_yalan} demeliyim... {hedef_isim}'a güvenme derim.",
            ]
            return random.choice(secenekler)

        else:
            secenekler = [
                "Ben hiçbir şey bilmiyorum! Neden hep beni sorguluyorsunuz? Gidin başkasına sorun!",
                "Yeter artık! Ben sadece sıradan bir komşuyum. Bu işlerin içinde değilim!",
                "Dedektif bey, yemin ederim masum bir vatandaşım. Bırakın beni lütfen!",
            ]
            return random.choice(secenekler)


    def _durust_ipucu(self, isim, sayac, tum_komsular):
        if sayac > 1:
            bilgi_tipi = self.durustlere_atanan_tipler.get(isim, "mekan")
            return self._tutarli_tekrar(bilgi_tipi)

        bilgi_tipi = self.durustlere_atanan_tipler.get(isim, "mekan")

        if bilgi_tipi == "mekan":
            return self._mekan_ipucu()
        elif bilgi_tipi == "kisi":
            return self._kisi_ipucu()
        elif bilgi_tipi == "hain_ipucu":
            return self._hain_isaret_ipucu()
        else:
            return self._tasvir_ipucu()

    def _mekan_ipucu(self):
        secenekler = [
            f"Gözlerimle gördüm, {self.gercek_kisi} {self.gercek_mekan} tarafına gidiyordu.",
            f"Emin olun, {self.gercek_mekan} kısmından sesler geliyordu. Oraya bakın.",
            f"Dün gece {self.gercek_mekan} yakınında birinin gölgesini gördüm. {self.gercek_kisi} olduğuna eminim.",
        ]
        return random.choice(secenekler)

    def _kisi_ipucu(self):
        secenekler = [
            f"{self.gercek_kisi} dün sabah elinde bavulla çıktı. Endişeli görünüyordu.",
            f"Son birkaç gündür {self.gercek_kisi}'yi hiç göremedim. Komşular da merak ediyor.",
            f"{self.gercek_kisi} geçen hafta bana 'Bir yerlere gitmem gerekebilir' demişti. Ciddiye almamıştım.",
        ]
        return random.choice(secenekler)

    def _hain_isaret_ipucu(self):
        secenekler = [
            f"{self.kostebek_komsu.isim}'ın davranışları son zamanlarda çok değişti. Size yalan söylüyor olabilir.",
            f"Dikkat edin, {self.kostebek_komsu.isim} o gece balkonda bir şeyler arıyordu. Çok şüpheli.",
            f"Ben {self.kostebek_komsu.isim}'a hiç güvenmedim. Size söylediği her şeyi sorgulayın dedektif.",
        ]
        return random.choice(secenekler)

    def _tasvir_ipucu(self):
        secenekler = [
            f"O gece {self.gercek_mekan} kapısının önünde tanımadığım bir ayakkabı gördüm.",
            f"Birisi {self.gercek_mekan} ışığını gece boyunca açık bırakmıştı. Normalde böyle olmaz.",
            f"{self.gercek_mekan} tarafından garip bir koku geliyordu. Kimse fark etmedi ama ben ettim.",
        ]
        return random.choice(secenekler)

    def _tutarli_tekrar(self, bilgi_tipi):
        if bilgi_tipi == "mekan":
            return f"Sözümün arkasındayım. {self.gercek_mekan} konusunda yanılmıyorum, emin olun."
        elif bilgi_tipi == "kisi":
            return f"{self.gercek_kisi} hakkında söylediklerimi değiştirmiyorum. O kişiyi tanıyorum."
        elif bilgi_tipi == "hain_ipucu":
            return f"{self.kostebek_komsu.isim} konusundaki şüphemi koruyorum. Sözlerini dikkatlice analiz edin."
        else:
            return f"Gördüklerimi size aktardım. Detayları tekrar düşününce daha da emin oldum."

    def kontrol_et(self, tahmin_mekan, tahmin_hain_isim):
        mekan_dogru = tahmin_mekan.strip().lower() == self.gercek_mekan.lower()
        hain_dogru  = tahmin_hain_isim.strip().lower() == self.kostebek_komsu.isim.lower()
        return mekan_dogru, hain_dogru