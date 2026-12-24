# Video Context

İstifadəçinin verdiyi Instagram Reel, YouTube keçidi və ya ayrıca lokal videodan kontekst çıxarmaq üçün quraşdırılmış iş axını. Hazır `mcp-video-analyzer` mühərriki birbaşa istifadə olunur; yeni video yükləyicisi və ya nitq modeli yazılmayıb.

Layihə: `/Users/parvizaliyev/Documents/my projects/video-context`

Quraşdırılmış Codex skill: `/Users/parvizaliyev/.codex/skills/video-context`

Quraşdırılmış Claude Code əmrləri: `~/.claude/skills/video` və `~/.claude/skills/watch` (mənbə: `claude/skills/`)

## Claude Code: `/video`

Bir əmr, bir neçə müstəqil yol. Heç biri məcburi deyil, biri alınmasa və ya limiti dolsa, növbətiyə keçilir.

| Yol | Nə verir | Harada işləyir |
|---|---|---|
| Altyazı (`transcript.py`) | Deyilənlər | YouTube altyazısı, açarsız |
| Dəqiq kadrlar (`video-context frames`) | Konkret anda ekran | Kompüterdə |
| Tam analiz (`video-context analyze`) | Kadr, OCR, nitq; Instagram və lokal fayl | Kompüterdə |
| Gemini (`video.py`) | Bütün videoya baxış | **İstəyə bağlı**, Google; pulsuz planda gündəlik limit |
| Brauzer transkripti, yazılı mənbə | Son ehtiyat | Brauzer |

```text
/video https://www.youtube.com/watch?v=... əsas fikirləri çıxar
/video https://www.youtube.com/watch?v=... 10:33-də ekranda nə yazılıb?
/video https://www.instagram.com/reel/.../ hansı alətlər göstərilir?
```

`/watch` ayrıca kənar alətdir: [bradautomates/claude-video](https://github.com/bradautomates/claude-video) v0.3.2 (`03ceb42`, MIT), kiçik lokal əlavələrlə. Real cavab verdiyi hələ təsdiqlənməyib, əsas əmr `/video`-dur.

Dəyişikliyi `claude/skills/` daxilində edin, sonra quraşdırın (`--check` yalnız fərqi göstərir):

```sh
claude/install.sh
```

Gemini istəyə bağlıdır. İşlətmək üçün açar yalnız Keychain-də `gemini-api-key` adı ilə saxlanır; açar olmasa da, qalan yollar işləyir.

## Necə işləyir

1. Skill sual üçün lazım olan yolu seçir: YouTube nitqi üçün bağlı transkript aləti, kadrlar/Instagram/lokal klip üçün lokal mühərrik.
2. Lokal sərhəd proqramı yalnız dəstəklənən açıq video keçidlərini və ayrıca inbox-a gətirilmiş videoları qəbul edir. Cookie və əlavə bulud API açarlarını ötürmür.
3. `mcp-video-analyzer` → `yt-dlp`/FFmpeg → zaman nişanlı kadrlar, OCR və mümkün transkript.
4. Lazım olduqda `whisper-ctranslate2` + çoxdilli `base` modeli səsi lokal CPU üzərində mətnə çevirir.
5. Codex icazəli mənbənin lazım olan kadrlarını və mətnini oxuyub sualı cavablandırır. Mənbə, zaman nişanları və çatışmayan hissələr ayrılır.

Yükləmə, OCR və nitqin mətnə çevrilməsi lokal işləyir. Codex-in kadr/mətn üzərində izahı isə bu AI söhbətinin model emalıdır; bütün başa düşmə prosesinin oflayn olduğu iddia edilmir. Şəxsi Photos kitabxanası bu iş axınına daxil deyil.

## İstifadə

Codex-ə məsələn belə müraciət etmək olar: “Video Context ilə bu Reel-i təhlil et, hansı alətlərdən istifadə olunduğunu və görünən sübutları ayır.” Skill diskdə quraşdırılıb; yeni söhbətdə skill siyahısının yenilənməsi lazım ola bilər. Lokal komanda indidən işləyir.

```sh
cd "/Users/parvizaliyev/Documents/my projects/video-context"
scripts/video-context doctor
scripts/video-context analyze 'https://www.instagram.com/reel/EXAMPLE/' --max-frames 6
scripts/video-context analyze 'https://www.youtube.com/watch?v=VIDEO_ID' --max-frames 6
scripts/video-context frames 'https://www.youtube.com/watch?v=VIDEO_ID' --start 10:28 --end 10:40 --count 3
scripts/video-context import '/explicit/path/clip.mp4'
```

`import` orijinalı saxlayaraq ayrıca inbox nüsxəsi yaradır; cavabda qaytardığı yolu `analyze` əmrinə vermək lazımdır. Şəxsi qovluqlarda axtarış aparılmır. `--language` yalnız videonun dili məlumdursa verilir. `--detail brief` kadrları buraxır və transkript hissələrini məhdudlaşdırır; tam video oxunuşu üçün əsas deyil.

Nəticə xülasəsində transkript hissələrinin, kadrların, OCR nəticələrinin sayı, xəbərdarlıqlar və tam lokal hesabatın yolu verilir. `partial` kadr və ya transkript hissələrindən birinin olmadığını bildirir. `ready` sayların mövcudluğudur, məzmunun səhvsiz və tam başa düşüldüyünə zəmanət deyil.

## Lokal məlumatlar

`~/Library/Application Support/VideoContext/` daxilində inbox, run hesabatları, kadrlar, modellər və keş saxlanılır. Bunlar mənbə layihəsinin və Git-in xaricindədir. Layihədəki `work/`, `.venv/`, `node_modules/` və media faylları `.gitignore` ilə kənarlaşdırılıb.

Uzun videoda `analyze` kadrları bütün uzunluğu əhatə etməyə bilər (44 dəqiqəlik sınaqda son kadr 18:32 idi); `last_frame_time` bunu göstərir. Belə hallarda `frames --start 0 --end SON --count 12` işlədin.

Mövcud keşlər avtomatik silinmir; saxlama müddəti üçün avtomatlaşdırma aktiv edilməyib. Lokal video importu 2 GiB ilə, analiz 600 saniyə ilə məhdudlaşdırılıb. Uzaq videonun ölçüsünə ayrıca sərt limit hələ qoyulmayıb; çox uzun videolar disk və emal vaxtı tələb edə bilər.

## Baxılmış Instagram paylaşımları

`data/instagram-ai-tools-seen.tsv` artıq işlənmiş paylaşımların siyahısıdır: linkdəki kod, növ (`reel` və ya `p`), tarix, status. Müqayisə kodla aparılır: faylda olmayan kod yenidir, `retry` yüklənməyib və yenidən yoxlanmalıdır. `done` nəticənin siyahıya salındığını bildirir, videonun tam izləndiyini yox. Yeni sətir yalnız nəticə yazıldıqdan sonra əlavə olunur. Müəllif adı, təsvir və transkript bu fayla yazılmır.

## Bərpa və yoxlama

Apple Silicon macOS, Python 3.12 və `uv` tələb olunur. Asılılıqlar `uv.lock` və `package-lock.json` ilə kilidlənib. Rəsmi Node versiyası və arxiv SHA-256 dəyəri `config/node-runtime.json` daxilindədir.

```sh
python3.12 scripts/setup_runtime.py
.venv/bin/python scripts/setup_runtime.py --check
.venv/bin/python -m unittest discover -s tests -v
```

Setup hazır Node varsa versiyanı yoxlayır; yoxdursa rəsmi arxivi SHA-256 ilə yoxlayıb açır. Python paketləri `uv sync --locked --no-build`, Node paketləri `npm ci --ignore-scripts` ilə qurulur. Qlobal Node/Codex binarisi dəyişdirilmir. Setup mövcud quraşdırmada uğurla yenidən icra edilib; ayrıca təmiz Mac üzərində sınaq aparılmayıb.

MCP stdio rejimi yoxlanıb. Qlobal MCP qeydiyyatı edilməyib: xam upstream serverin lokal fayl girişləri inbox sərhədindən genişdir. Bu quraşdırma skill + məhdud CLI yolundan istifadə edir. Claude Code üçün `/video` skill-i eyni məhdud CLI-dən istifadə edir.

[Araşdırma və seçim](docs/RESEARCH.md) · [Təhlükəsizlik sərhədləri](SECURITY.md) · [Sınaq sübutları](docs/TESTS.md)
