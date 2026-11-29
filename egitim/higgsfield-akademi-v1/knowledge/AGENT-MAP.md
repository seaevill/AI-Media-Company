# Mevcut ekibe uzmanlık eşleştirmesi (öneri)
Ajan adları mevcut projeden tespit edilecek, aşağıdaki isimler işlevdir. Aynı kişi birden fazla rol üstlenebilir. Bağımsız QA, kendi çıktısına tek başına onay vermesin.

| Rol | Skill | Teslim |
|---|---|---|
| Chief of Staff / Producer | hf-academy, hf-quality | Brief, bütçe, gate, görev dağılımı |
| Research / Trend | hf-research, hf-packaging | Kaynaklı konu adayları |
| Writer / Comedy / Acting | hf-story, hf-research | Senaryo + beat sheet |
| Art / Character director | hf-assets | Onaylı varlıklar |
| Cinematographer / Blender | hf-camera, hf-assets | Shot list, blocking |
| Prompt engineer / Generation | hf-generation, hf-camera | Üretim planı, take kayıtları |
| Editor / Audio | hf-postproduction | Timeline, export |
| QA | hf-quality, hf-assets, hf-postproduction | Bağımsız hata raporu |
| Growth / Publishing | hf-packaging, hf-research | Yayın paketi, performans analizi |
| Commercial / Ads | hf-commercial, hf-story | Teklif ve reklam briefi |

Entegrasyon: `.claude/agents` dosyalarını ve mevcut ekip sistemini incele. Claude Code sürümü destekliyorsa ilgili ajan frontmatter `skills:` listesine seçili skill isimlerini ekle. Ekip başka yöntemle kurulmuşsa görev briefine ilgili skill ve referans yollarını ekle. Var olan izinleri genişletme; tüm skill'leri her ajana yükleme. Mevcut dosyaları yedekle, çakışmaları bildir, review için diff hazırla. Her ajandan gerçek göreve göre kaynaklı uygulama örneği al; sadece "okudum" yanıtı yeterli değil.
