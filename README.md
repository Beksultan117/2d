# 2d

Кодпен жасалған қысқа анимациялық видеолар (тік формат 9:16, YouTube Shorts). Әр папка бір видео: сахна, кейіпкерлер, камера, дыбыс араластыру.

| | Видео | Ұзақтығы | Немен жасалған |
|---|---|---|---|
| <img src="snow/preview.jpg" width="110"> | [`snow`](snow): Never Bring a Snowman Inside (ағылшынша) | 27 с | Blender (Cycles) |
| <img src="balga/preview.jpg" width="110"> | [`balga`](balga): Балғашы, қазақша 3D мультфильм | 90 с | Blender (Cycles) |
| <img src="kassa/preview.jpg" width="110"> | [`kassa`](kassa): Шетелдік клиент келгенде, касса әзілі | 43 с | Blender (Cycles) |
| <img src="shop/preview.jpg" width="110"> | [`shop`](shop): Клиент сәлемге жауап бермегенде, дүкен әзілі | 10 с | Blender (Cycles) |
| <img src="qar/preview.jpg" width="110"> | [`qar`](qar): Қар лақтыру әзілі (орысша және қазақша мәтінмен) | 7 с | Blender (Cycles) |
| <img src="smile/preview.jpg" width="110"> | [`smile`](smile): Телеграм смайликтері (қазақша) | 93 с | Blender (Cycles) |
| <img src="ayaz/preview.jpg" width="110"> | [`ayaz`](ayaz): Аяз ата (қазақша) | 14 с | Blender (Cycles) |
| <img src="ss/preview.jpg" width="110"> | [`ss`](ss): The Golden Ball (ағылшынша) | 81 с | three.js |
| <img src="alex2/preview.jpg" width="110"> | [`alex2`](alex2): Алекс, 2-серия (орысша) | 67 с | three.js |
| <img src="bread/preview.jpg" width="110"> | [`bread`](bread): The Bread Thief (ағылшынша) | 31 с | three.js, Sen Yapardın жинағы |
| <img src="bread_kz/preview.jpg" width="110"> | [`bread_kz`](bread_kz): Нан ұрысы, сол видеоның қазақшасы | 48 с | three.js, Sen Yapardın жинағы |
| <img src="cartoon15/preview.jpg" width="110"> | [`cartoon15`](cartoon15): Автобус (қазақша) | 15 с | three.js, Sen Yapardın жинағы |

[`tools`](tools) папкасында ортақ көмекші скрипттер тұр: кадрлардан шолу суретін жасау, дыбысты талдау, сөздердің уақытын табу.

## Дайындау

Керек бағдарламалар: Python 3.13, Node 18 немесе жаңарағы, ffmpeg, Playwright (Chromium).

```bash
python3.13 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

```bash
npm install
```

Blender-ді бөлек орнату керек емес, ол `requirements.txt` арқылы Python модулі болып келеді.

## Видеоны қайта жинау

Барлық команда репозиторийдің түбір папкасынан іске қосылады.

### snow

```bash
P=$PWD/.venv/bin/python
$P snow/audio/get_sounds.py                      # музыка мен эффектілерді жүктейді
$P snow/film/tex.py                              # текстуралар
$P snow/audio/mix.py                             # дыбыс және ерін қимылы
snow/film/anim.sh ../frames 810 6 1 0 658        # кадрлар, 4 ядрода шамамен 2 сағат
$P snow/film/post.py snow/frames snow/Never_Bring_A_Snowman_Inside.mp4
```

Бір кадрды тез көру: `cd snow/film && ../../.venv/bin/python main.py ../test "s5@.5" 405 6 4` (`s5@.5` дегені 5-сахнаның ортасы).
YouTube атауы мен сипаттамасы: [`snow/youtube.txt`](snow/youtube.txt). Музыка, дыбыс, қаріп авторлары: [`snow/SOURCES.md`](snow/SOURCES.md).

### kassa

Алдымен `snow` бөліміндегі `get_sounds.py` мен `tex.py`, `smile` бөліміндегі `film/tex.py` іске қосылуы керек. Түпнұсқа роликтің дыбысы `kassa/audio/orig.wav` болып тұруы керек. Киімдер мен шаш `shop` бөлімінен алынады.

```bash
P=$PWD/.venv/bin/python
cd kassa
$P film/env.py && $P audio/mix.py                # ауыз қимылы және дыбыс
film/anim.sh frames 720 3 1 0 1043               # кадрлар, 4 ядрода шамамен 1 сағат
film/join.sh frames Shetel_KZ.mp4                # жазу, түс, дыбыс
```

### shop

Алдымен `snow` бөліміндегі `get_sounds.py` мен `tex.py`, `smile` бөліміндегі `film/tex.py` іске қосылуы керек. Түпнұсқа роликтің дыбысы `shop/audio/orig.wav` болып тұруы керек.

```bash
P=$PWD/.venv/bin/python
cd shop
$P film/env.py && $P audio/mix.py                # ауыз қимылы және дыбыс
film/anim.sh frames 810 4 1 0 251                # кадрлар, 4 ядрода шамамен 25 минут
$P film/post.py frames Klient_KZ.mp4
```

### qar

Алдымен `snow` бөліміндегі `get_sounds.py` мен `tex.py`, `smile` бөліміндегі `film/tex.py` іске қосылуы керек. Түпнұсқа роликтің дыбысы `qar/audio/orig.wav` болып тұруы керек.

```bash
P=$PWD/.venv/bin/python
cd qar
film/anim.sh frames 810 5 1 0 171                # кадрлар, 4 ядрода шамамен 25 минут
$P audio/mix.py                                  # mix.wav (әнімен) және mix_fx.wav (әнсіз)
$P film/post.py frames Qar_RU.mp4 ru
$P film/post.py frames Qar_KZ.mp4 kz
```

### smile

Алдымен `snow` бөліміндегі `get_sounds.py` мен `tex.py` іске қосылуы керек: текстуралар мен дыбыс эффектілері сол жақтан алынады. Дауыс `smile/audio/voice.wav` болып тұруы керек.

```bash
P=$PWD/.venv/bin/python
cd smile
$P film/tex.py && $P film/env.py && $P audio/mix.py
film/anim.sh frames 720 3 1 0 2240               # кадрлар, 4 ядрода шамамен 1 сағат 45 минут
$P film/post.py frames Telegram_smailikteri_KZ.mp4
```

Дыбыс эффектілерінің авторлары: [`snow/SOURCES.md`](snow/SOURCES.md). Қаріп: Rubik, лицензиясы [`smile/fonts/OFL-Rubik.txt`](smile/fonts/OFL-Rubik.txt).

### ayaz

```bash
cd ayaz && ../.venv/bin/python scene.py fr "range(0,326)" 720 8 4 && bash enc.sh ДАУЫС.mp4
```

`env.json` ерін қимылына керек дауыс деңгейін сақтайды. Басқа дауыс қойылса, оны `python env.py ДАУЫС.mp4` жаңартады.

### ss

Дауыс `ss/audio/vo_orig.mp3` болып тұруы керек.

```bash
cd ss/audio && P=../../.venv/bin/python
$P trim.py && ffmpeg -y -i vo.wav -ar 16000 -ac 1 vo16.wav && $P ../../tools/words.py && $P data.py && $P mix.py
cd ../film && node render.cjs 0 2442 1
ffmpeg -y -framerate 30 -i frames/%05d.jpg -i ../audio/mix.wav -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest ../The_Golden_Ball_Short.mp4
```

### alex2

Дауыс `alex2/audio/vo.mp3` болып тұруы керек.

```bash
.venv/bin/python alex2/audio/mix.py && node alex2/render.cjs 0 2010 1
ffmpeg -y -framerate 30 -i alex2/frames/%05d.jpg -i alex2/audio/mix.wav -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest alex2/Alex_2_seriya.mp4
```

### bread, bread_kz, cartoon15

Бұл сахналар «Sen Yapardın 2.5D cartoon» жинағымен салынады (`KIT` сол жинақтың папкасы). `bread` пен `bread_kz` үшін дауыс `audio/vo.mp3` болып тұруы керек. `cartoon15` дауыссыз: онда `mix.py` орнына `sfx.py`, `mix.wav` орнына `sfx.wav`.

```bash
python3 $KIT/run.py cartoon $PWD/bread/scene.js --video
.venv/bin/python bread/audio/mix.py
ffmpeg -y -i bread/out/scene.mp4 -i bread/audio/mix.wav -c:v copy -c:a aac -b:a 192k -shortest bread/The_Bread_Thief_Short.mp4
```

## Мұнда жоқ нәрселер

- Дайын MP4 видеолар мен кадрлар: кодтан қайта шығады.
- Дауыс файлдары (`vo.mp3`, `vo_orig.mp3`, `voice.wav`, `orig.wav`) және «Аяз ата» видеосының түпнұсқа дыбысы.
- Музыка мен дыбыс эффектілері: оларды `get_sounds.py` жүктейді.
- Sen Yapardın жинағы: бөлек плагин.
- Дауыс модельдері (`models` папкасы): тек жаңа дауыс жасағанда немесе сөздердің уақытын тапқанда керек. [Kokoro](https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2), [Parakeet](https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2).

### balga

Алдымен `audio/voice/` ішіне үш дауыс файлы керек: `damir.mp3`, `ake.mp3`, `apke.mp3` (мәтіні `voice/ELEVENLABS.md` ішінде). Эффектілер (CC0) [free-sfx-library](https://github.com/Robj1925/free-sfx-library) жинағынан жүктеледі, музыка жоқ.

```bash
cd balga
python3 audio/get_sounds.py                    # эффектілер
../.venv/bin/python film/face.py               # бет текстуралары
../.venv/bin/python film/pages.py              # кітап беттері
../.venv/bin/python audio/vo.py                # дауысты кесу
../.venv/bin/python audio/mix.py               # дыбысты араластыру
film/run.sh frames 648 3                       # барлық кадрлар (4 ядрода шамамен 2-3 сағат)
film/join.sh frames Balgashy_KZ.mp4            # субтитр, түс, дыбыс
```
