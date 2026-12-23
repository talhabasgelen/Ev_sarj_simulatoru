# ⚡ EV Wallbox 3 Zamanlı Şarj Zamanlayıcı

**Proje 3.2** | Uludağ Üniversitesi Gemlik Asım Kocabıyık MYO
Hibrit ve Elektrikli Taşıtlar Teknolojisi
**Ders:** Hibrit ve Elektrik Motorlu Taşıtlar Teknolojisi
**Öğretim elemanı:** Ahmet Karaküçük

## Hazırlayanlar
- Talha Başgelen (332680002)
- Muhammet Dağdelen (332680025)

## Amaç
Elektrikli aracın evde AC wallbox ile şarjında, 3 zamanlı tarifeye göre en ucuz başlama saatini bulmak.

## Özellikler
- Gerekli enerji ve şarj süresi hesabı
- En ucuz başlama saati
- Hemen şarj ile akıllı şarj maliyet karşılaştırması

## Formüller
- Enerji: E = C × (SoC2 − SoC1) / (100 × η)
- Süre: t = E / P
- Maliyet = Σ (dilim enerjisi × dilim fiyatı)

## Tarife Dilimleri
| Dilim | Saat |
|---|---|
| Gündüz | 06:00 - 17:00 |
| Puant | 17:00 - 22:00 |
| Gece | 22:00 - 06:00 |

Fiyatlar: 4 Nisan 2026 tarifesi, mesken, vergiler dahil (TL/kWh): Gündüz 4,92 / Puant 7,00 / Gece 3,26 .

## Kullanılan Araçlar
Python, Streamlit, Plotly

## Çalıştırma
```
pip install -r requirements.txt
streamlit run app.py
```

## Kaynaklar
- EPDK: https://www.epdk.gov.tr
- Streamlit: https://docs.streamlit.io
- Plotly: https://plotly.com/python
