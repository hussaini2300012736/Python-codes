import webbrowser
import urllib.parse

# Yandex Mail Yapılandırması - şifre gerekmez, tarayıcıda açılır

# E-posta Konusu
SUBJECT = "subject of your email"

# E-posta Gövdesi
EMAIL_BODY = """here will be your email body
"""

# Alıcı listesi - Buraya e-posta adreslerini ekleyin
RECIPIENTS = [
    
    "example@gmail.com"
    # Daha fazla alıcı ekleyebilirsiniz
]


def open_yandex_compose(recipient_email):
    """Yandex Mail'de yeni e-posta penceresi açar"""
    try:
        # URL parametrelerini hazırla
        params = {
            'to': recipient_email,
            'subject': SUBJECT,
            'body': EMAIL_BODY
        }
        
        # Yandex compose URL'ini oluştur
        base_url = "https://mail.yandex.com/compose?"
        url = base_url + urllib.parse.urlencode(params)
        
        # Tarayıcıda aç
        webbrowser.open(url)
        print(f"✓ Tarayıcı açıldı: {recipient_email}")
        return True
        
    except Exception as e:
        print(f"✗ Tarayıcı açılamadı ({recipient_email}): {str(e)}")
        return False


def open_all_compose_windows():
    """Tüm alıcılar için Yandex compose pencerelerini açar"""
    print(f"Toplam {len(RECIPIENTS)} alıcı için tarayıcı sekmeleri açılıyor...\n")
    
    success_count = 0
    
    for i, recipient in enumerate(RECIPIENTS, 1):
        print(f"[{i}/{len(RECIPIENTS)}] Açılıyor: {recipient}")
        
        if open_yandex_compose(recipient):
            success_count += 1
        
        # Tarayıcının her sekmeyi açması için kısa bekleme
        if i < len(RECIPIENTS):
            import time
            time.sleep(1)  # 1 saniye bekle
    
    # Özet rapor
    print("\n" + "="*50)
    print("AÇILAN SEKME RAPORU")
    print("="*50)
    print(f"Açılan sekmeler: {success_count}")
    print(f"Toplam: {len(RECIPIENTS)}")
    print("="*50)
    print("\nHer sekmede:")
    print("1. Logonuzu ekleyin (📎 ek butonundan)")
    print("2. Gerekirse düzenleyin")
    print("3. 'Gönder' butonuna basın")
    print("="*50)


if __name__ == "__main__":
    # Kullanıcı bilgilendirmesi
    print("="*50)
    print("YANDEX MAIL - TOPLU E-POSTA HAZIRLA")
    print("="*50)
    print(f"Alıcı sayısı: {len(RECIPIENTS)}")
    print(f"Konu: {SUBJECT}")
    print("\nHer alıcı için yeni tarayıcı sekmesi açılacak.")
    print("="*50)
    
    confirm = input("\nDevam etmek için ENTER'a basın (İptal: Ctrl+C): ")
    
    open_all_compose_windows()