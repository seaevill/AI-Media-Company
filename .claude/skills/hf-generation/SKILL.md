---
name: hf-generation
description: "Higgsfield araç seçimi, Seedance promptu, Genjutsu, video/görsel üretim planı ve kredi yönetimi."
---

# hf-generation

Kaynak dersler: HF-001, HF-002, HF-003, HF-005, HF-006, HF-007. Ayrıntılı ders notları `egitim/higgsfield-akademi-v1/knowledge/` altında. Bu skill ChatGPT sentezidir, orijinal üretici dosyası değildir.

1. Güncel MCP/CLI yeteneklerini, referans türlerini, model adını, süre/karakter/çözünürlük sınırını, fiyat ve erişimi kontrol et. Kullanıcı bütçesi yoksa yalnızca dry-run. Ücret/limit bilinmiyorsa üretim yok. Web ve MCP farklı fiyat/üyelik koşullarına sahip olabilir; doğrula.
2. Route: karmaşık blocking → Blender + video ref; karakter hikâyesi → sahneye özel sheets + video modeli; faceless explainer → Content Factory veya modüler kurgu; izinli hareket swap → Genjutsu; hedefli nesne değişimi → Object Swap; sunucu → izinli referans video + konuşma take'leri; reklam → product sheet + konsept; gerçek metin/overlay → deterministik edit.
3. Prompt: hedef, referans ID ve rolü, sahne/karakter, zaman kodlu eylem ve kamera, ışık, fiziksel kurallar, diyalog ayrı bölüm, ses, korunacaklar, finalde yasak kusurlar. Metin sınırına göre kısalt; gereksiz tekrarı çıkar, kritik constraints kaybolmasın.
4. En küçük uygun pilot: önce ucuz çözünürlük/örnek (480p destekleniyorsa), sonra 1080p/4K gerekçeli. Draft'ın finale aynı hareketle aktarılabildiğini doğrula; 4K varsayılan değil. Tek seferlik basit sahnede gereksiz asset üretme.
5. Her çağrıdan önce fiyat ve toplam maliyet kontrolü, kredi kaydı, varlık/çıkış ID. Paralel işler toplam bütçeyi aşmasın. Başarısızlıkta aynı promptu kör tekrar etme; neden seç: referans, blocking, prompt, model, kurgu. Başarılı sahneleri koru.
6. TV içine video: süreyi eşleştir, ekran boyutunu ve içeriği sabitle, yansıma; doğruluk önemliyse compositing. Yanlış buton için işaretli referans. Kalabalıkta farklı kişi sheet'i ve grup etkileşimi.
Çıktı: üretim planı + tahmini kredi (unknown ise blokla) + shot/take log. Harcama ancak açık yetki ile, yayın/reklam bütçesi ayrı izin.
