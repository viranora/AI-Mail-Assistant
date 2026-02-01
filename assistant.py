import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

class MailAssistant:
    def __init__(self):
        # --- 1. NLP Motoru (Makine Öğrenmesi) ---
        # Tfidf: Metni vektörleştirir.
        # MultinomialNB: Olasılık tabanlı sınıflandırma yapar.
        self.model = make_pipeline(TfidfVectorizer(stop_words='english'), MultinomialNB())
        self.is_trained = False
        
        # --- 2. Kural Tabanlı Ayarlar (Mühendislik Mantığı) ---
        self.vip_list = ['boss@company.com', 'mom@family.com', 'ceo@company.com']
        self.panic_words = ['urgent', 'asap', 'deadline', 'immediate', 'failed', 'error', 'critical']

    def train(self, df):
        """
        Veri setini alır ve NLP modelini eğitir.
        """
        print("🧠 Model eğitimi başlıyor...")
        X = df['subject'] + " " + df['body']
        y = df['label']
        
        self.model.fit(X, y)
        self.is_trained = True
        print("✅ Model eğitildi ve göreve hazır.")

    def predict_category(self, subject, body):
        """
        ML kullanarak tahmin yapar.
        """
        if not self.is_trained:
            raise Exception("HATA: Model eğitilmedi!")
        
        full_text = subject + " " + body
        return self.model.predict([full_text])[0]

    def calculate_urgency(self, sender, subject, body):
        """
        Regex ve kurallar ile aciliyet puanı hesaplar.
        """
        score = 0
        reasoning = []
        
        # Analiz için metni küçük harfe çevir
        full_text = (subject + " " + body).lower()

        # KURAL 1: VIP Gönderici (+50 Puan)
        if sender in self.vip_list:
            score += 50
            reasoning.append("VIP Sender")

        # KURAL 2: Panik Kelimeleri (+10 Puan)
        for word in self.panic_words:
            if re.search(r'\b' + re.escape(word) + r'\b', full_text):
                score += 10
                reasoning.append(f"Keyword: {word}")

        # KURAL 3: Caps Lock Konu Başlığı (+20 Puan)
        if len(subject) > 5 and sum(1 for c in subject if c.isupper()) / len(subject) > 0.7:
            score += 20
            reasoning.append("Caps Lock Subject")

        # KURAL 4: Zaman İfadeleri (+15 Puan)
        time_patterns = [r'\b\d{1,2}\s?(am|pm|hours|mins)\b', r'\btomorrow\b', r'\btonight\b', r'\btoday\b']
        for pattern in time_patterns:
            if re.search(pattern, full_text):
                score += 15
                reasoning.append("Time Sensitive")
                break 

        final_score = min(100, score)
        return final_score, reasoning

    def process_email(self, email_data):
        """
        Tüm sistemi birleştiren ana fonksiyon.
        """
        sender = email_data.get('sender', '')
        subject = email_data.get('subject', '')
        body = email_data.get('body', '')

        # 1. Kategori Tahmini (ML)
        category = self.predict_category(subject, body)

        # 2. Aciliyet Hesabı (Rule-Based)
        score, reasons = self.calculate_urgency(sender, subject, body)

        # --- KRİTİK MÜDAHALE (SAFETY OVERRIDE) ---
        # Eğer gönderici VIP ise ve model aptallık edip 'Spam' dediyse, düzelt.
        if "VIP Sender" in reasons and category == "Spam":
            category = "Important_Override" 
            reasons.append("ML Override by VIP Rule")
        # ----------------------------------------

        # 3. Aksiyon Kararı
        if score >= 80:
            action = "IMMEDIATE_ACTION"
        elif score >= 50:
            action = "READ_SOON"
        else:
            action = "REVIEW_LATER"

        # 4. Final Rapor
        return {
            "Category": category,
            "Urgency_Score": score,
            "Reasoning": reasons,
            "Action_Required": action,
            "Original_Subject": subject
        }