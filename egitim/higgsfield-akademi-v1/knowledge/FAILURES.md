# Hata kütüphanesi — kaynak gözlemleri ve aday düzeltmeler
| ID | Kusur | İlk çözüm | Kaynak |
|---|---|---|---|
| F01 | Kamera sapması/koltuk değişimi | Blender blocking, bakış/konum ve zaman kilidi | HF-001 |
| F02 | Yapay oyunculuk | Amaç, iç çatışma, gözlemlenebilir davranış; ses sonra | HF-002 |
| F03 | Fiziksel şaka çalışmıyor | Fiziksel engel/geometriyi değiştir | HF-002 |
| F04 | Yanlış kıyafet | Sahneye özel referans ve kıyafet kilidi | HF-002 |
| F05 | Tek shot kusurlu | Sadece o shot'u değiştir, timeline koru | HF-003 |
| F06 | Belirsiz senaryo, tekrar | Özgün kaynaklı senaryo ve ayrıntılı shot brief | HF-003/004 |
| F07 | Hacimsiz prop | Çok açı/gölge; model değişimi | HF-006 |
| F08 | Havada nesne, bozuk oda | Mekân referansını üretimden önce reddet | HF-006 |
| F09 | Kamera yanlış tarafa geçiyor | Yön ve hareket kilidi veya blocking | HF-006 |
| F10 | Yanlış düğmeye basma | İşaretli yardımcı referans, finalde işaret yok | HF-006 |
| F11 | TV ekranı boyut/içerik değişimi | Süre ve ekran kilidi, belirli içerik; compositing adayı | HF-006 |
| F12 | Kalabalık klonları | Çeşitli grup sheet'i, farklı kimlikler | HF-006 |
| F13 | Yanlış taraflar etkileşiyor | Rol/ilişki/etkileşim açıkça tanımla | HF-006 |
| F14 | Sahne geçişi kopuk | Önceki final ve sonraki başlangıç eşleştir | HF-006 |
| F15 | Eksik/fazla diyalog | Kısa take ve senaryo karşılaştırması | HF-007 |
| F16 | Ses seviyesi/ritim farklı | Ayrı ses katmanı ve normalizasyon | HF-007 |
| F17 | Uydurma UI | Gerçek ekran capture | HF-007 |
| F18 | Timeline iyi export bozuk | Export'u yeniden aç ve QA | HF-007 |
| F19 | Mülk/ürün gerçeğe aykırı | Kaynakla karşılaştır, yanıltıcı sonucu reddet | HF-008 |
| F20 | Başlık/kapak yanlış vaat | İçerik eşleme, CTR+retention | HF-003/004 |
| F21 | Prompt uzunluğu/süre limiti | Araç limitini önceden sorgula; anlamlı segment | HF-007 + sentez |
| F22 | İzinsiz kredi tüketimi | Fiyat + yetki + bütçe kilidi; unknown = dur | Sentez |

Bu tablo kendi testimiz değil. Her yeni gözlem için gerçek medya/kanıt, timecode, hipotez, değişiklik, tekrar sonucu ve harcama gir.

## Kendi gözlemlerimiz (TESTED/REJECTED — akademi sentezi değil, bizim kanıtımız)
Kaynak sütunu kanıt dosyasına işaret eder. Yeni başarısızlık = bu tabloya bir satır + `hafiza/BASARISIZLIKLAR.md`.

| ID | Kusur / ders | Model | Ne yaptık / çözüm | Kanıt | Durum |
|---|---|---|---|---|---|
| O-01 | İki karakterin yolu kesişince iç içe geçme | Seedance 2.0 Mini | Yolları ayır; temas anını 12 kare/sn tam çözünürlükte incele | basarisiz-uretimler #5, G-0026 | TESTED (hata gözlendi) |
| O-02 | Kaz kapıya çekildi, sahne yönü izlenmedi | Seedance 2.0 Mini | Tek eylem, temassız çekim; zamanlama montajda (CLAUDE.md kural 5) | #6 | TESTED |
| O-03 | Koli çoğalması, karakter deformasyonu, ses yok | Hailuo 2.3-fast | Bu iş için kullanma | #3 | REJECTED |
| O-04 | Kilit an karanlık/küçük → okunmuyor (göz/ayak hareketi) | Seedance 2.0 Mini | Kilit anı büyük ve aydınlık planla; yalnız göz hareketine dayanma | #4 (karanlık/küçük: gözlendi); göz hareketi riski: pilot-001 akran eleştirisi | TESTED (karanlık/küçük) + HİPOTEZ (yalnız göz hareketi) |
| O-05 | 2.5 Flash, Mini'den üstün değil ama 5 kat pahalı | Seedance 2.5 Flash | Önce Mini ile tek eylem | #2 | TESTED (n=1) |
| O-06 | Mini varsayılanı 5 sn + ses açık → bütçe sessizce aşılır | Seedance 2.0 Mini | Süre ve generate_audio'yu her çağrıda açıkça yaz | pilot-001 brief-v2 (models_get) | ÖLÇÜLDÜ (parametre), üretimde test edilmedi |
| O-07 | models_get fiyat vermiyor; fiyat yalnız estimate_* ile | Higgsfield MCP | Fiyat kesin değilse üretim yok (K-040) | pilot-001 model-ve-fiyat.txt | ÖLÇÜLDÜ |
| O-08 | Karakter sheet'i bütçe toplamına girmedi; iki ekip farklı kare fiyatı kullandı | — | Tek toplam tablosu; sheet/aday kare kalemleri ayrı satır | pilot-001 bekci-on-kontrol.txt, akran-elestirisi.txt | GÖZLEM (plan eleştirisi, üretim yok) |
| O-09 | Komedi kalitesini konsey/denetçi ölçemiyor | — | Hakem Bora ve gerçek izleyici | K-016 (konsey puanı yüksek, Bora: komik değil) | TESTED (n=1 insan) |
| O-10 | video_qc "uyarı yok" ≠ temiz (siyah kare, sessiz ses kaçtı) | araç | blackdetect + sessizlik uyarısı eklendi | G-0063 | TESTED |
| O-11 | 3B'de temas yok (0,19 m) ama kamera perspektifinde el NPC'ye değiyor gibi | Blender (G-0067) | Mesafeyi render öncesi ölç (`produksiyon/gymbro-001/blender/temas_kontrol.py`) ve ≥0,5 m + kamera açısıyla 2B'de boşluk göster; 12 kare/sn kare incelemesi | qa-viu.txt (VIU-2), G-0067 | TESTED (hata gözlendi, düzeltildi: 0,72/0,63 m) |
| O-12 | Ana espri repliği okunamadan kesildi (6 kelime/1,45 sn) | UI/kurgu (G-0067) | Kelime/sn ≤ ~3; punchline'a +0,8 sn; typewriter 40 kr/sn | qa-viu.txt | TESTED (düzeltildi) |
