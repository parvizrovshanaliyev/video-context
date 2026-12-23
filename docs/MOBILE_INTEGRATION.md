# Video Context — mobil ChatGPT inteqrasiyası

Status: 3 dekabr 2026 tarixində araşdırılmış təklif. Mobil plugin yaradılmayıb, server deploy edilməyib və yeni xarici bağlantı açılmayıb. Mövcud CLI və lokal Codex skill-i işləyir; bu, avtomatik mobil inteqrasiya deyil.

## OpenAI-nin öz bulud mühiti — əvvəl yoxlanacaq namizəd

İstifadəçi ChatGPT-nin öz “space”/bulud imkanlarından istifadəni təklif etdi. [ChatGPT Space](https://learn.chatgpt.com/docs/whats-new/devday-2026) Pages və faylları birləşdirən saxlama/əməkdaşlıq səthidir. [Work Cloud](https://learn.chatgpt.com/docs/enterprise/chatgpt-work-cloud-security) isə OpenAI-managed mühitdə kod/shell icrası təmin edə bilər. Faylı saxlamaq ilə icra mühiti fərqli imkanlardır.

Ayrıca xarici hostun mütləq olması nəticəsi verilməməlidir. İlk araşdırılacaq yol: hesaba uyğun Work Cloud icrasında, lokal kompüter bağlantısı olmadan, reviewed mühərrikin Linux/bulud uyğun paketini və lazım olan şəbəkə çıxışını yoxlamaq. Mövcud Mac-a məxsus installer/yerli yollar birbaşa təkrar istifadə edilə bilməz. Mənbə kodu uyğunlaşdırılması və cloud runtime-da real analiz sınağı hələ aparılmayıb.

Qəbul sınağı: mənbə paketinin buludda açılması; pinli asılılıqların işləməsi; istifadəçinin açıq video URL-indən transkript və kadr alınması; şəxsi Photos fayllarına giriş olmaması; nəticələrin uyğun cloud saxlama yerində saxlanması; mobil istifadə. Work rejimində işləmək adi Chat-da plugin tool çağırışının da işlədiyini sübut etmir — adi mobil Chat hədəfi ayrıca yoxlanmalıdır. Hazırkı lokal Codex sessiyası Work Cloud mühiti kimi təqdim edilməməlidir.

## Cari istifadəçi tələbi — Mac-dan asılılıq yoxdur

İstifadəçi 3 dekabr 2026 tarixində dəqiqləşdirdi: telefonun adi ChatGPT çatında link göndərməklə analiz istəyir; Mac-ın açıq qalması, lokal CLI işə salınması və Mac tunnel asılılığı qəbul edilmir. Aşağıdakı əvvəlki Mac variantı yalnız araşdırma tarixçəsidir və seçilmiş yol deyil.

Create Plugin skill, reference/helper-code faylları və MCP bağlantısını paketləyə bilər. Paketə kod əlavə etmək həmin kod üçün adi Chat-da avtomatik video emalı hostinqinin yaranmasını sübut etmir. [Plugin arxitekturası](https://developers.openai.com/plugins/concepts/plugins) və [paketləmə sənədi](https://developers.openai.com/plugins/build/plugins) bu komponentləri ayrı təsvir edir. Lokal proqram/stdio tələb edən plugin-lər [desktop-only](https://developers.openai.com/plugins/deploy/desktop-only) ola bilər və mobil hədəfə uyğun deyil.

Mac-dan asılı olmayan namizədlər: (1) mövcud mühərriki sorğu əsasında işləyən bulud worker/konteynerinə yerləşdirib şəxsi plugin-ə HTTP MCP vasitəsilə bağlamaq; (2) uyğun hazır uzaq video xidməti ilə skill-i birləşdirmək. [OpenAI-hosted sandbox-da plugin icrası](https://developers.openai.com/api/docs/guides/agents-api/tools/plugins) ayrıca API yoludur; bunu Create Plugin-in adi mobil Chat üçün avtomatik deploy etməsi ilə eyniləşdirmək olmaz.

Hazırda yalnız tələb və seçim araşdırması aparılıb; yeni plugin yaradılmayıb, API açarı alınmayıb, xərc və hostinq sifariş edilməyib. Mobil istifadə və görüntü nəticələrinin çatdırılması yenə real hesab/telefon üzərində qəbul sınağı tələb edir.

## Məqsəd

İstifadəçi telefondakı adi ChatGPT çatına açıq Instagram/YouTube video keçidi göndərir. Uyğun Video Context plugin-i transkript, əsas kadrlar və OCR əldə edir; ChatGPT mənbəyə əsaslanan kontekst verir. Ayrıca lokal project seçilməsi əsas istifadə şərti olmamalıdır.

## Rəsmi dəstək

- [Plugins](https://learn.chatgpt.com/docs/plugins): hesabda mövcud uyğun plugin-lər Chat və Work daxilində web, desktop və mobil səthlərdə işləyir. Desktop only plugin-lər mobil üçün deyil.
- [Build skills](https://learn.chatgpt.com/docs/build-skills): lokal skill authoring ilə plugin daxilində paylanan skill fərqlidir; mobil üçün install edilə bilən paket yolu plugin-dir.
- [Connect and test your plugin](https://developers.openai.com/plugins/deploy/connect-chatgpt): xüsusi MCP serveri ChatGPT-yə plugin kimi bağlamaq və yoxlamaq üçün web setup yolu var; hesab/workspace icazələri tətbiq edilir.
- [Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels): Mac və ya private şəbəkədəki MCP serverinə inbound port açmadan outbound bağlantı; runtime API key, tunnel və uyğun Platform/ChatGPT icazələri tələb edir.
- [Custom MCP availability](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt): xüsusi MCP yaratma icazələri plan/workspace-dən asılıdır və mobile üzərindən connection setup web-only kimi qeyd edilir. Hazır plugin-lərin mobil dəstəyi ilə yaradılma/test interfeysini qarışdırmamaq lazımdır. Bu hesabda konkret custom plugin-in mobil tool çağırışı ayrıca real telefonda yoxlanmalıdır.

## Təklif olunan yol

Mobil ChatGPT → hesab üçün şəxsi Video Context plugin-i → əlçatan, autentifikasiyalı MCP servisi → mövcud reviewed video mühərriki → transkript/OCR/kadrlar → çatda kontekst.

Skill iş axınını və düzgün mənbələndirməni yönləndirir. MCP servis real analiz qabiliyyətini təmin edir. Tək lokal fayl yolları olan skill paketinin telefona əlavə edilməsi Mac proqramlarını uzaqdan işlətmir. İstifadəçi uyğun plugin-i aydın şəkildə seçə bilməlidir; yalnız keçiddən avtomatik skill seçilməsinə zəmanət verilməməlidir.

| İcra yeri | Üstünlük | Asılılıq |
|---|---|---|
| Mövcud Mac + Secure MCP Tunnel | Quraşdırılmış mühərrik və modellər istifadə oluna bilər; server public açılmır | Mac/worker/tunnel açıq və şəbəkədə olmalıdır; hesab və tunnel icazələri yoxlanmalıdır |
| Ayrıca daimi HTTPS server | Mac sönülü olduqda da sorğular emal edilə bilər | Host seçimi, autentifikasiya, platformaya uyğun paketləmə və xərc müəyyənləşdirilməlidir; hazırda deploy yoxdur |

## Uzaq servis üçün dar sərhəd

Mövcud xam upstream MCP serveri birbaşa expose edilməsin: onun lokal fayl girişləri çox genişdir. Uzaq sərhəd yalnız dəstəklənən açıq video URL-ləri və sorğuya aid nəticə identifikatorlarını qəbul etsin. Arbitrary local path, browser cookies/profiles, Photos kitabxanası, ümumi shell və fayl oxuma alətləri verilməsin.

Uzun video analizi üçün job başlanğıcı, status və nəticə oxunuşu ayrılmalıdır; mövcud 600 saniyəlik CLI timeout-u bir uzaq MCP çağırışının vaxt həddi ilə eyni deyil. Kadrların ChatGPT mobil modelinə necə çatdığı da real testdə yoxlanmalıdır; mətn/OCR nəticəsi təkbaşına vizual baxış sayılmır.

## Qəbul yoxlaması

Hesabda plugin yaratma/qoşma icazəsi, uyğun auth/endpoint, public URL sərhədləri, uzun sorğunun statusu və nəticə izoləsiyası yoxlanmalıdır. Sonra telefonun normal Chat rejimində məlum video ilə real tool çağırışı, transkript və görüntü interpretasiyası sınağı aparılmalıdır. Mobil sınaq keçmədən “telefon üçün işləyir” nəticəsi verilməsin.

Cari istiqamət Mac-dan asılı olmayan icradır. Növbəti texniki yoxlama OpenAI-nin öz Work Cloud mühitində uyğunluqdur; yalnız bundan sonra xarici host və ya hazır uzaq xidmət ehtiyacı qiymətləndirilsin. Hazırda hosting/tunnel/daemon qurulmayıb.
