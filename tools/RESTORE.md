# Как се възстановява работната папка след смяна на средата

1. Разархивирай последния Skylitzes_workfiles_vNN.zip в работната папка (scratchpad).
2. От версия v15 нататък архивът съдържа всичко нужно за build_page.py: intro.html, frozen_pages.json (готов HTML на стр. 37–116, чиито pages_rev_*.py са изгубени), esp/espeak_inline.js, esp/espeak_data.b64.
   (Ако липсват: вадят се от site/skylitzes.html по котвите около {{INTRO}}, {{ESPEAK_JS}}, {{ESPEAK_B64}} в template.html; frozen_pages.json – от <article class="page" id="pNNN"> за 37–116.)
3. Снимки на листовете: архивите VITR-26-2-pp-A-B.zip от прикачените файлове съдържат VITR-26-2-K.jpg; страница N = A-1+K. Копират се като out/page-N.jpg.
   Умалени: site/img/pNNN.jpg, ширина 1400 px, JPEG качество 82 (само за новите страници – старите вече са качени в артефакта).
   Ивици: strips_A_B/pN_00..07.png – осем хоризонтални ивици с по 45 px застъпване.
4. Контрола: refs/wortley_body.txt = pdftotext -layout на John-Skylitzes-Translation_and_Notes.pdf (бележките са под линия в същия файл); refs/wortley_notes.txt само препраща натам.
5. Проверка: python3 build_page.py "$PWD" трябва да даде site/skylitzes.html, еднакъв с този в архива.
