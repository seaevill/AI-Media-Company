# Eğitim indeksi

- [HF-001 — Blender ve fiziksel yönetmenlik](HF-001.md) — https://www.youtube.com/watch?v=OiULPvTJ-0E
- [HF-002 — Oyunculuk, anlatım ve kredi tasarrufu](HF-002.md) — https://www.youtube.com/watch?v=sCukTWZEt7Q
- [HF-003 — Faceless içerik fabrikası](HF-003.md) — https://www.youtube.com/watch?v=YP8D2_j3_Hc
- [HF-004 — Kalıcı skill ve özgün içerik](HF-004.md) — https://www.youtube.com/watch?v=7SZ76s-nqpQ
- [HF-005 — AI influencer ve karakter ekonomisi](HF-005.md) — https://www.youtube.com/watch?v=CuMS_04kM0Y
- [HF-006 — Referans mühendisliği ve 4K kalite](HF-006.md) — https://www.youtube.com/watch?v=HSON-SoFz7s
- [HF-007 — Dijital sunucu ve profesyonel montaj](HF-007.md) — https://www.youtube.com/watch?v=NuvA32_dmtg
- [HF-008 — Ticari hizmet ve gelir modelleri](HF-008.md) — https://www.youtube.com/watch?v=vOBKA8n15vg

HF-002 ek kaynak: https://higgsfield.ai/@adilinthewildtempo/blogs/how-to-save-ai-credits-with-higgsfield-claude (kullanıcı sağladı; içindeki dosyalar henüz pakette yok).
Kaynak dosyaların orijinalleri `sources/` içinde. Orijinal creator skill, Blender/AE/Resolve projeleri ve thumbnail PDF henüz temin edilmedi. Bu paketteki skill'ler ChatGPT sentezidir.

## Görev türü → oku (kurumsal hafıza, K-041, 2026-11-29)
Her görevin başında bu tablodan satır seç; dersi + kendi deneyimimizi birlikte oku (`.claude/skills/hf-academy/SKILL.md`).

| Görev türü | Akademi dersi | Skill | Kendi deneyimimiz (önce bunu oku) |
|---|---|---|---|
| Kısa video üretimi, model seçimi, kredi | HF-002, HF-006, HF-007 | hf-generation, uretim-hata-onleme | `produksiyon/basarisiz-uretimler/README.md`, `produksiyon/pilot-001/`, FAILURES "Kendi gözlemlerimiz" |
| Kamera, blocking, çok karakter, orbit/takip, ürün hareketi, kesin temas | HF-001-T01…T06, HF-006-T04, T06, T07 (detaylı) | hf-camera | G-0026 Kapı (iç içe geçme), FAILURES O-01/O-02 |
| Karakter / referans / sheet / prop / mekân / kalabalık | HF-006-T01…T03, T10 (detaylı), HF-002, HF-005 | hf-assets | G-0012 vombat kimlik kayması (diğer kimlikler sabit), pilot-001 sheet bütçe dersi |
| Senaryo, komedi, oyunculuk | HF-002, HF-004 | hf-story, komedi-yazimi | K-016/K-026 Bora tepkileri, `denetim/komedi-beceri/` |
| Araştırma, niş, trend, rakip | HF-003, HF-004, HF-008 | hf-research, pazar-istihbarati-olcum | `istihbarat/olcumler/`, G-0048 pazar ölçümü |
| Viral video tersine mühendislik | HF-003 | viral-video-analizi | `denetim/viu/` Gemini yeterlilik (~%59 yakalama, ses hatası) |
| Kalite kontrol / teslim / süreklilik | HF-006-T09, T11 (detaylı), HF-007 | hf-quality, animasyon-kalite-kontrol | 12 kare/sn kuralı (G-0026), video_qc.py siyah/sessiz uyarısı (G-0063) |
| Montaj, ses, altyazı, export | HF-007 | hf-postproduction | HF-007 Düzeltme v1.1 |
| Ekran içinde video, TV/UI içeriği, sahne geçişi | HF-006-T08, T09 (detaylı), HF-007 | hf-postproduction, hf-generation | (henüz deneme yok) |
| Başlık, kapak, yayın paketi | HF-003, HF-004 | hf-packaging | (henüz yayın yok) |
| Dijital sunucu, faceless | HF-003, HF-007 | hf-postproduction, hf-story | (henüz deneme yok) |
| Stilize 3D kısa (retro/cartoon, AI video olmadan) | — (akademi dışı) | anthropic-skills:cartoon-3d-short (three.js + Remotion; repo mromidev/claude-animated-shorts, MIT) | Bora'nın LIFE.EXE S01E02'si bu yolla yapıldı (`produksiyon/referans/life-exe-s01e02.txt`, kalite çıtası); bizim Blender hattı `produksiyon/gymbro-001/` (G-0067) |
| Ticari hizmet, reklam, gelir | HF-008, HF-005 | hf-commercial | RPM/gelir rakamları doğrulanmamış iddia (K-039) |

Kanıt dosyalarının tamamı: ham transkript + YouTube bağlantısı (`sources/`, her satır zaman kodlu link), ders analizi (`HF-00X.md`), karar şeması ve tablo (`OPERATING-STANDARD.md` — ChatGPT sohbet çizimlerinin tablo hâli), hata kütüphanesi (`FAILURES.md`), rol eşlemesi (`AGENT-MAP.md`), şablonlar (`../templates/`). Orijinal zip ile sha256 karşılaştırması (2026-11-29, ÖLÇTÜM): 40/40 dosya mevcut, orijinal metinler korunmuş, yalnız sona ekleme var — kanıt `denetim/akademi-sinav/zip_karsilastirma.txt`.
