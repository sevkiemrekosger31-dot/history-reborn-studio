# History Reborn - test paketi

- GitHub deposunun KÖKÜNE dosyaları doğru klasör yapısıyla yükleyin. `.github/workflows/` dosyaları köke taşınmamalı.
- Önce GitHub Actions > History Reborn - Full Auto Publishing > Run workflow ile manuel test yapın.
- Başarıyı hem Actions logundan hem YouTube Studio içinden doğrulayın.
- Eski Daily Automation workflowunu GitHub arayüzünden disable edin. Bu ZIP onun zamanlayıcısını kaldırır, ancak daha önce sıraya girmiş işler devam edebilir.
- GitHub repository Settings > Actions > General > Workflow permissions altında Read and write permissions gerekebilir.
- Bu paket gerçek Anthropic/OpenAI/YouTube API ile test EDİLMEDİ. Wikipedia API erişimi de GitHub runner üzerinde denenmedi.
- Wikipedia metinlerine dayalı otomatik değerlendirme insan veya akademik kaynak doğrulaması değildir. Kontrol geçmezse yayın yapılmaz.
- YouTube video başlığıyla yinelenen yüklemeleri kontrol eder. Başlıklar farklıysa aynı içerik için tam garanti vermez.
- `upload_youtube.py` orijinal ZIP'ten değişmeden korunmuştur.
- Zamanlama cron 12:00 ve 18:00 UTC'dir: Türkiye'de 15:00 ve 21:00. GitHub gecikmeleri olabilir.
- İki ayrı yayın zamanında her biri tek video hedeflenir; onaylanan aday yoksa yayın atlanır.
- Maliyet: Claude, OpenAI ses/görsel ve diğer servislerin kullanımına bağlıdır.
