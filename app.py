import streamlit as st

st.title("Konut Birikimi Hesaplama")

baslangic_yasi = st.number_input("Başlangıç Yaşı", value=25)
bitis_yasi = st.number_input("Bitiş Yaşı", value=65)

aylik_birikim = st.number_input("Aylık Birikim (TL)", value=3000)
ev_fiyati = st.number_input("Ev Fiyatı (TL)", value=1250000)
aylik_kira = st.number_input("Aylık Kira Geliri (TL)", value=8000)

pesinat_orani = st.slider("Peşinat Oranı", 0.1, 0.5, 0.20)
kredi_suresi_yil = st.number_input("Kredi Süresi (Yıl)", value=15)

if st.button("Hesapla"):

    toplam_ay = (bitis_yasi - baslangic_yasi) * 12
    pesinat = ev_fiyati * pesinat_orani
    kredi_miktari = ev_fiyati - pesinat
    aylik_kredi = kredi_miktari / (kredi_suresi_yil * 12)

    nakit = 0
    ev_sayisi = 0
    krediler = []

    for ay in range(toplam_ay):

        nakit += aylik_birikim
        nakit += ev_sayisi * aylik_kira

        for i in range(len(krediler)):
            if krediler[i] > 0:
                nakit -= aylik_kredi
                krediler[i] -= 1

        while nakit >= pesinat:
            nakit -= pesinat
            ev_sayisi += 1
            krediler.append(kredi_suresi_yil * 12)

    toplam_kira = ev_sayisi * aylik_kira

    st.success(f"65 yaşında sahip olunan ev sayısı: {ev_sayisi}")
    st.success(f"Aylık kira geliri: {toplam_kira} TL")