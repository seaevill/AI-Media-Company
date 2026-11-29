# Higgsfield Production Academy v1
8 video transkripti + ders sentezleri + 10 Claude Code skill + mevcut ekibe rol eşlemesi + hata kütüphanesi + 14 kuru kabul testi + üretim şablonları.

Bu paket kullanıcı tarafından sağlanan eğitimlerin ChatGPT sentezidir; creator tarafından yayımlanmış orijinal skill'ler değildir. Görsel videolar, maliyet/gelir iddiaları ve gerçek tool erişimi bağımsız doğrulanmadı. Ham transkriptler değişmeden saklandı. Önceki sohbet çizimlerinin birebir UI kopyası değil, aynı karar akışlarının Markdown/tablo olarak işlenmiş sürümü. Otonom çalıştırıcı ya da canlı entegrasyon değildir.

## Kullanım (Mac)
1. ZIP'i aç; klasörü mevcut prodüksiyon projesinin yanına koy. Claude Code'u gerçek mevcut proje kökünde aç. Finder'da `.claude` gizli olabilir (Cmd+Shift+.).
2. `START-HERE.md` içindeki komutu Claude Code'a yapıştır; açtığın Academy klasörünün tam yolunu ekle. Mevcut dosyaları doğrudan üzerine kopyalama.
3. Claude yerel envanter ve çakışma kontrolü yaparak skill'leri proje `.claude/skills/` içine, knowledge/tests/templates dizinlerini uygun konuma taşır; farklı konum seçerse tüm referans yollarını günceller. Mevcut talimatlara snippet birleştirilir; dosya değişikliklerini incele. Yeni oturum gerekirse aç ve skill erişimini doğrula.
4. `/hf-academy` ana koordinasyon komutu; diğer skill'ler görevle eşleşir. Bu kullanım kurulu sürüm ve doğru yerleşime bağlı. 14 kuru testten sonra izinli pilot gündeme gelir.

## İçerik
- `.claude/skills/`: 10 işlevsel skill, ortak kaynaklara bağlı.
- `sources/`: 8 orijinal metin, zaman kodlarıyla.
- `knowledge/`: 8 ders özeti, indeks, standartlar, rol eşlemesi, hata kütüphanesi.
- `tests/`: karar becerisi kabul testleri.
- `templates/`: brief, asset, shot, QA, production log ve learning log.
- `PROJECT-RULES-SNIPPET.md`: mevcut CLAUDE.md için öneri; doğrudan overwrite değil.
- `START-HERE.md`: tek kurulum/eğitim komutu.

Claude Code resmi referanslar: https://code.claude.com/docs/en/skills , https://code.claude.com/docs/en/sub-agents . Anthropic açıklaması: https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more .
