# 🤖 Kendi AI Chatbotunuz

Wix'teki bottan çok daha akıllı, **ücretsiz** ve müşteri bilgilerini toplayan profesyonel AI chatbot!

## ✨ Özellikler

- ✅ **Ücretsiz AI** (Groq veya Google Gemini)
- ✅ **Akıllı Cevaplar** - Sitenize özel yanıtlar
- ✅ **Müşteri Bilgileri Toplar** - İsim, telefon, email
- ✅ **Embed Edilebilir** - Herhangi bir siteye eklenebilir
- ✅ **Kolay Özelleştirme** - Kendi bilgilerinizi girin
- ✅ **Türkçe Destek**

## 🚀 Hızlı Kurulum

### 1. API Key Alın (ÜCRETSİZ)

**Groq API (Önerilen - Çok Hızlı):**
1. https://console.groq.com adresine gidin
2. Ücretsiz hesap oluşturun
3. API Key oluşturun

**VEYA**

**Google Gemini API:**
1. https://makersuite.google.com/app/apikey adresine gidin
2. Ücretsiz API Key alın

### 2. Kurulum

```powershell
# Python paketlerini yükle
pip install -r requirements.txt

# .env dosyası oluştur
copy .env.example .env
```

### 3. API Key'i Ayarlayın

`.env` dosyasını açın ve API key'inizi yapıştırın:

```
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
```

### 4. Siteniz Hakkında Bilgileri Girin

`app.py` dosyasını açın ve `SITE_INFO` kısmını düzenleyin:

```python
SITE_INFO = {
    "company_name": "Şirketinizin Adı",
    "services": ["Web Tasarım", "SEO", "Sosyal Medya"],
    "description": "10 yıldır dijital pazarlama hizmeti veriyoruz",
    "working_hours": "Pazartesi-Cuma 09:00-18:00",
    "phone": "+90 555 123 45 67",
    "email": "info@siteniz.com"
}
```

### 5. Çalıştırın

```powershell
python app.py
```

Tarayıcınızda açın: http://localhost:5000

## 🌐 Sitenize Nasıl Eklerim?

### HTML Sitenize Eklemek İçin:

```html
<iframe 
    src="http://localhost:5000/widget" 
    width="400" 
    height="600" 
    frameborder="0"
    style="position: fixed; bottom: 20px; right: 20px; border-radius: 10px; box-shadow: 0 4px 20px rgba(0,0,0,0.3);">
</iframe>
```

### Wix'e Eklemek İçin:

1. Wix editörde **"+"** butonuna tıklayın
2. **"Embed"** veya **"HTML iframe"** seçin
3. Yukarıdaki iframe kodunu yapıştırın

## 📊 Müşteri Bilgilerini Görüntüleme

Toplanan müşteri bilgilerini görmek için:

http://localhost:5000/api/contacts

Veya `contacts.json` dosyasını açın.

## 🎨 Renkleri ve Tasarımı Özelleştirme

`templates/index.html` ve `templates/widget.html` dosyalarındaki CSS'i düzenleyebilirsiniz.

## 🚀 Canlıya Alma (Ücretsiz)

### Render.com (Önerilen - Ücretsiz):

1. https://render.com hesabı oluşturun
2. "New Web Service" oluşturun
3. GitHub repo'nuzu bağlayın
4. Deploy edin!

### PythonAnywhere (Ücretsiz):

1. https://www.pythonanywhere.com hesabı oluşturun
2. Dosyaları yükleyin
3. Web app oluşturun

## 💡 İpuçları

- **3 mesajdan sonra** otomatik olarak iletişim formu gösterilir
- Müşteri bilgileri `contacts.json` dosyasına kaydedilir
- AI modelini değiştirmek için arayüzden seçim yapabilirsiniz
- Groq daha hızlı, Gemini daha detaylı cevaplar verir

## 🆘 Sorun mu Var?

**"API Key bulunamadı" hatası:**
- `.env` dosyasını oluşturdunuz mu?
- API key'i doğru yapıştırdınız mı?

**Bot cevap vermiyor:**
- İnternet bağlantınızı kontrol edin
- API key'in geçerli olduğundan emin olun

## 📝 Lisans

Bu proje tamamen ücretsizdir ve istediğiniz gibi kullanabilirsiniz!

---

**Başarılar! 🎉 Artık Wix'ten çok daha iyi bir botunuz var!**
