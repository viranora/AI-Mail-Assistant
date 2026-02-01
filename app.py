import streamlit as st
import pandas as pd
import time
from assistant import MailAssistant

# --- SAYFA AYARLARI (Görsellik) ---
st.set_page_config(
    page_title="AI Mail Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS İLE ÖZELLEŞTİRME (Biraz makyaj yapalım) ---
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        height: 3em;
        border-radius: 10px;
    }
    .report-card {
        padding: 20px;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# --- BAŞLIK ---
st.title("🤖 AI Destekli Mail Önceliklendirme Asistanı")
st.markdown("Bu sistem, **Makine Öğrenmesi (NLP)** ve **Kural Tabanlı Analiz** kullanarak e-postalarınızı sınıflandırır ve aciliyetini belirler.")
st.markdown("---")

# --- YAN MENÜ: SİSTEM DURUMU ---
with st.sidebar:
    st.header("⚙️ Sistem Kontrolü")
    
    if 'assistant' not in st.session_state:
        with st.spinner('Yapay Zeka Modeli Yükleniyor...'):
            try:
                # Modeli başlat ve eğit
                df = pd.read_csv('dataset.csv')
                assistant = MailAssistant()
                assistant.train(df)
                
                # Session State'e kaydet (Tekrar tekrar eğitmemek için)
                st.session_state['assistant'] = assistant
                st.success("✅ Model Başarıyla Eğitildi")
                
                # Veri seti istatistiği
                st.metric(label="Eğitim Verisi", value=f"{len(df)} Satır")
                
            except Exception as e:
                st.error(f"Sistem Hatası: {e}")
                st.stop()
    else:
        st.success("✅ Sistem Aktif ve Hazır")
        st.info("Model hafızada tutuluyor.")

    st.markdown("---")
    st.markdown("**Nasıl Çalışır?**")
    st.caption("1. NLP (Naive Bayes) metni okur.")
    st.caption("2. Regex motoru acil kelimeleri tarar.")
    st.caption("3. VIP kuralları devreye girer.")

# --- ANA EKRAN DÜZENİ (2 Sütun) ---
col_input, col_result = st.columns([1, 1], gap="large")

# --- SOL SÜTUN: GİRDİ ALANI ---
with col_input:
    st.subheader("📩 Yeni Mail Girişi")
    st.markdown("Analiz etmek istediğiniz mail bilgilerini girin:")
    
    # Hazır senaryolar butonları (Hızlı test için)
    st.markdown("**Hızlı Senaryolar:**")
    scenario = st.radio("Seçiniz:", ["Boş Form", "Patron (Acil)", "Spam (Reklam)", "Anne (VIP)"], horizontal=True, label_visibility="collapsed")
    
    # Varsayılan değerleri senaryoya göre ayarla
    def_sender, def_subject, def_body = "", "", ""
    
    if scenario == "Patron (Acil)":
        def_sender = "boss@company.com"
        def_subject = "URGENT: SYSTEM FAILURE"
        def_body = "Server is down. Fix it ASAP before the meeting!"
    elif scenario == "Spam (Reklam)":
        def_sender = "offer@shoes.com"
        def_subject = "WIN A FREE IPHONE"
        def_body = "Click here to claim your prize immediately."
    elif scenario == "Anne (VIP)":
        def_sender = "mom@family.com"
        def_subject = "Are you okay?"
        def_body = "Call me when you are free."

    # Form Alanları
    sender = st.text_input("Gönderen (Sender)", value=def_sender, placeholder="örn: boss@company.com")
    subject = st.text_input("Konu (Subject)", value=def_subject, placeholder="örn: Project Update")
    body = st.text_area("İçerik (Body)", value=def_body, height=200, placeholder="Mail içeriğini buraya yapıştırın...")
    
    analyze_btn = st.button("🚀 ANALİZ ET")

# --- SAĞ SÜTUN: SONUÇ RAPORU ---
with col_result:
    st.subheader("📊 Yapay Zeka Raporu")
    
    if analyze_btn:
        if not sender or not subject or not body:
            st.warning("Lütfen tüm alanları doldurun.")
        else:
            with st.spinner("Sinyaller taranıyor..."):
                time.sleep(0.5) # Gerçekçi görünmesi için minik bir bekleme
                
                # Arka plandaki beyni çağır
                assistant = st.session_state['assistant']
                email_data = {"sender": sender, "subject": subject, "body": body}
                result = assistant.process_email(email_data)
                
                # --- SONUÇLARI GÖSTER ---
                
                # 1. ACİLİYET SKORU (Hız Göstergesi Gibi)
                score = result['Urgency_Score']
                
                # Renk belirleme
                if score >= 80:
                    color = "red"
                    msg = "🚨 KRİTİK SEVİYE"
                elif score >= 50:
                    color = "orange"
                    msg = "⚠️ DİKKAT GEREKTİRİR"
                else:
                    color = "green"
                    msg = "✅ DÜŞÜK ÖNCELİK"

                st.markdown(f"""
                <div style="text-align: center; border: 2px solid {color}; padding: 15px; border-radius: 10px;">
                    <h1 style="color: {color}; margin:0;">{score}/100</h1>
                    <p style="margin:0;"><b>{msg}</b></p>
                </div>
                """, unsafe_allow_html=True)
                
                st.progress(score / 100)
                
                st.divider()

                # 2. DETAYLI KARTLAR
                c1, c2 = st.columns(2)
                with c1:
                    st.info(f"**📂 Kategori:**\n\n{result['Category']}")
                with c2:
                    st.warning(f"**⚡ Aksiyon:**\n\n{result['Action_Required']}")

                # 3. NEDENLER (AI Reasoning)
                st.write("🔍 **Tespit Edilen Sinyaller:**")
                if result['Reasoning']:
                    for reason in result['Reasoning']:
                        if "VIP" in reason:
                            st.caption(f"⭐ {reason}")
                        elif "Override" in reason:
                            st.caption(f"🛡️ {reason}")
                        else:
                            st.caption(f"🔸 {reason}")
                else:
                    st.caption("✔️ Özel bir aciliyet sinyali bulunamadı.")

                # 4. JSON ÇIKTISI (Geliştirici Modu)
                with st.expander("🛠️ Geliştirici Verisi (JSON)"):
                    st.json(result)

    else:
        # Boş durumdayken görünecek mesaj
        st.info("Sol taraftan bir mail girin ve 'Analiz Et' butonuna basın.")