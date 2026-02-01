import pandas as pd
import json
from assistant import MailAssistant

# Terminal çıktısı geniş olsun
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

def main():
    print("⚙️  Sistem başlatılıyor...")
    
    # 1. Veriyi Yükle
    try:
        df = pd.read_csv('dataset.csv')
    except FileNotFoundError:
        print("❌ HATA: dataset.csv bulunamadı.")
        return

    # 2. Asistanı Eğit
    assistant = MailAssistant()
    assistant.train(df)
    print("✅ Sistem hazır ve eğitildi.\n")

    # 3. Simülasyon Verileri (Sanki API'ye gelmiş gibi)
    incoming_emails = [
        {
            "sender": "boss@company.com", 
            "subject": "URGENT: SERVER DOWN", 
            "body": "The production database is failing. We need to fix this ASAP."
        },
        {
            "sender": "newsletter@marketing.com", 
            "subject": "50% Off Shoes", 
            "body": "Buy now pay later with free shipping."
        },
        {
            "sender": "colleague@company.com",
            "subject": "Lunch?",
            "body": "Going to Burger King, want anything?"
        },
        {
            "sender": "mom@family.com",
            "subject": "Are you okay?",
            "body": "Call me tonight please."
        }
    ]

    print("📡 GELEN MAİLLER İŞLENİYOR...\n")
    
    # 4. İşleme ve Ekrana Basma
    for email in incoming_emails:
        result = assistant.process_email(email)
        
        # JSON formatında güzel çıktı
        print(json.dumps(result, indent=2, ensure_ascii=False))
        print("-" * 40)

if __name__ == "__main__":
    main()