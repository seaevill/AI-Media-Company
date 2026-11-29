---
name: hf-quality
description: "Bağımsız kalite kontrolü, hata teşhisi, kredi ve kaynak doğrulaması, kabul/red ve tekrar testi."
---

# hf-quality

Kaynak dersler: HF-001–HF-008. Ayrıntılı ders notları `egitim/higgsfield-akademi-v1/knowledge/` altında. Bu skill ChatGPT sentezidir, orijinal üretici dosyası değildir.

1. Üreticiden bağımsız QA: brief, shot list, referanslar ve gerçek çıktıyı karşılaştır. Dosya erişimi yoksa PASS değil UNVERIFIED. Teknik metadata, kare örnekleri, hareket, ses ve hikâyeyi ayrı değerlendir.
2. Bloklayıcılar: yanlış/eksik diyalog, kimlik/ürün yanlışlığı, fiziksel hata, kamera/continuity hatası, gerçek dışı ticari vaat, hak/rıza eksikliği, okunmayan kritik metin, hatalı export, bütçe aşıldı. Bunlar düzelmeden yayın hazır değil.
3. Hata tablosu kullan (`egitim/higgsfield-akademi-v1/knowledge/FAILURES.md`): kanıt + zaman kodu + kök neden hipotezi + en düşük maliyetli düzeltme + tekrar testi. Başarılı parçaları kilitle. Aynı kusur tekrarlanırsa yöntem/model değiştir veya dur.
4. İç rubrik: brief uyumu, görsel süreklilik, fizik, kamera, oyunculuk, ses, kurgu/ritim, özgünlük, kaynak/rights, teknik export. 0=fail, 1=revise, 2=pass, N/A gerekçeli. Kritik fail varsa ortalama ile gizleme. Eşikler pilotta kalibre edilecek.
5. Ses metin karşılaştırması ve teknik media analizi otomatik olabilir; göz/dudak/oyunculuk/estetik değerlendirmesinin tam güvenilirliği henüz kanıtlanmadı. Gerekirse insan review iste.
6. Sonuç PASS/REVISE/BLOCKED/UNVERIFIED; düzeltme limiti ve bütçe aşılırsa dur. Başarısız sonuçtan doğrulanmış ders çıkar, loga kaydet. Hipotezi kurala yükseltmeden kontrollü test.
Çıktı: QA raporu (timecode + kanıt + düzeltme + retest + onay durumu).

Detaylı teknik (2026-11-29): `knowledge/HF-006.md` "Detaylı analiz v2": T02 referans reddi ölçütleri, T06 işaretli referans (ok finale geçmemeli), T09 ekran içeriği/anchor, T11 ardışık sahne bütünlüğü. Creator yöntemi; bizde test edilmedi.
