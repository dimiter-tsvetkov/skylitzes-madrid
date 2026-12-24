# Мадридският ръкопис на Йоан Скилица – препис, превод и бележки

Български превод, гръцки препис и редакторски бележки за **Мадридския ръкопис на Йоан Скилица** (Biblioteca Nacional de España, Vitr/26/2) – стр. 27–478 (л. 1 – л. 234 гръб на листовете с текст), плюс празните листове до стр. 492.

Живата страница: https://claude.ai/artifact/3sYNPzBg1KcTjfbNcM6SeL

> Преводът е съставен със съдействието на:  
> © Димитър Петков Цветков  
> © Петър Иванов Копанов  
>
> Четенията, преводите и свързаният текст са изготвени с Claude (Anthropic) по описания по-долу метод.

## Какво има в хранилището

| Папка | Съдържание |
|---|---|
| `pages/` | По страници (по 50 в файл): гръцкият текст, прочетен от снимката, българският превод и бележка към всеки откъс, степен на сигурност (сигурно / вероятно / несигурно), описание на миниатюрите, бележки за четимостта |
| `connected_text/` | „Свързан текст“ – плавен превод на блокове по 5–10 страници (`flow_*.json`) и редакторските бележки към него (`flow_notes2_*.json`) |
| `continuation/` | Продължението на Скилица (1057–1079), което не е в Мадридския ръкопис: суров български превод и гръцкият текст срещу него (вж. `continuation/README.md`) |
| `data_py/`, `notes_raw/` | Изходните данни (Python/Markdown), от които се строи страницата |
| `images/` | Умалени снимки на листовете (`pNNN.jpg`, N = номер на страницата; ширина 700–1400 px; всички страници 1–492) |
| `docs/` | `GLOSSARY.md` – унифицирани имена и термини и взетите решения; указания за първо и второ четене и за свързания текст |
| `tools/` | Скриптове за одит, прилагане на корекции, проверка на свързания текст и сглобяване на страницата (`build_page.py`) |

## Метод (накратко)

1. **Първо четене** – независимо четене на гръцкия текст от снимката на страницата (ивици и увеличения), превод и бележки.
2. **Второ четене** – втори, независим прочит на всяка страница; разликите се прилагат като корекции (`apply_patch.py`), с одит (`audit_new.py`).
3. **Правила за гръцкия текст:** записва се само видимото на снимката; нечетимото е `[…]`, несигурното – `(?)`; разгънатите съкращения са в скоби; особеностите на ръкописа са запазени и отбелязани. Нищо не се допълва по памет, издание или чужд превод.
4. **Контрола:** английският превод на John Wortley (2010) е ползван само като сверка след самостоятелното четене; разминаванията са отбелязани в бележките. Преводът на Wortley не е включен в хранилището.
5. **Свързан текст:** плавен превод на блокове с бележка за всяко място, където се отклонява от превода по страници (с цитат на оригиналната формулировка и гръцкия).

## Покритие

- Преводът е пълен за всички страници с текст; ръкописът свършва на стр. 478 (л. 234 гръб) с думите „…κατήντησεν εἰς τοῦτο“ (без колофон; по-късно „Finis.“). Стр. 479–492 са празни хартиени листове.
- Продължението (1057–1079) е добавено отделно в `continuation/` като суров превод с гръцкия текст срещу него.
- Не е включено: разширеното резюме.
- Умалени снимки на страниците са в `images/` (вж. „Източник на снимките“).

## Източник на снимките

Снимките са от Biblioteca Digital Hispánica на Biblioteca Nacional de España (BNE, Vitr/26/2). Според правилата на BNE изображенията на произведения от общественото достояние в нейните цифрови каталози са под лиценз Creative Commons Attribution 4.0 International (CC BY 4.0) или еквивалентен и могат да се ползват свободно, включително търговско, с посочване на източника:

> Imágenes procedentes de los fondos de la Biblioteca Nacional de España.

Правила на BNE: https://www.bne.es/en/services/document-reproduction/use-of-reproductions . Снимките в `images/` са умалени копия на тези изображения. Папката съдържа умалените снимки на всички страници 1–492.

**Оригиналът:** Biblioteca Digital Hispánica – http://bdh.bne.es/ (търсене: „Skylitzes“, шифър Vitr/26/2); описание в Pinakes (Diktyon 40403): https://pinakes.irht.cnrs.fr/notices/cote/getPdf/40403/

## Лицензи

- Текстове, преводи, бележки (`pages/`, `connected_text/`, `docs/`, `data_py/`, `notes_raw/`, преводът в `continuation/`): **CC BY 4.0** (`LICENSE-TEXT`). Гръцкият текст на Продължението в `continuation/` е по изданието на Е. Цолакис (1968) и не е обхванат от този лиценз.
- Скриптове (`tools/`): **MIT** (`LICENSE-CODE`).
- Снимки (`images/`): © Biblioteca Nacional de España, CC BY 4.0 (вж. по-горе).

Моля, цитирайте: Д. П. Цветков, П. И. Копанов. *Мадридският ръкопис на Йоан Скилица – препис и превод*, 2026 (с помощта на Claude, Anthropic).

## Сглобяване на страницата

Вж. `tools/RESTORE.md`. Скриптовете очакват снимките (`out/`, `site/img/`) и шаблонните ресурси, които не са включени тук.

---

# Summary (English)

Greek transcription (only what is visible in the manuscript photographs; `[…]` = illegible, `(?)` = uncertain), Bulgarian translation and editorial notes for the Madrid Skylitzes (BNE Vitr/26/2), pp. 27–478 (the text ends on p. 478; pp. 479–492 are blank). Each page was read twice independently; the English translation by J. Wortley (2010) was used only as a control and is not included. `continuation/` adds a raw Bulgarian translation of Scylitzes Continuatus (1057–1079), which is not in the Madrid manuscript, with the Greek text (ed. Tsolakis 1968, as reprinted in McGeer–Nesbitt 2020) set against it; the Greek text is not covered by the CC licence. Texts: CC BY 4.0; code: MIT. Reduced-size page images in `images/` come from the BNE's Biblioteca Digital Hispánica (CC BY 4.0, credit: "Imágenes procedentes de los fondos de la Biblioteca Nacional de España").
