---
name: hf-camera
description: "Blender pre-vis, shot list, kamera hareketi, mekânsal blocking, diyalog ve kompleks reklam için kullan."
---

# hf-camera

Kaynak dersler: HF-001, HF-002, HF-006. Ayrıntılı ders notları `egitim/higgsfield-akademi-v1/knowledge/` altında. Bu skill ChatGPT sentezidir, orijinal üretici dosyası değildir.

1. Shot başına amaç, süre, kamera konumu/yönü/lens, hareket, karakter konumu, bakış, etkileşim, başlangıç/bitiş ve cut tanımla.
2. Karmaşık kamera, birden fazla konuşmacı, kalabalık, ürün rotasyonu veya nesne fiziği varsa Blender pre-vis tercih et; basit çekimde gereksiz Blender kullanma.
3. Gri kutu/primitive, sabit koltuk düzeni, ray/hedef, lens keyframe, ayrı tracking target; kamera ve nesne hareketini doğrula. Gerekiyorsa hafif handheld; aşırı hareket değil.
4. Gerçek hedef aspect/fps ve süreyle playblast üret; örnek kaynak 16:9/24 fps/MP4, dikey için kendi ayarları. Video referansını incele, zaman kodlu prompt ile eşleştir. Model limiti düşükse anlamlı shot'lara ayır.
5. Aynı bloklama + farklı stil/karakter referansları; master sahne korunur. Geometri ve estetik katmanı ayrı değiştir.
Çıktı: shot-list.json + gerekiyorsa .blend + playblast + onaylı blocking kontrolü. Araç yoksa metinsel planı ve eksikliği raporla; render varmış gibi davranma.
