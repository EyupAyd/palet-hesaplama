# -*- coding: utf-8 -*-
"""
Created on Tue Feb  3 13:16:08 2026

@author: 5
"""

import streamlit as st
import math

# Sayfa Yapılandırması
st.set_page_config(page_title="Lojistik Planlayıcı", layout="wide")

st.title("📦 Bobin, Palet ve Konteyner Optimizasyonu")
st.markdown("---")

# 1. PARAMETRE GİRİŞLERİ (Sol Panel)
with st.sidebar:
    st.header("⚙️ Ölçüler")
    b_cap = st.number_input("Bobin Çapı (cm)", value=25.0)
    b_kg = st.number_input("Bobin Ağırlığı (kg)", value=4.9)
    st.divider()
    p_en = st.number_input("Palet Eni (cm)", value=113.0)
    p_boy = st.number_input("Palet Boyu (cm)", value=113.0)
    tasma = st.slider("İzin Verilen Taşma (cm)", 0, 10, 2)
    st.divider()
    kat = st.number_input("Üst Üste Kat Sayısı", value=8)
    
    st.header("🚢 Konteyner Tipi")
    k_tipi = st.selectbox("Tip Seçiniz", ["40 HQ", "40 Standart", "20 Standart"])
    
    # Konteyner palet kapasiteleri (Tahmini yerleşim)
    k_kapasite = {"40 HQ": 20, "40 Standart": 20, "20 Standart": 10}
    if p_en == 110 and p_boy == 130: k_kapasite["40 HQ"] = 18 # Özel ölçü düzeltmesi

# 2. HESAPLAMA MANTIĞI
eff_en = p_en + tasma
eff_boy = p_boy + tasma

# Grid Hesaplama
g_en = int(eff_en // b_cap)
g_boy = int(eff_boy // b_cap)
toplam_grid = g_en * g_boy

# Arı Kovanı (Staggered) Hesaplama
h = b_cap * 0.866
n_rows = int(((eff_boy - b_cap) // h) + 1)
r1 = int(eff_en // b_cap)
r2 = int((eff_en - (b_cap/2)) // b_cap)

toplam_staggered = 0
for i in range(n_rows):
    toplam_staggered += r1 if i % 2 == 0 else r2

# En verimlisini seç
en_iyi_tek = max(toplam_grid, toplam_staggered)
toplam_bobin_konteyner = en_iyi_tek * kat * k_kapasite[k_tipi]
toplam_tonaj = (toplam_bobin_konteyner * b_kg) / 1000

# 3. GÖRSEL SONUÇLAR
c1, c2, c3, c4 = st.columns(4)
c1.metric("Palet Başı (Kat)", f"{en_iyi_tek} Adet")
c2.metric(f"{kat} Kat Toplam", f"{en_iyi_tek * kat} Adet")
c3.metric(f"Konteyner ({k_tipi})", f"{toplam_bobin_konteyner} Adet")
c4.metric("Toplam Ağırlık", f"{toplam_tonaj:.2f} Ton")

st.divider()

# Tasarım Şeması Bilgisi
col_a, col_b = st.columns(2)
with col_a:
    st.subheader("📋 Yükleme Detayı")
    st.info(f"""
    - **Dizilim Yöntemi:** {"Arı Kovanı (Girintili)" if toplam_staggered > toplam_grid else "Düz (Grid)"}
    - **Palet Başı Ağırlık:** {en_iyi_tek * kat * b_kg:.1f} kg
    - **Konteyner Palet Sayısı:** {k_kapasite[k_tipi]} Adet
    """)



with col_b:
    st.subheader("⚠️ Lojistik Uyarılar")
    if toplam_tonaj > 26:
        st.error("DİKKAT: Toplam ağırlık 26 tonu geçiyor! Konteyner sınırlarını kontrol edin.")
    else:
        st.success("Ağırlık limitleri dahilinde görünüyor.")