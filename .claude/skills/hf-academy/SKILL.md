---
name: hf-academy
description: "Sekiz Higgsfield dersini uygulayan ana orkestrasyon; ekip eğitimi, dry-run ve proje üretim koordinasyonu."
disable-model-invocation: true
---

# hf-academy

Kaynak dersler: HF-001–HF-008. Ayrıntılı ders notları `egitim/higgsfield-akademi-v1/knowledge/` altında. Bu skill ChatGPT sentezidir, orijinal üretici dosyası değildir.

1. `egitim/higgsfield-akademi-v1/knowledge/INDEX.md`, `egitim/higgsfield-akademi-v1/knowledge/OPERATING-STANDARD.md`, `egitim/higgsfield-akademi-v1/knowledge/AGENT-MAP.md` ve `egitim/higgsfield-akademi-v1/tests/ACCEPTANCE.md` oku. Kurulum konumuna göre bu yolları proje kökünden çöz.
2. Mevcut ekibi envanterle; ajanları silme veya yeniden oluşturma. İşlev bazında ilgili hf-* skill'lerini eşleştir, yetki sınırlarını koru. Subagent skill içeriğini otomatik miras alıyor varsayma; açık preload veya görev içinde ilgili dosyayı okut, kurulu sürümü doğrula.
3. Brief → araştırma → senaryo → referans → shot list/blocking → üretim öncesi QA/bütçe → yetkili pilot → shot QA → montaj → final QA → paketleme → insan yayın onayı → ölçüm/öğrenme. Görev gerektirmeyen aşamaları gerekçeli atla.
4. Dry-run varsayılan: model/araç keşfi ve plan, ücretli çağrı yok. Kullanıcı yetkisi ve doğrulanmış fiyat olmadan üretme, publish, reklam, mesaj gönderme, push/merge yapma.
5. Her adımın artifact'ini kaydet; bağımsız QA fail ise ilgili aşamaya dön. Başarılı shotları koru. Bir hata için kontrollü düzeltme, tekrarda yöntem değişimi veya dur. Kredi ve tekrar sınırı açık olsun.
6. Eğitim için önce `egitim/higgsfield-akademi-v1/tests/ACCEPTANCE.md` senaryolarını sıfır krediyle çalıştır, kaynak göstererek gerekçe sun. Sadece dosyaları okuduğunu söylemek eğitim başarısı değildir. Eksik yetenekleri raporla. Pilot sonucu olmadan otonom prodüksiyon hazır deme.
Çıktı: ekip-skill eşleşmesi, dry-run planı, test raporu, eksik kaynak ve araçlar, kullanıcı kararı gereken hususlar.
