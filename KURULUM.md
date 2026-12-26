# Adım adım kurulum

## 1. Yapay zekâ anahtarı (Groq)
console.groq.com → hesap aç → API Keys → Create API Key → anahtarı kopyala (bir kez gösterilir). Kart ekleme.

## 2. Veritabanı (Turso)
turso.tech → hesap aç → Create Database. Sonra:
- Veritabanı sayfasındaki `libsql://...` adresini kopyala (TURSO_URL).
- Create Token: Expiration **Never**, izin **Read & Write** (TURSO_TOKEN).

## 3. Kodu GitHub'a yükle
- github.com → New repository → **Private**.
- Zip'i bilgisayarında aç. Depoda "uploading an existing file" ile dosyaları sürükle.
- `.github` klasörü gizli olduğu için yüklenmeyebilir. O zaman: Add file → Create new file →
  ad kutusuna `.github/workflows/scan.yml` yaz → scan.yml içeriğini yapıştır → Commit.

## 4. Anahtarları GitHub'a ekle
Settings → Secrets and variables → Actions → **Secrets** sekmesi → **New repository secret**.
Environment oluşturma. Üç kayıt: `AI_API_KEY`, `TURSO_URL`, `TURSO_TOKEN` (değerlerde tırnak yok).

## 5. Web arayüzü (Streamlit)
share.streamlit.io → GitHub ile giriş → Create app → depoyu seç, Main file: `app.py`.
Advanced settings → Secrets kutusu (tırnaklar gerekli):

    AI_API_KEY = "gsk_..."
    TURSO_URL = "libsql://..."
    TURSO_TOKEN = "..."
    APP_PASSWORD = "kendi-belirledigin-parola"

## 6. Dene
Sitede parolanı gir → kategorileri seç → **Kategorileri kaydet**.
GitHub → Actions → WebScout tarama → Run workflow. 15-30 dakika sürebilir. Sonra siteyi yenile.

## Başka sağlayıcı kullanırsan
OpenAI uyumlu olmalı. `AI_BASE_URL` ve `AI_MODEL` kayıtlarını hem GitHub'a hem Streamlit'e ekle.
