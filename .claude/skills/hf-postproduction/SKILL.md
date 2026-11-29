---
name: hf-postproduction
description: "Video kurgu, dijital sunucu, motion graphics, ses, altyazı, export ve kısa versiyon üretimi."
---

# hf-postproduction

Kaynak dersler: HF-002, HF-003, HF-006, HF-007. Ayrıntılı ders notları `egitim/higgsfield-akademi-v1/knowledge/` altında. Bu skill ChatGPT sentezidir, orijinal üretici dosyası değildir.

1. Tek cümle/tamamlanmış düşünce içeren sunucu take'leri; production instructions ve spoken dialogue ayrı. Yüz/voice/style referansı rızalı. İlk take'te göz, dudak, ses, telaffuz, eksik söz; onaylanmadan seri üretme.
2. A-roll ve gerçek take süreleriyle timeline kur; gereksiz boşlukları azalt, anlamı bozma. B-roll, grafik, SFX, müzik, diyalog ayrı katmanda. Eğitimde gerçek ekran görüntüsü ve okunabilir overlay.
3. Görselden voiceover veya sesten görsel uyarlama görevine göre seç; doğruluk ve senkronu kontrol et. Ses seviyesini, gürültüyü, kesilmeleri ve müziğin konuşmayı örtmemesini değerlendir.
4. Ana video + proje/timeline (gerçek destekleniyorsa Resolve/AE veya EDL/OTIO gibi doğrulanabilir alternatif), script, medya, grafik, lisanslar, export. Yalnız MP4'e bağımlı kalma. AE/Resolve erişimi yoksa yapılmamış işlemleri açıkça bildir.
5. Short: 9:16, 15–30 sn örnek, bağımsız hook/sonuç, güvenli kadraj, altyazı; gerekiyorsa yeni dikey sahne. Uzun videodan kırpma tek seçenek değil.
6. Timeline ve son export'u ayrı kontrol et; süre/aspect/fps/ses/siyah kare/boşluk/kırpılmış konuşma/okunabilirlik. Teknik kontroller FFprobe/FFmpeg aday, semantik kontrol görsel+ses incelemesi gerektirir.
Çıktı: timeline manifest, export raporu, kısa versiyonlar, düzenlenebilir kaynaklar (mevcut yetenekle).

Detaylı teknik (2026-11-29): `knowledge/HF-006.md` "Detaylı analiz v2": T08 video içinde video (tracked compositing alternatifi), T09 kanal içeriği manifesti ve son kare anchor. Creator yöntemi; bizde test edilmedi.
