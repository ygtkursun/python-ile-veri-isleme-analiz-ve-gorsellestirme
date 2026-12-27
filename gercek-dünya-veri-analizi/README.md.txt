Dünya Ülkeleri Veri Analizi

Proje Konusu:
Dünya ülkelerinin nüfus, kişi başı GSYH ve yasam beklentisi göstergelerinin 1952-2007 arasındaki değişimini NamPy, Pandas ve Matplotlib ile incelemek.

Veri Seti:
- Kaynak: Gapminder verileri; Plotly Express içindeki gapminder örnek veri seti üzerinden CSV olarak dışarı aktarılmıştır.
- Kaynak sayfası: https://www.gapminder.org/data/
- Veri seti dokümantasyonu: https://plotly.github.io/plotly.py-docs/generated/plotly.data.html
- Kapsam: 1704 satir, 8 sütun, 142 ülke, 5 kıta, 1952-2007 donemi.
- Not: Veri setinin son yılı 2007'dir. Bu nedenle güncel nüfus değerlerini göstermek için kullanılmamalıdır; tarihsel eğilimleri incelemek için uygundur.

Kullanılan Kütüphaneler:
NumPy, Pandas, Matplotlib

Temel Bulgular:
- Ülke gözlemlerinin ortalama yasam beklentisi 1952'de 49.06 yıl iken 2007'de 67.01 yıldır.
- 2007'de kıta bazında ortalama yasam beklentisi en yüksek Okyanusya kıtası, en düşük Afrika kıtası olmuştur.
- 2007'de kişi başı GSYH ve yasam beklentisi arasındaki Pearson korelasyonu r=0.679'tir. Korelasyon nedensellik anlamına gelmez.