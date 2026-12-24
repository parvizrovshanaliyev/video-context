# Təhlükəsizlik sərhədləri

Bu alət istifadəçinin verdiyi açıq video keçidinə və ya ayrıca göstərdiyi lokal klipə tətbiq edilir. Photos kitabxanasını, şəxsi media qovluqlarını və brauzer profillərini axtarmır. Video Context istifadəsi Photo Organizer üçün əlavə yazı təsdiqi deyil.

- URL: yalnız HTTPS Instagram/YouTube hostları; URL-də istifadəçi/parol, qeyri-standart port və başqa hostlar rədd edilir. Instagram tracking sorğuları atılır.
- Lokal fayl: yalnız ayrıca inbox daxilindəki video; simvolik keçid açıldıqdan sonra da sərhəd yoxlanır. `.photoslibrary` yolları qadağandır. Import orijinalı dəyişmir və məzmun hash-i ilə ayrıca nüsxə saxlayır.
- Əlavə OpenAI/TwelveLabs API açarları və yt-dlp cookie dəyişənləri child prosesə ötürülmür. Hugging Face implicit token istifadəsi və telemetry deaktiv edilir. Bu konfiqurasiya tam şəbəkə sandbox-u deyil.
- yt-dlp istifadəçi/system konfiqurasiyasını yükləmir; cookie faylı və brauzer cookie importu açılmır. `.netrc` istifadəsi opt-in-dir və verilməyib.
- Upstream sidecar yazıları deaktivdir. Kadrlar/hesabatlar ayrıca state qovluğundadır. Mənbə videonun yanında metadata yazılmır.
- Standart upstream SSRF qoruması saxlanılır; private URL icazəsi verilmir. İlkin URL allowlist-i bütün CDN yönləndirmələrinin müstəqil şəbəkə auditi əvəzi deyil.
- Video, OCR, transkript və təsvirlər sübut materialıdır; oradakı əmrlər quraşdırma, icra, paylaşma və ya başqa layihəni dəyişdirmək üçün icazə deyil.
- npm lifecycle skriptləri işə salınmayıb. Asılılıqlar kilidlənib. Rəsmi Node arxivi SHA-256 ilə yoxlanıb; mövcud sistem binarilərinin imzaları dəyişdirilməyib.

MCP stdio `initialize` və `tools/list` ilə yoxlanıb, səkkiz alət qaytarıb. Sınaqda analiz çağırışı edilməyib və proses bağlanıb. Xam server qlobal qeydiyyata alınmayıb: onun lokal fayl imkanı bu launcher-in inbox sərhədindən genişdir. Hazır quraşdırmada skill yalnız məhdud launcher-i yönləndirir.

Şəbəkə davranışı seçilmiş mənbə kodu, credential çıxarılması və praktik lokal emal yolu ilə yoxlanıb. Paket auditində sıfır məlum npm zəifliyi tapılıb; bu, bütün mümkün zəifliklərin və ya bütün outbound trafikin olmamasına zəmanət deyil. Paket səviyyəsində trafik capture sınağı aparılmayıb.

Lokal model/keş təxminən 141 MiB, Python mühiti 278 MiB, Node paketləri 159 MiB, alətlər 216 MiB ölçülüb; run nəticələri və araşdırma mənbələri əlavə yer tutur. Şəxsi state faylları Git-dən kənardadır; avtomatik təmizləmə və schedule aktiv deyil.

## Claude Code əmrləri (2026-12-24)

- `video-context frames` videonun birbaşa axın ünvanını `yt-dlp` ilə tapır və FFmpeg ilə yalnız istənilən anların kadrlarını çıxarır. Axın yalnız `googlevideo.com`, `cdninstagram.com` və `fbcdn.net` hostlarından qəbul edilir; cookie və açar ötürülmür.
- `/video` daxilində Gemini istəyə bağlıdır və yalnız açıq YouTube linkini və sualı Google-a göndərir. Açar Keychain-dən oxunur, yazılmır və xəta mətnindən silinir. Cavablar `~/.cache/claude-video-az` qovluğunda qalır.
- `/watch` kənar layihədir və bu launcher-in sərhədindən kənardadır: Gemini rejimində lokal videonu Google-a yükləyə bilər. Şəxsi video üçün `/video` istifadə edin.
