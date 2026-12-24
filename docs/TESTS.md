# Sınaq sübutları

3 dekabr 2026 tarixində faktiki icra nəticələri. Maşınla oxunan xülasə: `test-evidence.json`. Xam lokal diaqnostika layihənin Git-dən kənar `work/` qovluğundadır.

| Yoxlama | Nəticə |
|---|---|
| `.venv/bin/python -m unittest discover -s tests -v` | 11 sınaq, sıfır xəta, çıxış 0 |
| Downloader konfiqurasiyası regressiyası | Mövcud olmayan parametr ilə test əvvəl uğursuz oldu; dəstəklənən parametrlərlə düzəlişdən sonra keçdi. Saxta istifadəçi konfiqurasiyası yüklənmir. |
| URL/fayl sərhədləri | Kənar/private hostlar, credential-li keçidlər, kanal/playlist genişlənməsi, inbox xarici fayl və Photos-a symlink rədd edildi. |
| Lokal import | Orijinal qorundu; eyni məzmun təkrar istifadə olundu; dəyişmiş məzmun ayrıca import edildi. |
| Credential sərhədi | Sintetik OpenAI/TwelveLabs/cookie/HF tokenləri child mühitə ötürülmədi. |
| Göndərilən açıq Instagram Reel | Cookie və login olmadan altı kadr, iki OCR; transkript alınmadı. Son anonim konfiqurasiyada təkrar çıxarış uğurludur. |
| Lokal sintetik səsli video | İki transkript hissəsi və bir fərqli kadr; iki eyni görünüşlü kadr avtomatik birləşdirildi. Gözlənilən test sözləri tapıldı. |
| Lokal nitq modeli | Whisper fallback real işləyib; mükəmməl transkripsiya dəqiqliyi iddia edilmir. |
| Mövcud TubeAlfred YouTube aləti | Açıq test videosundan altı zaman nişanlı manual ingilis transkript hissəsi alındı. Bu, vizual baxış sınağı deyil. |
| MCP stdio | Initialize və tools/list uğurlu; səkkiz alət. Analiz çağırışı edilmədən proses dayandırıldı. |
| Asılılıqlar | Kilidli setup yenidən icra olundu; npm lifecycle deaktiv. Son npm audit sıfır məlum zəiflik qaytardı. |
| Skill | Validator “Skill is valid!” qaytardı; quraşdırılmış skill ilə layihə nüsxəsi eynidir. |

Sintetik fixture özümüzün yaratdığımız rəngli kadr və sistem səsidir. Şəxsi Photos materialı bu sınaqlarda oxunmayıb. Açıq Reel üzrə iki çıxarılmış kadr ayrıca vizual yoxlanılıb; altı kadrın mövcudluğu tam video baxışı kimi təqdim edilmir.

Ayrıca təmiz Mac quraşdırması, bütün platforma videoları, giriş tələb edən hesablar, Azərbaycan/Türk dilində ASR dəqiqliyi, Claude quraşdırması və paket səviyyəsində şəbəkə auditi yoxlanmayıb.

## 24 dekabr 2026: layihələrin birləşdirilməsi

| Yoxlama | Nəticə |
|---|---|
| Bütün testlər | 22 sınaq, sıfır xəta (şəbəkəsiz) |
| Gemini-siz dəqiq kadr | 44 dəqiqəlik YouTube videosunda 10:34 anı çıxarıldı, ekrandakı kod oxundu |
| Gemini-siz uzun analiz | 165 saniyə; 1177 transkript hissəsi, 6 kadr, son kadr 18:32 (tam əhatə deyil) |
| Səsli lokal fayl | Yerli nitq modeli sintetik cümləni düzgün yazdı |
| Gemini | Qənaətli rejim bir dəfə real cavab verdi; vaxt aralığı yalnız şəbəkəsiz yoxlanıb |
| Yoxlanmayıb | `/video` yeni sessiyada başdan sona; Claude yolu ilə real Instagram Reel; `/watch` real cavabı |
