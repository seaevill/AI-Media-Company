---
name: hf-assets
description: "Character sheet, prop/product sheet, outfit, location, kalabalık, varlık kütüphanesi ve referans kalite kontrolü."
---

# hf-assets

Kaynak dersler: HF-002, HF-005, HF-006, HF-007. Ayrıntılı ders notları `egitim/higgsfield-akademi-v1/knowledge/` altında. Bu skill ChatGPT sentezidir, orijinal üretici dosyası değildir.

1. Karakter kimliği, kıyafet, mekân, nesne/ürün ve hareket referanslarını ayrı ID ile yönet. Sadece izinli girdiler kullan.
2. Character sheet: nötr gri fon aday, yakın yüz ve tam vücut, gerekirse yan/arka açı; anatomi, yaş, yüz, stil, ayakkabı, kıyafet; ilgisiz nesne yok. Kimlik ile kıyafet ayrı; sahneye göre doğru varyant.
3. Prop/product: farklı açı, fiziksel hacim, gölge, doku, ölçek, doğru etiket/logo; gerçek ürünle karşılaştır. Grup sahnesi: farklı yüz/saç/kıyafet referansları, ana karakter sabit.
4. Mekân: üç çeyrek açı/depth, ışık ve renk dili, yerleşim; havada duran nesne, bağlantısız parça, bozuk tabela, gereksiz karmaşıklığı kontrol et. Basit tek seferlik mekân için metin yeterli olabilir.
5. Adayları değerlendir, onaylı olanı sakla; Cinema Studio element veya desteklenen varlık ID'si kullan. Model önerileri: Soul Cinema (mekân/sıfırdan karakter), GPT Image (sheet), Nano Banana Pro (prop derinliği örneği); güncel erişim/fiyat/test belirleyici.
6. Hassas temas noktası gerekiyorsa işaretli yardımcı referans; işaretin finalde görünmemesini kontrol et.
Çıktı: asset-manifest.json (id, type, version, path/id, rights, scene_ids, approved, observations).

Detaylı teknik (2026-11-29): `knowledge/HF-006.md` "Detaylı analiz v2": T01 referans kaydı/sheet, T02 mekân geometri reddi, T03 prop sheet ve tek değişkenli model değişimi, T10 grup sheet + aktör/taraf matrisi. Creator yöntemi; bizde test edilmedi.
