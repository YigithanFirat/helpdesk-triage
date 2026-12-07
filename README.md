# Akıllı HelpDesk Triage & Destek Portalı

Kurumsal IT destek süreçlerindeki manuel bilet yönlendirme yükünü azaltmak için **FastAPI**, **Pydantic** ve **SQLAlchemy** ile geliştirilmiş asenkron bilet analiz, yönlendirme ve takip sistemi.

## Özellikler

- **Ağırlıklı Skorlama Motoru (`TicketClassifier`):** Gelen biletin başlık ve açıklamasını analiz ederek kategori (`Ağ & Güvenlik`, `Kurumsal Uygulamalar`, `Donanım`), öncelik (`Kritik`, `Yüksek`, `Normal`, `Düşük`) ve ilgili ekibi otomatik belirler.
- **Son Kullanıcı Portalı (`/`):** Kullanıcılar yeni bilet oluşturabilir, kendi sicil numaralarıyla **Açık** ve **Kapalı** biletlerini görüntüleyebilir.
- **IT Yönetim Paneli (`/admin`):** IT ekibi tüm biletleri canlı olarak takip edebilir, durum bayraklarıyla (`Açık`, `İnceleniyor`, `Bilgi Bekleniyor`, `Çözüldü`, `Reddedildi`) ve çözüm notuyla biletleri sonuçlandırabilir.
- **Bilet İçi Mesajlaşma (Chat):** Kullanıcı ve IT ekibi, bilet üzerinden doğrudan bilgi akışı ve dönüt sağlayabilir.
- **Kalıcı Depolama:** SQLite ve SQLAlchemy ORM ile ilişkisel veritabanı yönetimi.

## Kurulum ve Çalıştırma

```bash
git clone [https://github.com/YigithanFirat/helpdesk-triage.git](https://github.com/YigithanFirat/helpdesk-triage.git)
cd helpdesk-triage

python3 -m venv venv
source venv/bin/activate # Unix
venv/Scripts/activate # Windows
pip install -r requirements.txt

uvicorn main:app --reload --host 0.0.0.0 --port 8000
