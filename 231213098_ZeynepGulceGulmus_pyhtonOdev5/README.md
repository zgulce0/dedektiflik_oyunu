# 🕵️‍♂️ Kayıp Komşu: Gizemli Apartman

**Kayıp Komşu**, Python ve Tkinter kullanılarak geliştirilmiş, nesne yönelimli programlama (OOP) prensiplerine dayalı bir dedektiflik ve mantık yürütme oyunudur. Oyuncu, bir apartmanda aniden kaybolan bir komşuyu bulmak ve onu kimin yalanlarıyla sakladığını deşifre etmekle görevli bir dedektif rolündedir.

## 🚀 Oyunun Özellikleri

- **Dinamik Senaryo:** Her oyun başlangıcında kayıp kişi, mekan, suçlu ve dürüst komşular rastgele belirlenir. Hiçbir oyun bir öncekinin aynısı değildir!
- **Dinamik Harita Sistemi:** Seçilen zorluk seviyesine göre apartmandaki daire sayısı otomatik olarak değişir.
  - **Kolay:** 4 Daire (8 Sorgu Hakkı)
  - **Orta:** 6 Daire (6 Sorgu Hakkı)
  - **Zor:** 9 Daire (4 Sorgu Hakkı)
- **Hain Evrim Sistemi:** Hain komşu (köstebek), sorgulandıkça panikler! İlk sorgusunda inandırıcı bir yalan söylerken, ikinci sorgusunda önceki söyledikleriyle çelişmeye başlar.
- **Etkileşimli Arayüz:** Fare ile üzerine gelindiğinde parlayan kapılar ve gerçek zamanlı güncellenen dedektif not defteri.
- **Gelişmiş Karar Paneli:** Oyun sonunda mekan ve suçlu daireyi seçebileceğiniz profesyonel bir sonuç ekranı.

## 🛠️ Kullanılan Teknolojiler

- **Dil:** Python 3.x
- **Arayüz:** Tkinter (GUI)
- **Veritabanı:** SQLite (Skor ve kanıt takibi için altyapı hazırlandı)
- **Mantık:** Nesne Yönelimli Programlama (Encapsulation, Inheritance, Polymorphism)

## 📁 Proje Yapısı

```text
KayıpKomsu/
│
├── main.py              # Oyunun giriş noktası ve ana menü
├── models/              # Oyun mantığının bulunduğu klasör
│   ├── komsu.py         # Komşu sınıfları (Dürüst, Yalancı, Kararsız)
│   ├── oyuncu.py        # Oyuncu bilgileri ve hak takibi
│   └── senaryo.py       # Vaka kurgusu ve ipucu üretme motoru
│
├── ui/                  # Arayüz dosyaları
│   ├── arayuz.py        # Ana menü tasarımı
│   └── harita.py        # Apartman haritası ve karar ekranı
│
└── data/                # (Opsiyonel) JSON diyalog ve vaka dosyaları
🎮 Nasıl Oynanır?
main.py dosyasını çalıştırın.

Adınızı girin ve zorluk seviyesini seçin.

Apartmandaki kapılara tıklayarak komşuları sorgulayın.

Dikkat: Sorgu hakkınız sınırlıdır!

İpucu: Birinden şüpheleniyorsanız ona iki kez tıklayarak çelişip çelişmediğini kontrol edin.

Yeterince kanıt topladığınızda "🚨 DOSYAYI KAPAT VE KARAR VER" butonuna basın.

Kayıp kişinin bulunduğu yeri ve yalan söyleyen daireyi seçerek hükmünüzü verin!

🔧 Kurulum
Projeyi yerel bilgisayarınızda çalıştırmak için:

Python'un yüklü olduğundan emin olun.

Proje klasörüne gidin:

Bash
cd KayıpKomsu
Oyunu başlatın:

Bash
python main.py