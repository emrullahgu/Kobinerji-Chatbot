# KOBİNERJİ AI Chatbot - Render.com Deployment Guide

## 🚀 Render.com'a Deploy Etme

### 1. GitHub'a Yükle

```bash
cd "c:\Users\emrul\OneDrive\Masaüstü\ChatBot"
git init
git add .
git commit -m "KOBİNERJİ AI Chatbot"
git branch -M main
git remote add origin https://github.com/KULLANICI_ADI/kobinerji-chatbot.git
git push -u origin main
```

### 2. Render.com'da Deploy

1. https://render.com adresine gidin
2. GitHub ile giriş yapın
3. **"New +"** → **"Web Service"** seçin
4. Repository'nizi seçin
5. Ayarları yapın:

**Build Settings:**
- **Name:** kobinerji-chatbot
- **Environment:** Python 3
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python app.py`

**Environment Variables (Ekleyin):**
```
ANTHROPIC_API_KEY=your_anthropic_key_here
GROQ_API_KEY=your_groq_key_here
```

*(Render.com'da bu keyleri Environment Variables bölümüne ekleyeceksiniz)*

6. **"Create Web Service"** tıklayın

### 3. Deployment Tamamlandı!

Render size bir URL verecek: `https://kobinerji-chatbot.onrender.com`

### 4. Wix'e Ekleyin

Wix'te HTML iframe ekleyin:

```html
<iframe 
    src="https://kobinerji-chatbot.onrender.com/widget" 
    width="400" 
    height="600" 
    frameborder="0"
    style="position: fixed; bottom: 20px; right: 20px; border-radius: 15px; box-shadow: 0 8px 30px rgba(0,0,0,0.3); z-index: 9999;">
</iframe>
```

## ⚠️ Önemli Notlar

- Ücretsiz plan ilk kullanımda 1-2 dakika bekleme olabilir (cold start)
- Her ay 750 saat ücretsiz (küçük siteler için yeterli)
- .env dosyası GitHub'a gitmesin (zaten .gitignore'da)

## 🔄 Güncelleme

Değişiklik yaptığınızda:
```bash
git add .
git commit -m "Güncelleme"
git push
```

Render otomatik deploy eder!
