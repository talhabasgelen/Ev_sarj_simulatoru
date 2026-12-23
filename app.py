import streamlit as st
import plotly.graph_objects as go

st.title("⚡ EV Wallbox 3 Zamanlı Şarj Zamanlayıcı")

st.sidebar.header("Araç ve Şarj")
C = st.sidebar.number_input("Batarya (kWh)", 10.0, 150.0, 60.0)
P = st.sidebar.selectbox("Wallbox gücü (kW)", [3.7, 7.4, 11.0, 22.0], index=1)
soc1, soc2 = st.sidebar.slider("Şarj aralığı (%)", 0, 100, (20, 80))
eta = st.sidebar.slider("Verim (%)", 70, 100, 90) / 100
gelis = st.sidebar.slider("Fişe takma saati", 0, 23, 18)
cikis = st.sidebar.slider("Evden çıkış saati", 0, 23, 8)

st.sidebar.header("Tarife (TL/kWh) - vergiler dahil")
fiyat = {
     "Gündüz": st.sidebar.number_input("Gündüz 06-17", 0.0, 20.0, 4.92),
    "Puant": st.sidebar.number_input("Puant 17-22", 0.0, 20.0, 7.00),
    "Gece": st.sidebar.number_input("Gece 22-06", 0.0, 20.0, 3.26),
}

def dilim(dakika):
    saat = (dakika // 60) % 24
    if 6 <= saat < 17:
        return "Gündüz"
    if 17 <= saat < 22:
        return "Puant"
    return "Gece"

E = C * (soc2 - soc1) / 100 / eta        # şebekeden çekilen enerji
sure = round(E / P * 60)                 # dakika

def maliyet(baslangic):
    return sum(P / 60 * fiyat[dilim(baslangic + i)] for i in range(sure))

bas = gelis * 60
bitis = cikis * 60
if bitis <= bas:
    bitis += 24 * 60

if sure > bitis - bas:
    st.warning("Çıkış saatine kadar şarj yetişmiyor!")
    akilli = bas
else:
    akilli = min(range(bas, bitis - sure + 1), key=maliyet)

def saat_yaz(d):
    return f"{(d // 60) % 24:02d}:{d % 60:02d}"

a, b = maliyet(bas), maliyet(akilli)

st.metric("Gerekli enerji", f"{E:.1f} kWh")
st.metric("Şarj süresi", f"{sure // 60} sa {sure % 60} dk")
st.metric("En ucuz başlama saati", saat_yaz(akilli))
st.metric("Tasarruf", f"{a - b:.2f} TL")

fig = go.Figure(go.Bar(x=["Hemen şarj", "Akıllı şarj"], y=[a, b],
                       marker_color=["black", "limegreen"]))
fig.update_layout(title="Maliyet karşılaştırması (TL)")
st.plotly_chart(fig)

st.latex(r"E = \frac{C \cdot (SoC_2 - SoC_1)}{100 \cdot \eta}")
st.latex(r"t = \frac{E}{P}")
st.latex(r"Maliyet = \sum E_{dilim} \cdot Fiyat_{dilim}")
