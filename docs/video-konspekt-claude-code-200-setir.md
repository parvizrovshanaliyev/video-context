# Claude Code-un özəyini təxminən 200 sətirdə yazmaq: videonun konspekti

- **Video:** [How to code Claude Code in ~200 lines of code](https://www.youtube.com/watch?v=s7ZzkdvCMDY)
- **Kanal:** The Modern Software Developer
- **Danışan:** Mihail Eric, Stanford CS146S kursunun müəllimi
- **Müddət:** təxminən 44:30
- **Kursun saytı:** [themodernsoftware.dev](https://themodernsoftware.dev)
- **Yazılı versiya:** [The Emperor Has No Clothes](https://www.mihaileric.com/The-Emperor-Has-No-Clothes/)

> **Bu sənəd necə hazırlanıb.** Bu, söz-söz transkript deyil, deyilənlərin öz sözlərimizlə ətraflı konspektidir. Videoya Gemini baxıb, qeydləri Claude Azərbaycan dilində yazıb. Vaxt nişanları təxminidir. Vacib yeri videonun özündən yoxlayın.

## Əsas fikir

Claude Code, Cursor və Warp kimi alətlərin özəyi sadə bir dövrdür:

1. İstifadəçi tapşırıq yazır.
2. Model cavab verir. Lazım olsa, cavabında alət istəyir.
3. Aləti model yox, **istifadəçinin kompüterindəki proqram** icra edir.
4. Nəticə söhbətə əlavə olunub modelə qaytarılır.
5. Model daha alət istəməyənə qədər 2-4-cü addımlar təkrarlanır.

Bunun üçün üç alət kifayət edir: faylı oxumaq, qovluğu siyahılamaq, faylı dəyişmək.

## Ardıcıl konspekt

### 00:00–01:50 · Giriş
- Video Stanford-da keçirilmiş mühazirənin təkrarıdır. Kurs ilk dəfə keçirilir və AI ilə kod yazmağın proqram hazırlığının bütün mərhələlərindəki yerindən bəhs edir.
- Əsas iddia: qabaqcıl kod agentlərinin mühərriki təxminən 200 sətirdir və sadə alqoritmlərə əsaslanır.
- Slaydlar, tapşırıqlar və oxu materialları kursun saytında hamıya açıqdır.

### 01:50–03:45 · Başlanğıc kod və agentin iş prinsipi
- Əvvəlcədən 60-70 sətirlik hazırlıq kodu var. OpenAI yalnız rahatlıq üçün seçilib, yerinə Claude və ya başqa model qoymaq olar.
- Sistem təlimatı hələ boşdur, sonra doldurulacaq.
- Rənglər terminalda istifadəçi ilə köməkçinin yazılarını ayırmaq üçündür.
- Köməkçi funksiya nisbi fayl yolunu tam yola çevirir ki, agent faylı etibarlı aça bilsin.
- Agentlə işləmək mahiyyətcə modellə söhbət dövrüdür. Modelin cavabında alətin adı və parametrləri ola bilər. Burada JSON seçilib, başqa format da olardı.

### 03:45–05:15 · Aləti kim icra edir
- Vacib fərq: aləti model deyil, istifadəçi tərəfindəki proqram icra edir.
- Nəticə söhbət tarixçəsinə əlavə olunur ki, model nə baş verdiyini görsün.
- Hər cavabda alət olmur, adi söhbət də eyni dövrdə davam edir.
- Alətlər reyestri alətin adını onu icra edən Python funksiyası ilə əlaqələndirir.

### 05:15–06:45 · Yazılacaq hissələr
Beş funksiya qalır:
- alətin təsvirini mətnə çevirən;
- tam sistem təlimatını quran;
- modelin cavabından alət çağırışlarını çıxaran;
- modelə sorğu göndərən;
- agentin əsas dövrü.

Təxminən 100-150 sətir əlavə olunacaq. Əsas dövrdən başlayır.

### 06:45–08:35 · Əsas dövrün başlanğıcı
- Sistem təlimatı başlanğıcda ekrana çıxarılır. Məqsəd yalnız yoxlamadır: dəyişikliklər görünsün.
- Söhbət tarixçəsi rol və məzmundan ibarət standart mesaj formatındadır. GPT, Claude və Ollama istifadəçilərinə tanışdır.
- Xarici dövr istifadəçidən mətn alır.
- Ctrl+C və Ctrl+D proqramı səliqəli bağlayır. Bunu ehtiyatlı proqramlaşdırma nümunəsi kimi təqdim edir.

### 08:35–10:30 · Daxili dövr: agentin növbəsi
- İstifadəçinin mətni artıq boşluqlardan təmizlənib tarixçəyə yazılır.
- Daxili dövr modeli çağırır və cavabda alət istəyi axtarır.
- Alət istəyi yoxdursa, cavab ekrana çıxır və tarixçəyə əlavə olunur.

> **Diqqət:** Gemini-nin qeydinə görə, burada köməkçinin cavabı səhvən `system` rolu ilə saxlanılır. Yazılı versiyada düzgün rol, `assistant` göstərilib.

### 10:30–12:05 · Növbəni istifadəçiyə qaytarmaq
- Alət lazım deyilsə, daxili dövr bitir və növbə istifadəçiyə keçir.
- Alət istəyi varsa, cavab yenə yazılır və hər çağırış ardıcıl emal olunur.
- Müəllif kodun bir qədər təkrarlandığını, nümunəni sadə saxlamaq üçün belə qoyduğunu deyir.

### 12:05–14:00 · Alətlərin qoşulması
- Hər çağırışda alətin adı və parametrləri yoxlama üçün ekrana çıxır.
- Alətlər hələ yazılmadığına görə yerlərinə müvəqqəti mesajlar qoyulur.
- Real layihədə naməlum alət adı üçün xəta və ya təkrar cəhd nəzərdə tutmaq olar. Vaxta qənaət üçün bunu buraxır.

### 14:00–15:59 · Nəticəni qaytarmaq və modeli çağırmaq
- Alətin nəticəsi `user` rolu ilə göndərilir, çünki onu model yox, istifadəçi tərəfi icra edib.
- Nəticə `tool_result(...)` formasında, JSON ilə yazılır.
- Model kimi `gpt-5` istifadə olunur, cavab həddi 2000 tokendir. Müəllif bunun ehtiyacdan çox olduğunu, ehtiyat üçün seçildiyini deyir.

### 15:59–17:20 · İlk sınaq
- Boş təlimatla proqram işə düşür və salamlaşmaya cavab verir.
- Əsas vurğu: alətlər olmadan bu, dövrə salınmış çatbotdur, hələ agent deyil.

### 17:20–19:55 · Sistem təlimatı
Təlimata bunlar yazılır:
- modelin rolu: kod tapşırıqlarında kömək etmək;
- alətlərinin olması. Müəllif xatırladır ki, model onları əslində özü icra etmir, amma belə yazmaq istifadəni anlamasına kömək edir;
- alətlərin siyahısı üçün yer;
- sərt cavab forması: alət lazımdırsa, yalnız bir sətir, `tool: AD({...})` şəklində, yığcam JSON və qoşa dırnaqla;
- nəticəni alandan sonra işə davam etmək;
- alət lazım deyilsə, adi cavab vermək.

### 19:55–22:00 · Aləti modelə təsvir etmək
- Təlimatdakı forma ilə kodun gözlədiyi forma eyni olmalıdır, bu onların arasında "müqavilə"dir.
- Hər alət üçün üç şey verilir: ad, təsvir, parametrlər.
- Təsvir funksiyanın izah mətnindən, parametrlər isə Python-un `inspect` modulu ilə avtomatik götürülür.
- Dəqiq tərtibat vacib deyil. Dəqiq izah və tiplər isə vacibdir.

### 22:00–24:05 · Tam təlimatı yığmaq
- Reyestrdəki alətlər bir-bir əlavə olunur, aralarına ayırıcı sətir qoyulur.
- Ayırıcının forması sərbəstdir, təki model alətləri bir-birindən ayıra bilsin.
- Dəyişən adındakı səhvi müəllif elə yazarkən görüb düzəldir.

### 24:05–28:05 · Alət çağırışlarını tapmaq
- Cavabda heç bir, bir və ya bir neçə alət çağırışı ola bilər.
- Mətn sətirlərə bölünür, `tool:` ilə başlamayanlar buraxılır.
- Sətirdən alətin adı və mötərizədəki JSON ayrılır.
- Bağlanan mötərizə yoxdursa, sətir nəzərə alınmır.
- Müəllif bu üsulun kövrək olduğunu etiraf edir. Bütün xətaları birlikdə tutmaq da yaxşı təcrübə deyil, konkret xətaları tutmaq lazımdır.
- Əsas dövr hazırdır, amma real alətlər olmadan hələ faydasızdır.

### 28:05–30:15 · Birinci alət: faylı oxumaq
- Ən sadəsi olduğu üçün bundan başlayır.
- **Videonun ən vacib məsləhətlərindən biri:** alətin izahı ətraflı olmalıdır. Modelin aləti yalnız adından anlayacağına güvənməyin. Aləti çağırıb-çağırmamağı və nə vaxt çağırmağı model bu izaha görə seçir.
- Alət faylın tam yolunu və məzmununu qaytarır.

### 30:15–33:30 · Birinci alətin sınağı
- Müəllif təsadüfən sazlama pəncərəsini açır, üzr istəyib proqramı yenidən işə salır.
- Ekrandakı təlimatda fərq görünür: izahı yazılmış alət tam təsvir olunub, digər ikisinin təsviri boşdur.
- Agentdən bir test faylının içində nə olduğunu soruşur. Model adi cümlədən fayl adını tapır, aləti çağırır və məzmunu düzgün qaytarır.

### 33:30–35:50 · İkinci alət: qovluğu siyahılamaq
- Qovluqlara baxa bilmək modeli daha müstəqil edir.
- Alət hər element üçün adını və fayl, yoxsa qovluq olduğunu qaytarır.
- Nəticənin strukturlu qaytarılması modelə aydın kontekst verir.

### 35:50–37:50 · Sınaq və üçüncü alətin planı
- Agent qovluğun içindəkiləri düzgün sadalayır.
- Sonra fayllardan birini açmağı istəmək çoxaddımlı işə çevrilərdi.
- Dəyişdirmə aləti ən mürəkkəbidir. Qaydası belədir: köhnə mətnin ilk rast gəlinən yeri yenisi ilə əvəz olunur. Köhnə mətn boşdursa, fayl yaradılır və ya üstünə yazılır.

### 37:50–42:15 · Üçüncü alət: faylı dəyişmək
- Alət görülən işi də qaytarır: yaradıldı, dəyişdirildi və ya mətn tapılmadı. Model nə baş verdiyini buradan bilir.
- Kommersiya alətləri uyğun mətn tapılmayanda daha ağıllı ehtiyat üsullar işlədir. Bu nümunə qəsdən sadə saxlanılıb.
- Sınaqda agent `hello.py` faylını yaradır və içinə "hello world" yazır.

### 42:15–44:30 · Çoxaddımlı sınaq və yekun
- Müəllif agentdən həmin fayla iki ədədi vuran funksiya əlavə etməyi istəyir.
- Agent əlavə göstəriş almadan faylı əvvəlcə oxuyur, sonra dəyişir. Müəllif bunu müstəqil çoxaddımlı iş nümunəsi kimi vurğulayır.
- Yekun: skript təxminən 207-208 sətirdir. Onun fikrincə, Claude Code və Cursor bu özəyin üzərində qurulub, qalanı əsasən interfeys və əlavə rahatlıqlardır.
- Sonda kursun saytını yenidən xatırladır.

## Əsas nəticələr

1. Agent model, alətlər və dövrdən ibarətdir.
2. Model yalnız istəyir, işi proqram görür.
3. Alətin keyfiyyətli izahı onun kodu qədər vacibdir.
4. Alət həmişə aydın nəticə qaytarmalıdır, uğursuz olanda da.
5. Bir neçə alət ardıcıl işlədikdə müstəqillik yaranır.

## Videoda olmayanlar

Agent komandaları, köməkçi agentlər, istifadəçi icazələri və təhlükəsizlik məhdudiyyətləri videoda izah olunmur. Skript faylları təsdiq istəmədən dəyişir, ona görə onu vacib fayllar olan qovluqda işlətməyin. (Bu xəbərdarlıq bizim qeydimizdir.)

"Qalanı əsasən əlavə rahatlıqlardır" fikri müəllifin mövqeyidir. Yazılı versiyada o, real məhsullarda xəta idarəsi, kontekstə nəzarət və təhlükəli əməliyyatlar üçün təsdiq də olduğunu qeyd edir.
