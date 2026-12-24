# claude-video-tools

Claude Code üçün video alətləri. Claude YouTube videosunu özü izləyə bilmir; bu əmrlər altyazını oxuyur və ya videonu Gemini-yə göstərib cavabı Azərbaycan dilində verir.

| Əmr | Nə üçün | Mənbə |
|---|---|---|
| `/video` | YouTube videoları (əsas alət) | Öz kodumuz |
| `/watch` | Kompüterdəki fayllar və digər saytlar | [bradautomates/claude-video](https://github.com/bradautomates/claude-video) v0.3.2, commit `03ceb42`, MIT, kiçik lokal əlavələrlə |

## İstifadə

Claude Code sessiyasında:

```text
/video https://www.youtube.com/watch?v=... əsas fikirləri çıxar
/video https://www.youtube.com/watch?v=... 10:00-12:00 arasında ekranda hansı kod var?
```

## `/video` necə işləyir

| Yol | Nə görür | Limit |
|---|---|---|
| A. Altyazı (`transcript.py`) | Yalnız deyilənlər | Açar və Google limiti yoxdur |
| B. Gemini (`video.py`) | Görüntü və səs | Pulsuz planda gündəlik sorğu limiti |
| C. Daxili brauzerdə transkript | Deyilənlər, lazım olsa ekran şəkli | Yoxdur |
| D. Müəllifin yazılı mənbəsi | Video deyil, cavabda bu yazılır | Yoxdur |

Deyilənlər soruşulanda A, ekrandakılar soruşulanda B birinci yoxlanır. Biri alınmasa, növbətiyə keçilir. Gemini daxilində də 4 model sıra ilə yoxlanır (`video.py`, `MODELS`).

## Quraşdırma

Lazımdır: macOS, `uv`, sistem Python-u. `/watch` üçün əlavə olaraq `uv python install 3.12`; YouTube-dan başqa saytlar və lokal rejim üçün FFmpeg və `yt-dlp`.

```bash
./install.sh
```

Gemini açarı ([Google AI Studio](https://aistudio.google.com/apikey)) yalnız Keychain-də saxlanır. Açarı kopyalayıb işə salın:

```bash
security add-generic-password -U -a "$USER" -s gemini-api-key -w "$(pbpaste | tr -d '[:space:]')"
```

## Dəyişiklik etmək

Əmrlər `~/.claude/skills` qovluğundan işləyir, bu layihə isə əsas nüsxədir. Dəyişikliyi **burada** edin, sonra:

```bash
python3 tests/test_video.py
```

```bash
./install.sh
```

`./install.sh --check` iki nüsxənin fərqini göstərir. Köhnə nüsxə `.backup/` qovluğunda qalır.

## Məxfilik və məhdudiyyətlər

- B yolunda videonun linki və sualınız Google-a göndərilir. Suala şəxsi məlumat yazmayın.
- Cavablar `~/.cache/claude-video-az` qovluğunda saxlanır, açar yazılmır.
- Alət videonu yükləmir, giriş və "bot deyiləm" yoxlamasını yan keçmir. `/watch` YouTube-dan başqa mənbələri `yt-dlp` ilə yükləyə bilər.
- `youtube-transcript-api` YouTube-un rəsmi API-si deyil, YouTube dəyişsə, işləməyə bilər.
- Avtomatik altyazıda adlar, Gemini cavabında vaxt nişanları səhv ola bilər.

## Yoxlanma vəziyyəti (2026-12-24)

- Altyazı yolu və Gemini-nin qənaətli rejimi real videoda işləyib.
- Gemini-də vaxt aralığı yalnız şəbəkəsiz testlə yoxlanıb.
- `/watch` heç bir real cavab almayıb: sınaqda Google modelləri yüklü idi, sonra gündəlik limit doldu.
- `/video` əmri yeni sessiyada başdan sona hələ sınanmayıb.

## Əlaqəli

- [`../video-context`](../video-context): Codex üçün ayrıca layihə; Instagram, YouTube və lokal videoları kompüterdə emal edir, buluda video göndərmir.
- [`docs/`](docs/): "Claude Code-un özəyi 200 sətirdə" videosunun konspekti.
