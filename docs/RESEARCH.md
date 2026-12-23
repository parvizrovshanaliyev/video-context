# Video alətləri: araşdırma və qərar

Yoxlama tarixi: 3 dekabr 2026. README ilə yanaşı seçilmiş layihələrin mənbə kodu, lisenziyası və asılılıqları oxunub. Yalnız quraşdırılmış seçimin işləməsi praktik olaraq yoxlanıb; digər namizədlərin iddiaları işləklik sübutu kimi təqdim edilmir.

Skill agentə hansı iş axınından istifadə edəcəyini izah edir. MCP həmin agentə icra olunan alətləri təqdim edir. Video qabiliyyəti isə arxadakı real yükləyici, dekoder, transkript/OCR və vizual şərh imkanlarından gəlir. Tək `SKILL.md` faylı Instagram giriş məhdudiyyətini aradan qaldırmır. Codex və Claude Code xarici alətlər üçün MCP dəstəkləyir. [Codex MCP](https://developers.openai.com/codex/mcp/), [Codex skills](https://developers.openai.com/codex/skills/), [Claude Code MCP](https://code.claude.com/docs/en/mcp).

| Namizəd | Yoxlanmış imkan / tələb | Qərar |
|---|---|---|
| [mcp-video-analyzer](https://github.com/guimatheus92/mcp-video-analyzer) | MIT; Node ≥22.12; CLI və MCP; yt-dlp, FFmpeg, kadrlar, OCR; lokal Whisper və əlavə bulud variantları | 0.12.1 birbaşa quraşdırıldı. Lokal yol seçildi, əlavə API açarları çıxarıldı. Reel və sintetik video sınağı keçirildi. |
| [video-extract-mcp](https://github.com/yanlingLabs/video-extract-mcp) | MIT; lokal yükləmə/transkript/kadrlar; əlavə ASR/ONNX asılılıqları, model və sistem alətləri | Mənbə nəzərdən keçirildi, quraşdırılmadı. Hazırkı ehtiyac üçün daha çox komponent tələb edir. |
| [Mira skill](https://github.com/Mira-AI-Tools/mira-skill) | MIT skill qablaşdırması; xarici xidmətə şəxsi MCP keçidi və abunə tələb olunur; repo lokal backend vermir | Yeni bulud xidməti və abunə açılmadı. |
| [mcp-youtube-transcript](https://github.com/jkawamoto/mcp-youtube-transcript) | MIT; Python ≥3.11; YouTube transkript çıxarılması, vizual təhlil deyil | Artıq bağlı TubeAlfred həmin ehtiyacı ödədiyindən əlavə quraşdırılmadı. |
| TubeAlfred | Mövcud bağlı YouTube transkript aləti | Açıq YouTube sınağından altı zaman nişanlı hissə alındı. Vizual baxış sübutu deyil. |
| vidIQ | Plugin kataloqu Instagram Reels/YouTube vizual təhlil imkanlarını təsvir edir | İstifadəçiyə təklif edildi; bağlantı və real analiz təsdiqlənməyib. Lokal həll ondan asılı deyil. |

Yoxlanmış commit identifikatorları və lisenziyalar `config/reviewed-sources.json` daxilində saxlanılıb. Bunlar gələcəkdə dəyişən `main` budağı ilə qarışdırılmamalıdır. Əlavə lokal nitq aləti [whisper-ctranslate2](https://github.com/Softcatala/whisper-ctranslate2) üzərindən istifadə olunur. Saytdan giriş üçün real mexanizm [yt-dlp Instagram extractor](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/instagram.py) mənbəyində də yoxlanılıb.

## Seçilmiş quruluş

Quraşdırılmış hissələr: `mcp-video-analyzer 0.12.1`, `yt-dlp 2026.11.23`, `whisper-ctranslate2 0.5.9`, `imageio-ffmpeg 0.8.2`, rəsmi ayrıca `Node v24.23.0`, çoxdilli Whisper `base` modeli. Python və Node asılılıqlarının dəqiq versiya və bütövlük dəyərləri lock fayllarındadır.

Əlavə yazılmış kod giriş ünvanlarını yoxlayır, lokal faylları ayrıca inbox-la məhdudlaşdırır, credential mühit dəyişənlərini çıxarır və hesabatları saxlayır. Kadr seçmə, OCR, platforma extractor-u və ASR mühərriki hazır paketlərdəndir. Nə Photo Organizer, nə də Photos kitabxanası bu iş üçün dəyişdirilib.

Codex-in daxilindəki Node native `sharp` əlavəsini macOS imza sərhədinə görə yükləmədi. Tətbiqin qoruması zəiflədilmədi; rəsmi ayrıca Node arxivi checksum yoxlanaraq layihənin `work/tools` qovluğuna qoyuldu. `npm ci --ignore-scripts` ilə quraşdırma və sonrakı real analiz işləyib.

## Göndərilən Reel üzrə konkret nəticə

[İstifadəçinin verdiyi Instagram Reel](https://www.instagram.com/reel/DfC8OPYAywX/) anonim rejimdə alındı. Altı kadr, iki mənalı OCR nəticəsi; transkript sıfır hissədir. Transkriptin alınmaması videoda mütləq nitq olmadığı mənasına gəlmir.

İlkin çıxarışın təxminən 1-ci və 12-ci saniyələrindəki iki kadr vizual yoxlanıldı. Birinci kadr Claude ilə səfərdən sonrakı fotoları təşkil etmə iddiasını göstərir. Sonuncu kadr Downloads qovluğunun mövzu kateqoriyalarına ayrılmasına aid lokal HTML interfeys göstərir. Bu kadrlar Apple Photos inteqrasiyasını, real backend-in işləməsini və ya hansı kitabxanadan istifadə edildiyini sübut etmir. Ekrandakı reklam/şərh çağırışları icra edilmədi.

Bu kontekst Photo Organizer üzrə müqayisədə istifadə oluna bilər: göstərilən demo qovluq fayllarının təsnifatı üçündür; bizim mövcud işdə Photos albomlarına təsdiqli üzvlük əlavə olunur. Demo barədə əlavə texniki iddialar üçün onun həqiqi mənbə kodu lazımdır.

## Məhdudiyyətlər

Özəl hesablar, silinmiş keçidlər, giriş tələbi və platforma limitləri qalır. Bütün Instagram və YouTube videoları üçün girişə zəmanət yoxdur. Cookie, proxy və giriş mexanizmləri avtomatik qoşulmur. ASR səhv yaza bilər; Azərbaycan/Türk dilində keyfiyyət bu quraşdırmada ayrıca kalibrasiya edilməyib. OCR hazırda ingilis dili ilə konfiqurasiya edilib. Altı seçilmiş kadr bütöv videonun hər anına baxış deyil.

İlkin paket/model yükləməsi və URL-dən video alınması şəbəkə tələb edir. Dekodlaşdırma, OCR və ASR lokaldır. Codex-in seçilmiş açıq kadr/mətn üzərində təhlili model emalıdır; tam oflayn multimodal model quraşdırılmayıb. Şəxsi materialın yeni bulud xidmətinə ötürülməsi bu quruluşun avtomatik hissəsi deyil.
