import streamlit as st

st.set_page_config(page_title="Küçük ve Büyük Ünlü Uyumu Kontrolü", page_icon="🔤", layout="centered")

# --- Başlık ---
st.markdown(
    "<h1 style='text-align:center; color:#0066cc;'>🔤 Küçük ve Büyük Ünlü Uyumu Kontrolü</h1>",
    unsafe_allow_html=True
)
isim = st.text_input("Bir kelime giriniz:").lower()  # 🔹 Artık metin girişi
secim = st.radio("KUU veya BÜU Seçiniz", ["KUU", "BÜU"], horizontal=True)

if st.button("BUL") and isim:
    if secim == "KUU":
        kalinlar = ["a", "ı", "o", "u"]
        inceler = ["e", "i", "ö", "ü"]
        unluler = kalinlar + inceler

        a = []
        b = []

        for i, harf in enumerate(isim):
            if harf not in unluler:
                a.append(True)
            else:
                a.append(False)

        for i in range(len(a) - 1):
            if a[i] is a[i + 1]:
                b.append("1")
            else:
                b.append("2")

        if len(isim) > 3:
            if b.count("1") == 1:
                sonuc = "KÜU UYMAZ ❌"
            else:
                sonuc = "KÜU UYAR ✅"
        else:
            sonuc = "KÜU Uygulanamaz"

    else:  # BÜU seçiliyse
        kalinlar = ["a", "ı", "o", "u"]
        inceler = ["e", "i", "ö", "ü"]

        kalinsay = 0
        incesay = 0

        for harf in isim:
            if harf in kalinlar:
                kalinsay += 1
            elif harf in inceler:
                incesay += 1

        if kalinsay + incesay == 1:
            sonuc = "BÜU Aranmaz (tek ünlü)"
        elif kalinsay * incesay == 0:
            sonuc = "BÜU Uyar ✅"
        else:
            sonuc = "BÜU Uymaz ❌"

    # --- Sonuç Kutusu ---
    st.markdown(
        f"""
        <div style="background: linear-gradient(135deg, #E8F8F5, #D6EAF8);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0px 2px 10px #d0d0d0;">
        <h3 style="color:#007ACC;">Sonuç</h3>
        <p style="font-size:17px;">Kontrol Türü: <b>{secim}</b></p>
        <p style="font-size:17px;">Kelime: <b>{isim}</b></p>
        <p style="font-size:17px;">Sonuç: <b>{sonuc}</b></p>
        </div>
        """,
        unsafe_allow_html=True
    )
