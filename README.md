# History Reborn Studio

Konu havuzundan tarihî bir olay seçer. Kaynak ve bütçe kontrollerinden sonra kanalı ve başlığı doğrular. Ses, görüntü ve altyazıları hazırlayıp son kontrolleri geçen videoyu yükler. Teslim ve maliyet bilgileri `records/` altında saklanır.

## Otomatik yayın

Aktif iş akışı [`full-auto.yml`](.github/workflows/full-auto.yml). Zamanlar kontrol ve başlangıç hedefleridir. GitHub gecikmesi ve işleme süresi yayını geciktirebilir.

| Pencere (UTC) | Kontroller (UTC) | Kontroller (Türkiye) |
| --- | --- | --- |
| 00:00–17:00 | 00:19, 03:47 | 03:19, 06:47 |
| 17:00–24:00 | 17:07, 17:22, 17:52 | 20:07, 20:22, 20:52 |

Her pencerede en fazla bir üretim başlar. Önceki üretim başarısız olsa bile yedek kontrol aynı harcamayı otomatik tekrarlamaz. Örneğin 17:52 kontrolü 5 saat 30 dakika gecikirse 23:22 UTC olur ve hâlâ akşam penceresindedir.

## Kurulum

Python 3.11, FFmpeg ve DejaVu yazı tipleri gerekir. Ayrıntılı kurulum adımları iş akışında bulunur. GitHub’da **Settings → Secrets and variables → Actions** altında aşağıdaki adları kullanın.

- Secrets — `ANTHROPIC_API_KEY`, `FISH_AUDIO_API_KEY`, `OPENAI_API_KEY`, `YOUTUBE_CAPTIONS_REFRESH_TOKEN`, `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`
- Variables — `FISH_AUDIO_VOICE_ID`, `HISTORY_MAX_ESTIMATE_USD`, `YOUTUBE_CHANNEL_ID`

`YOUTUBE_CAPTIONS_REFRESH_TOKEN` yalnızca ek altyazı yetkisi için kullanılır. `HISTORY_MAX_ESTIMATE_USD` tanımlanmadığında tahmin sınırı 0,40 USD'dir. Video üretimi için Fish Audio'nun ücretsiz modeli doğrulanır.

Eski `README.txt` ve `KURULUM_TR.md` arşivdeki deneme sürümünü anlatır. Güncel kurulum ve zamanlama için bu sayfa ile `full-auto.yml` esas alınır. Kaynak ve yayın kontrollerini geçersiz kılmayın. Eski özel yükleme testi bile gerçek bir YouTube işlemi yapar.

## Yerel kontrol

Ayrı bir Python ortamında proje kökünden çalıştırın. Testler yayın yapmaz. Canlı iş akışını deneme amacıyla başlatmayın.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

## Hata durumunda

Önce Actions özetini ve YouTube Studio’daki son videoları kontrol edin. `topic_history.json` ile ilgili çalışmanın `records/` kaydını karşılaştırın. Video mevcutsa altyazı veya maliyet kaydı sorununu ayrı giderin. Yeniden yükleme yapmayın.

Sürüm geri alınacaksa ilgili kod değişikliğini ayrı bir PR ile geri alın. Yayın geçmişini ve sonradan eklenen kayıtları koruyun.

### Senaryo bütçesi ve yedek konular

Sınır her üretim çalışması için tahmini API maliyetidir. Aynı çalışmanın önceki tahminleri yeniden denemede korunur. Her yeni metin aşamasından önce kalan doğrulamalar, ses kontrolü ve dört görsel için pay ayrılır. Tutarlar hizmet sağlayıcı faturasıyla farklılık gösterebilir.

İlk taslakta en az üç farklı engelleyici sorun varsa veya yeniden yazım ve doğrulama için pay kalmazsa ikinci konuya geçilir. Uyarılar bu sayıya dahil edilmez. İkinci konu için önce `editions/reserve/` altındaki kullanılmamış bir metin seçilir. Konu kimliği standart geçmişe işlenir. Bu metinler de tarih, kaynak ve mükerrer başlık kontrollerinden geçer. Yedekler tükendiğinde bütçe elveriyorsa standart konu havuzu kullanılır. Yeni bir üretim veya yükleme hakkı açılmaz. Onaylanan metin yoksa yayın durur.
