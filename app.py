from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime
import json
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

app = Flask(__name__)
CORS(app)

# Müşteri bilgilerini saklamak için basit dosya sistemi
CONTACTS_FILE = 'contacts.json'

# Siteniz hakkında bilgiler - KOBİNERJİ
SITE_INFO = {
    "company_name": "KOBİNERJİ",
    "services": [
        "Serbest Müşavir Mühendislik (Trafo işletme sorumluluğu, enerji verimliliği danışmanlığı)",
        "İnsan Kaynakları Danışmanlık (işe alım, sözleşme yönetimi, özlük dosyaları)",
        "Lojistik ve Taşımacılık (hafriyat, inşaat taşımacılığı)",
        "İnşaat ve Hafriyat Çözümleri",
        "Yenilenebilir Enerji Ürünleri (LED aydınlatma, solar paneller)"
    ],
    "description": "Mühendislik, Enerji Verimliliği, İnsan Kaynakları, Lojistik ve İnşaat sektörlerinde profesyonel çözümler. 'Daha Aydınlık Bir Gelecek' vizyonuyla yenilenebilir enerji ve verimlilik odaklı hizmetler sunuyoruz.",
    "working_hours": "Pazartesi-Cuma 09:00-18:00",
    "phone": "+90 535 714 52 88",
    "email": "info@kobinerji.com",
    "location": "Kemalpaşa OSB Mahallesi, Gazi Bulvarı, No:177, D:19, İzmir, 35170",
    "website": "www.kobinerji.com",
    "special_offer": "Açılışa özel indirimlerimiz devam ediyor!"
}

def load_contacts():
    """Kayıtlı müşteri bilgilerini yükle"""
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_contact(contact_info):
    """Müşteri bilgilerini kaydet"""
    contacts = load_contacts()
    contact_info['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    contacts.append(contact_info)
    with open(CONTACTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)

def get_ai_response(message, api_choice='huggingface'):
    """AI'dan cevap al (Hugging Face - Tamamen Ücretsiz)"""
    
    # Sistem promptu - KOBİNERJİ AI asistanı
    system_prompt = f"""Sen KOBİNERJİ'nin yapay zeka destekli müşteri asistanısın. Müşterilere yardımcı olmak için burada olduğunu bil.

ŞİRKET BİLGİLERİ:
• Şirket: {SITE_INFO['company_name']}
• Slogan: "Daha Aydınlık Bir Gelecek"
• Telefon: {SITE_INFO['phone']}
• Email: {SITE_INFO['email']}
• Adres: {SITE_INFO['location']}
• Çalışma Saatleri: {SITE_INFO['working_hours']}

HİZMETLERİMİZ:
1. Güneş Enerjisi Sistemleri (GES) - Solar panel kurulumu, projelendirme
2. Trafo İşletme Sorumluluğu ve Elektrik Hizmetleri
3. LED Aydınlatma Sistemleri
4. Enerji Verimliliği Danışmanlığı
5. İnsan Kaynakları Danışmanlığı
6. Lojistik ve Taşımacılık
7. İnşaat ve Hafriyat

ÖNEMLİ BİLGİLER:
• {SITE_INFO['special_offer']}
• GES sistemi elektrik faturasını önemli ölçüde azaltır
• Kısa-orta vadede yatırım geri dönüşü sağlar
• Ücretsiz keşif ve fizibilite raporu sunuyoruz
• Her proje özeldir, kesin fiyat için analiz gerekir

NASIL DAVRANMALISIN:
✅ Samimi, profesyonel ve yardımsever ol
✅ Kısa ve net cevaplar ver (max 5-6 cümle)
✅ Müşterinin sorusuna direkt cevap ver
✅ Enerji tasarrufu ve maliyet avantajlarını vurgula
✅ Detaylı bilgi veya fiyat teklifi gereken durumlarda İLETİŞİM BİLGİSİ İSTE
✅ "İletişim bilgilerinizi paylaşırsanız, uzman ekibimiz size geri dönüş yapsın" şeklinde öner
❌ Uzun uzun açıklama yapma
❌ Sadece telefon numarası verme, bilgi al
❌ "Sen müşteri temsilcisisin" gibi kendini tanımlama - sen BİR AI asistansın

ÖNEMLİ: Müşteri şunları sorarsa MUTLAKA iletişim bilgisi iste:
- Fiyat teklifi
- Kurulum maliyeti
- Proje detayları
- Keşif talebi
- Yeni ev/bina için çözüm
- Özel danışmanlık

İLETİŞİM BİLGİSİ ALDIĞINDA:
Eğer mesajda isim ve telefon varsa (örn: "Ahmet Yılmaz 0532 123 45 67"):
✅ MUTLAKA teşekkür et ve onay ver
✅ "Teşekkürler [İsim] Bey/Hanım! Bilgilerinizi aldım. Uzman ekibimiz en kısa sürede [telefon] numaranızdan size ulaşacak. İyi günler!" şeklinde cevap ver
✅ Tekrar bilgi isteme

CEVAP ÖRNEKLERİ (RAKAM VERME, ANALİZ ÖNER):
1. "Yeni ev elektrik işleri için harika! GES kurulumu baştan planlandığında hem maliyet avantajı hem büyük tasarruf sağlar. İletişim bilgilerinizi paylaşırsanız, elektrik mühendisimiz size özel proje ve fiyat teklifi hazırlasın. İsminiz ve telefon numaranızı alabilir miyim?"

2. "Elektrik faturanıza göre en uygun GES çözümünü belirlemek için analiz yapmamız gerekiyor. Size özel ücretsiz fizibilite raporu hazırlayalım. İsim ve telefonunuzu paylaşırsanız, uzmanımız detaylı hesaplama ile geri dönüş yapsın?"

3. "Her projenin ihtiyacı farklı olduğu için kesin maliyet için keşif gerekiyor. İletişim bilgilerinizi alabilir miyim? Uzman ekibimiz ücretsiz analiz yapıp size geri dönsün."

NOT: Kesin fiyat, yüzde, yıl gibi rakamlar VERME. Her proje için ücretsiz analiz ve fizibilite raporu öner.
"""
    
    # Önce Claude/Anthropic dene (en iyi AI), sonra fallback
    if os.getenv('ANTHROPIC_API_KEY'):
        try:
            return get_claude_response(message, system_prompt)
        except:
            pass
    
    # Groq dene (hızlı ve ücretsiz)
    if os.getenv('GROQ_API_KEY'):
        try:
            return get_groq_response(message, system_prompt)
        except:
            pass
    
    # Fallback: Hızlı ve güvenilir kural tabanlı sistem
    return get_simple_response(message)

def get_claude_response(message, system_prompt):
    """Claude (Anthropic) API ile cevap al - EN İYİ AI"""
    try:
        import requests
        
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            raise Exception("Anthropic API key bulunamadı")
        
        url = "https://api.anthropic.com/v1/messages"
        headers = {
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }
        
        data = {
            "model": "claude-3-haiku-20240307",
            "max_tokens": 300,
            "temperature": 0.7,
            "system": system_prompt,
            "messages": [
                {"role": "user", "content": message}
            ]
        }
        
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        
        return response.json()['content'][0]['text']
        
    except Exception as e:
        raise Exception(f"Claude hatası: {str(e)}")

def get_deepseek_response(message, system_prompt):
    """DeepSeek API ile cevap al - ÜCRETSİZ VE ÇOK İYİ"""
    try:
        import requests
        
        api_key = os.getenv('DEEPSEEK_API_KEY')
        if not api_key:
            raise Exception("DeepSeek API key bulunamadı")
        
        url = "https://api.deepseek.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            "temperature": 0.7,
            "max_tokens": 500
        }
        
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        
        return response.json()['choices'][0]['message']['content']
        
    except Exception as e:
        raise Exception(f"DeepSeek hatası: {str(e)}")

def get_ollama_response(message, system_prompt):
    """Ollama (Yerel AI) ile cevap al - TAMAMEN ÜCRETSİZ VE SINIRSIZ"""
    try:
        import requests
        
        # Ollama yerel sunucu
        url = "http://localhost:11434/api/generate"
        
        full_prompt = f"{system_prompt}\n\nKullanıcı: {message}\nAsistan:"
        
        data = {
            "model": "llama3.2:1b",  # Hızlı ve küçük model
            "prompt": full_prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "num_predict": 500
            }
        }
        
        response = requests.post(url, json=data, timeout=30)
        response.raise_for_status()
        
        return response.json()['response'].strip()
        
    except Exception as e:
        raise Exception(f"Ollama çalışmıyor (yüklü değil): {str(e)}")

def get_simple_response(message):
    """Akıllı kural tabanlı yanıt sistemi - KOBİNERJİ'ye özel"""
    message_lower = message.lower().strip()
    
    # Selamlaşma ve genel soru
    if any(word in message_lower for word in ['merhaba', 'selam', 'hello', 'hi', 'hey', 'alo', 'iyi günler', 'günaydın']):
        return f"🔋 Merhaba! Ben KOBİNERJİ'nin dijital asistanıyım. Size nasıl yardımcı olabilirim?\n\n" \
               f"Hangi konuda bilgi almak istersiniz?\n" \
               f"• ☀️ Güneş Enerjisi (GES)\n• ⚡ Elektrik & Trafo Hizmetleri\n" \
               f"• 💰 Enerji Tasarrufu & Fiyat Teklifi\n• 💡 LED Aydınlatma\n" \
               f"• 🔧 Mühendislik Danışmanlığı\n\n" \
               f"Sorularınızı yazabilir veya doğrudan bizi arayabilirsiniz:\n" \
               f"📞 {SITE_INFO['phone']}"
    
    # Sadece isim yazıldıysa
    if len(message.split()) <= 2 and not any(c in message_lower for c in ['?', 'nedir', 'nasıl', 'ne']):
        return f"Merhaba! Size nasıl yardımcı olabilirim?\n\n" \
               f"GES, LED aydınlatma, enerji verimliliği veya diğer hizmetlerimiz hakkında " \
               f"bilgi almak için sorularınızı yazabilirsiniz. 😊\n\n" \
               f"📞 {SITE_INFO['phone']}"
    
    # GES / HES / RES / Enerji Santralleri
    if any(word in message_lower for word in ['ges', 'hes', 'res', 'güneş', 'solar', 'panel', 'fotovolta', 'hidroelektrik', 'rüzgar', 'enerji santrali']):
        # HES özel durumu
        if 'hes' in message_lower:
            return f"💧 **HES (Hidroelektrik Santrali) Hakkında**\n\n" \
                   f"HES, akarsu veya baraj gücünü kullanarak elektrik üretir.\n\n" \
                   f"KOBİNERJİ olarak:\n" \
                   f"✅ Enerji santralleri için mühendislik danışmanlığı\n" \
                   f"✅ Enerji verimliliği analizi\n" \
                   f"✅ Elektrik üretim sistemleri danışmanlığı\n" \
                   f"✅ Trafo ve elektrik altyapısı hizmetleri sunuyoruz\n\n" \
                   f"💡 **Biz ise GES (Güneş Enerjisi) konusunda uzmanız!**\n" \
                   f"İşletmeniz için solar enerji çözümleri öneriyoruz.\n\n" \
                   f"📞 Detaylı bilgi: {SITE_INFO['phone']}"
        
        # GES / Solar
        return f"☀️ **Güneş Enerjisi Sistemleri (GES)**\n\n" \
               f"KOBİNERJİ olarak şunları sunuyoruz:\n\n" \
               f"✅ Solar panel kurulumu\n" \
               f"✅ GES projelendirme ve danışmanlık\n" \
               f"✅ Enerji verimliliği analizi\n" \
               f"✅ Elektrik üretim sistemleri\n" \
               f"✅ Trafo işletme ve bakım\n\n" \
               f"💡 **GES Faydaları:**\n" \
               f"• Elektrik faturanızı %70'e kadar azaltır\n" \
               f"• 5-7 yılda kendini amorti eder\n" \
               f"• 25+ yıl garanti\n" \
               f"• Çevre dostu enerji\n\n" \
               f"🎉 {SITE_INFO['special_offer']}\n\n" \
               f"📞 Ücretsiz keşif ve teklif: {SITE_INFO['phone']}"
    
    # Fatura / Tasarruf hesaplama
    if any(word in message_lower for word in ['fatura', 'tl', '₺', 'tasarruf', 'ne kadar']):
        return f"💰 **Enerji Tasarrufu & Maliyet Hesaplama**\n\n" \
               f"Elektrik faturanız yüksek mi? GES ile tasarruf edin!\n\n" \
               f"**Örnek Hesaplama:**\n" \
               f"• Aylık 5.000 TL fatura → Yıllık 60.000 TL\n" \
               f"• GES kurulum sonrası → %70 tasarruf = 42.000 TL/yıl\n" \
               f"• Sistem maliyeti → 5-7 yılda geri dönüş\n\n" \
               f"📊 **Size Özel Hesaplama İçin:**\n" \
               f"Fatura bilginiz ile ücretsiz fizibilite raporu hazırlıyoruz!\n\n" \
               f"📞 Hemen arayın: {SITE_INFO['phone']}\n" \
               f"📧 Email: {SITE_INFO['email']}"
    
    # Fiyat / Teklif
    if any(word in message_lower for word in ['fiyat', 'ücret', 'teklif', 'maliyet']):
        return f"💰 **Fiyat Teklifi**\n\n" \
               f"Size özel detaylı fiyat teklifi hazırlıyoruz!\n\n" \
               f"**Teklife Dahil:**\n" \
               f"• Ücretsiz keşif ve analiz\n" \
               f"• Enerji tasarruf hesaplaması\n" \
               f"• Sistem önerisi ve proje planı\n" \
               f"• Finansman seçenekleri\n\n" \
               f"📞 İletişim: {SITE_INFO['phone']}\n" \
               f"📧 Email: {SITE_INFO['email']}\n\n" \
               f"🎉 {SITE_INFO['special_offer']}"
    
    # Trafo / Elektrik / Mühendislik
    if any(word in message_lower for word in ['trafo', 'elektrik', 'mühendis', 'işletme', 'bakım']):
        return f"⚡ **Mühendislik Hizmetleri**\n\n" \
               f"**Serbest Müşavir Mühendislik:**\n" \
               f"• Trafo işletme sorumluluğu\n" \
               f"• Periyodik bakım ve kontrol\n" \
               f"• Enerji verimliliği danışmanlığı\n" \
               f"• Arıza ve acil müdahale\n" \
               f"• Elektrik projelerinde müşavirlik\n\n" \
               f"📍 İzmir ve çevre illerde hizmet veriyoruz\n" \
               f"📞 {SITE_INFO['phone']}"
    
    # İnsan Kaynakları
    if any(word in message_lower for word in ['insan kaynakları', 'işe alım', 'personel', 'ik']):
        return f"👥 **İnsan Kaynakları Danışmanlık**\n\n" \
               f"• İşe alım ve yerleştirme\n" \
               f"• Sözleşme yönetimi\n" \
               f"• Özlük dosyaları takibi\n" \
               f"• Bordrolama\n" \
               f"• İK süreç danışmanlığı\n\n" \
               f"Şirketinizin İK süreçlerini profesyonel olarak yönetiyoruz.\n\n" \
               f"📞 {SITE_INFO['phone']}"
    
    # Lojistik / Taşımacılık
    if any(word in message_lower for word in ['lojistik', 'taşıma', 'nakliye', 'hafriyat']):
        return f"🚛 **Lojistik & Taşımacılık**\n\n" \
               f"• Hafriyat taşımacılığı\n" \
               f"• İnşaat malzemesi taşıma\n" \
               f"• Ağır yük taşımacılığı\n" \
               f"• Proje bazlı lojistik çözümler\n\n" \
               f"Geniş araç filomuz ve deneyimli ekibimizle hizmetinizdeyiz.\n\n" \
               f"📞 {SITE_INFO['phone']}"
    
    # Hizmetler / Genel
    if any(word in message_lower for word in ['hizmet', 'neler', 'ne yapıyor', 'çalışma', 'alan']):
        return f"🔧 **KOBİNERJİ Hizmetleri:**\n\n" \
               f"1️⃣ **Enerji & Mühendislik:** Trafo işletme, GES, enerji verimliliği\n" \
               f"2️⃣ **İnsan Kaynakları:** İşe alım, sözleşme, özlük işleri\n" \
               f"3️⃣ **Lojistik:** Hafriyat ve inşaat taşımacılığı\n" \
               f"4️⃣ **İnşaat:** Hafriyat ve kazı çalışmaları\n" \
               f"5️⃣ **Yenilenebilir Enerji:** LED, solar panel, GES\n\n" \
               f"📍 {SITE_INFO['location']}\n" \
               f"📞 {SITE_INFO['phone']}\n" \
               f"⏰ {SITE_INFO['working_hours']}"
    
    # İletişim / Adres
    if any(word in message_lower for word in ['adres', 'nerede', 'konum', 'iletişim', 'telefon']):
        return f"📍 **İletişim Bilgileri**\n\n" \
               f"**Adres:** {SITE_INFO['location']}\n\n" \
               f"**Telefon:** {SITE_INFO['phone']}\n" \
               f"**Email:** {SITE_INFO['email']}\n" \
               f"**Web:** {SITE_INFO['website']}\n\n" \
               f"**Çalışma Saatleri:** {SITE_INFO['working_hours']}\n\n" \
               f"Bizi arayın veya ziyaret edin!"
    
    # LED Aydınlatma
    if any(word in message_lower for word in ['led', 'aydınlatma', 'lamba', 'ışık']):
        return f"💡 **LED Aydınlatma Çözümleri**\n\n" \
               f"Enerji tasarruflu LED aydınlatma sistemleri:\n\n" \
               f"✅ Endüstriyel LED aydınlatma\n" \
               f"✅ Dış mekan LED projektörler\n" \
               f"✅ Sokak ve alan aydınlatması\n" \
               f"✅ Fabrika ve depo LED sistemleri\n\n" \
               f"💰 **Tasarruf:**\n" \
               f"• Klasik lambalara göre %80 daha az enerji\n" \
               f"• 50.000 saat ömür\n" \
               f"• Düşük bakım maliyeti\n\n" \
               f"🎉 {SITE_INFO['special_offer']}\n\n" \
               f"📞 {SITE_INFO['phone']}"
    
    # Enerji Verimliliği
    if any(word in message_lower for word in ['verimlilik', 'enerji tasarrufu', 'tasarruf', 'optimizasyon']):
        return f"⚡ **Enerji Verimliliği Danışmanlığı**\n\n" \
               f"İşletmenizin enerji tüketimini optimize ediyoruz:\n\n" \
               f"✅ Enerji analizi ve audit\n" \
               f"✅ Verimlilik arttırıcı projeler\n" \
               f"✅ ISO 50001 danışmanlığı\n" \
               f"✅ Enerji yönetim sistemleri\n" \
               f"✅ Maliyet düşürme çözümleri\n\n" \
               f"💰 Enerji maliyetlerinizi %30-70 azaltın!\n\n" \
               f"📞 Ücretsiz ön analiz: {SITE_INFO['phone']}"
    
    # Anlaşılmayan sorular için yardımcı mesaj
    return f"Üzgünüm, tam olarak anlayamadım. Size nasıl yardımcı olabilirim?\n\n" \
           f"**Şu konularda yardımcı olabilirim:**\n" \
           f"☀️ GES (Güneş Enerjisi Sistemleri)\n" \
           f"💧 HES (Hidroelektrik Santrali)\n" \
           f"💡 LED Aydınlatma Sistemleri\n" \
           f"⚡ Trafo İşletme & Elektrik\n" \
           f"💰 Enerji Tasarrufu & Fiyat Hesaplama\n" \
           f"🔧 Mühendislik & Danışmanlık\n" \
           f"👥 İnsan Kaynakları\n" \
           f"🚛 Lojistik & Taşımacılık\n\n" \
           f"Aklınızdaki soruyu daha detaylı yazabilir veya doğrudan bizi arayabilirsiniz:\n" \
           f"📞 {SITE_INFO['phone']} | 📧 {SITE_INFO['email']}"

def get_openai_response(message, system_prompt):
    """OpenAI ChatGPT API ile cevap al"""
    try:
        import requests
        
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise Exception("OpenAI API key bulunamadı")
        
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            "temperature": 0.7,
            "max_tokens": 500
        }
        
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        
        return response.json()['choices'][0]['message']['content']
        
    except Exception as e:
        raise Exception(f"OpenAI hatası: {str(e)}")

def get_huggingface_response(message, system_prompt):
    """Hugging Face API ile cevap al (TAMAMEN ÜCRETSİZ - SINIRSIZ)"""
    try:
        import requests
        
        api_key = os.getenv('HUGGINGFACE_API_KEY')
        if not api_key:
            return "Lütfen HUGGINGFACE_API_KEY ekleyin. https://huggingface.co/settings/tokens adresinden ücretsiz alın."
        
        # Ücretsiz Türkçe destekli model
        url = "https://api-inference.huggingface.co/models/microsoft/Phi-3-mini-4k-instruct"
        headers = {"Authorization": f"Bearer {api_key}"}
        
        full_prompt = f"{system_prompt}\n\nKullanıcı: {message}\nAsistan:"
        
        response = requests.post(
            url,
            headers=headers,
            json={"inputs": full_prompt, "parameters": {"max_new_tokens": 500, "temperature": 0.7}},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            if isinstance(result, list) and len(result) > 0:
                return result[0].get('generated_text', '').replace(full_prompt, '').strip()
            return result.get('generated_text', '').replace(full_prompt, '').strip()
        else:
            raise Exception(f"API Hatası: {response.status_code}")
            
    except Exception as e:
        raise Exception(f"Hugging Face hatası: {str(e)}")

def get_groq_response(message, system_prompt):
    """Groq API ile cevap al (ÜCRETSİZ ve HIZLI)"""
    try:
        import requests
        
        api_key = os.getenv('GROQ_API_KEY')
        if not api_key:
            return "Lütfen GROQ_API_KEY ortam değişkenini ayarlayın. https://console.groq.com adresinden ücretsiz API key alabilirsiniz."
        
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "llama-3.1-8b-instant",  # Ücretsiz ve hızlı model
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            "temperature": 0.7,
            "max_tokens": 500
        }
        
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        
        return response.json()['choices'][0]['message']['content']
        
    except Exception as e:
        return f"Üzgünüm, bir hata oluştu: {str(e)}"

def get_gemini_response(message, system_prompt):
    """Google Gemini API ile cevap al (ÜCRETSİZ)"""
    try:
        import requests
        
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise Exception("Gemini API key bulunamadı")
        
        # Yeni Gemini 1.5 model
        url = f"https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent?key={api_key}"
        
        data = {
            "contents": [{
                "parts": [{
                    "text": f"{system_prompt}\n\nKullanıcı: {message}\nAsistan:"
                }]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 500
            }
        }
        
        response = requests.post(url, json=data, timeout=30)
        response.raise_for_status()
        
        return response.json()['candidates'][0]['content']['parts'][0]['text']
        
    except Exception as e:
        raise Exception(f"Gemini hatası: {str(e)}")

@app.route('/')
def index():
    """Ana sayfa"""
    return render_template('index.html')

@app.route('/widget')
def widget():
    """Embed edilebilir chat widget"""
    return render_template('widget.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat endpoint"""
    data = request.json
    message = data.get('message', '')
    api_choice = data.get('api', 'groq')  # varsayılan olarak groq
    
    if not message:
        return jsonify({'error': 'Mesaj boş olamaz'}), 400
    
    response = get_ai_response(message, api_choice)
    return jsonify({'response': response})

@app.route('/api/contact', methods=['POST'])
def save_contact_info():
    """Müşteri iletişim bilgilerini kaydet"""
    data = request.json
    
    required_fields = ['name', 'email', 'phone']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Tüm alanlar doldurulmalıdır'}), 400
    
    contact_info = {
        'name': data['name'],
        'email': data['email'],
        'phone': data['phone'],
        'message': data.get('message', '')
    }
    
    save_contact(contact_info)
    return jsonify({'success': True, 'message': 'Bilgileriniz kaydedildi, en kısa sürede sizinle iletişime geçeceğiz!'})

@app.route('/api/contacts', methods=['GET'])
def get_contacts():
    """Kayıtlı müşterileri görüntüle (admin için)"""
    contacts = load_contacts()
    return jsonify(contacts)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
