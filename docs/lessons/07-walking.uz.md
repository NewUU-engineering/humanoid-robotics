# 7-mashg'ulot: tayyor yurish kontrollerini ishga tushirish

## Bu sizga nima uchun kerak

Siz robot stolgacha yetib borishini xohlaysiz. Gumanoidning yurishini noldan yozish ilmiy guruhning bir yillik ishi: navbatma-navbat poldan uzilayotgan ikki oyoqda muvozanat saqlash kerak. Lekin noldan boshlashning keragi yo'q. Unitree'da yurishni allaqachon biladigan ochiq neyrotarmoq bor, unga qayerga va qanday tezlikda yurishni aytish kifoya. Haqiqiy loyihalar ham shunday tuzilgan: pastda tayyor yurish kontrolleri ishlaydi, yuqorida sizning dasturingiz buyruqlar beradi.

Bu mashg'ulotda siz shunday siyosatni (policy) MuJoCo'da oddiy protsessorda ishga tushirasiz, robot tezlik buyruqlariga qanday javob berishini ko'rasiz va G1ni nuqtadan nuqtaga marshrut bo'ylab olib boradigan dastur yozasiz.

## Nimalarni o'rganasiz

- G1ning tayyor yurish siyosatini ishga tushirish va unga oldinga, yonga tezlik hamda burilishni berish.
- Siyosat kirishda nimani olishi va nimani qaytarishini tushuntirish.
- Siyosat manbasini, litsenziyasini va mahkamlangan versiyasini aytish.
- Buyurtma qilingan tezlikni haqiqiysi bilan solishtirish va robot barqaror yuradigan buyruqlar chegarasini topish.
- Robot o'rni va maqsad bo'yicha tezlik buyrug'ini beradigan funksiya yozish.
- G1ni bir nechta nuqtadan iborat marshrut bo'ylab olib o'tish va «ko'r-ko'rona» yurish nega ishlamasligini tushuntirish.

## Vaqt

| Qism | Vaqt |
|---|---|
| Material | ≈ 30 daq |
| Amaliyot | ≈ 60 daq |
| Topshiriq | ≈ 75 daq |
| O'zingizni tekshiring | ≈ 15 daq |
| Jami | ≈ 3 soat |

Bu [kurs dasturidagi](../syllabus.md) baho bilan mos keladi. Haqiqiy vaqtni sinov guruhidan keyin aniqlaymiz.

## Siyosat qayerdan olinadi

**Siyosat** (policy) bu robot «sezgan» narsaga qarab nima qilishni aytadigan funksiya. Bu yerda u simulyatorda kuchaytirib o'rgatish (reinforcement learning) yo'li bilan o'qitilgan kichik neyrotarmoq: minglab virtual robotlar yurishni va yiqilmaslikni o'rganmaguncha mashq qilgan. O'qitishni biz kursda qilmaymiz, bizga tayyor natija kerak.

| Nima | Qiymat |
|---|---|
| Manba | Unitree Robotics kompaniyasining [unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym) repozitoriysi, `deploy/pre_train/g1/motion.pt` fayli |
| Mahkamlangan versiya | `276801e46c5d433564f24658bac64f254b7d2d4b` kommiti (25.07.2025) |
| SHA-256 nazorat yig'indisi | `cf668f75b90d1abf73d2b87612a6e76bccc61ff7e083b63582d3f6aaa3c1759d` |
| Litsenziya | [BSD 3-Clause](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/LICENSE): litsenziya matni va mualliflik huquqi haqidagi xabarni saqlasangiz va reklama uchun Unitree nomidan foydalanmasangiz, tijorat maqsadlarida ham foydalanish va tarqatish mumkin |
| Robot modeli | [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie)dan `unitree_g1`, `0b8773ab17a2472e819ac366cd9f73d4df352435` kommiti, litsenziyasi ham BSD 3-Clause (Unitree Robotics) |

`lessons/07-walking/fetch_policy.py` skripti aynan shu versiyani yuklab oladi va nazorat yig'indisini solishtiradi. Shuning uchun barcha talabalarda siyosat bir xil va natijalar takrorlanadi.

!!! note "Bu yuridik maslahat emas"

    Biz litsenziya matnlarini o'qib chiqdik: ikkalasi ham standart BSD 3-Clause. Kursdan pullik foydalanish haqidagi qarorni kurs muallifi qabul qiladi.

### Siyosat nimani oladi va nimani qaytaradi

Siyosat soniyasiga 50 marta 47 ta son oladi:

| Nima | Sonlar |
|---|---|
| Tananing burchak tezligi (giroskop), 0,25 ga ko'paytirilgan | 3 |
| Og'irlik kuchining tana sistemasidagi yo'nalishi (siyosat og'ishni shu orqali sezadi) | 3 |
| `(vx, vy, wz)` buyrug'i, `(2, 2, 0,25)` ga ko'paytirilgan | 3 |
| 12 ta oyoq bo'g'imining «tik turish» holatiga nisbatan burchaklari | 12 |
| 12 ta oyoq bo'g'imining tezliklari, 0,05 ga ko'paytirilgan | 12 |
| Siyosat o'tgan qadamda bergan harakat | 12 |
| Qadam fazasining `sin` va `cos` qiymatlari (qadam davri 0,8 s) | 2 |

U 12 ta son qaytaradi: oyoq bo'g'imlari burchaklariga tuzatishlar. Bo'g'imning maqsad burchagi = `0,25 · harakat + tik turish burchagi`. Keyin sizga [3-mashg'ulotdan](03-pd-control.md) tanish PD-regulyator momentni `kp · (maqsad − burchak) − kd · tezlik` formulasi bo'yicha hisoblaydi, koeffitsiyentlar o'sha repozitoriyning `deploy/deploy_mujoco/configs/g1.yaml` faylidan olinadi (masalan, tizza: `kp = 150`, `kd = 4`).

Siyosat ichida 64 neyronli LSTM qatlami bor: bu xotirali neyrotarmoq, u oldingi qadamlarni eslab qoladi, shuning uchun qadamlar uzuq-yuluq emas, ritmik chiqadi. `.pt` fayl bu vaznlari bor oddiy zip-arxiv. Biz uni o'qiymiz va tarmoqni NumPy'da hisoblaymiz (`src/g1course/walking.py` ga qarang), shuning uchun PyTorch o'rnatish shart emas.

### Tezlik buyrug'i

Buyruq tana sistemasidagi uchta sondan iborat:

- `vx` oldinga tezlik, m/s (manfiy bo'lsa orqaga);
- `vy` chapga yon tezlik, m/s;
- `wz` vertikal o'q atrofida soat strelkasiga qarshi burilish, rad/s.

Siyosat −1 dan 1 gacha diapazonda o'qitilgan. Biz ehtiyotkor chegaralarni oldik, ularning ichida sinovlarimizda robot ketma-ket 2 daqiqa yurdi va yiqilmadi: `|vx| ≤ 0,6 m/s`, `|vy| ≤ 0,3 m/s`, `|wz| ≤ 0,8 rad/s`. `Walker` klassi buyruqni bu chegaralargacha o'zi kesadi.

### Modelda nimani o'zgartirdik

Siyosat G1ning boshqa versiyasida o'qitilgan: 12 ta bo'g'im, qo'llar va bel tanaga payvandlangan. Menagerie'da G1da 29 ta bo'g'im bor, shuning uchun:

- 12 ta oyoq bo'g'imini siyosat boshqaradi;
- bel va qo'llar (17 ta bo'g'im) PD-regulyator bilan nol holatda ushlab turiladi (`kp = 200`, `kd = 10`);
- Menagerie yuritmalari pozitsion, ularning o'z o'rnatilgan regulyatori bor. Biz ularni momentli qilamiz: `ctrl` signali bevosita N·m dagi moment, moment chegarasi modeldan qoladi;
- barcha bo'g'imlarga siyosat o'qitilgan modeldagidek kichik ishqalanish qo'shilgan (demferlash 0,001 va quruq ishqalanish 0,1).

Bularning hammasini `Walker` yaratilganda o'zi bajaradi. Fizika 0,002 s qadam bilan hisoblanadi, siyosat har 10 qadamda, ya'ni har 0,02 s da javob beradi.

### Robot qayerdaligini qayerdan biladi

Siyosatga koordinatalar kerak emas: u faqat o'z bo'g'imlarini, giroskopni va og'ishni «eshitadi». Lekin robotni nuqtaga olib boradigan sizning dasturingizga o'rin va yo'nalish kerak. Simulyatorda ularni to'g'ridan-to'g'ri o'qish mumkin: `walker.pose()` tosning `(x, y, kurs)` ini qaytaradi. Haqiqiy robotda buning uchun alohida joylashuvni aniqlash tizimi kerak. Bu allaqachon keyingi daraja.

## Amaliyot

≈ 60 daq vaqt oladi. Daftar: `lessons/07-walking/practice.ipynb`. 0-mashg'ulotdagi G1 modeli va siyosat kerak.

!!! warning "Repozitoriy ildizidan va `.venv` muhitida ishga tushiring"

    Avval siyosatni yuklab oling: `python lessons/07-walking/fetch_policy.py`. Skript Unitree repozitoriysidan bitta siyosat faylini va litsenziya faylini (taxminan 150 KB) oladi va `third_party/unitree_rl_gym/` ga qo'yadi. Bu papkani git'ga qo'shmang.

!!! note "Videokarta kerak emas"

    Hammasi protsessorda hisoblanadi. 20 soniyalik yurish taxminan 1 soniyada hisoblanadi.

1. Siyosatni yuklab oling: `python lessons/07-walking/fetch_policy.py`.
   Nima chiqishi kerak: oxirgi qatorlar `Готово: …/motion.pt` va `Коммит unitree_rl_gym: 276801e46c5d433564f24658bac64f254b7d2d4b`.
2. Yurishni ishga tushiring: `python lessons/07-walking/walk.py`.
   Nima chiqishi kerak: `Прошло 10.0 с симуляции. Таз в точке x = 5.04 м, y = 0.53 м, курс 11°.` qatori va o'rtacha tezlik taxminan 0,51 m/s. Raqamlar yuzdan bir farq qilishi mumkin.
3. Burilishni bering: `python lessons/07-walking/walk.py --vx 0.4 --wz 0.3 --seconds 8`.
   Nima chiqishi kerak: robot chapga yoy bo'ylab yuradi, oxirida yo'nalish taxminan 137°, to'g'ri chiziq bo'yicha o'rtacha tezlik taxminan 0,31 m/s.
4. Chegaradan oshiring: `python lessons/07-walking/walk.py --vx 3`.
   Nima chiqishi kerak: buyruq juda katta ekani va robot `(0.6, 0.0, 0.0)` olishi haqida xabar, tezlik taxminan 0,60 m/s.
5. Xohlasangiz, yurishni oynada ko'ring: `python lessons/07-walking/walk.py --view`. macOS'da `python` o'rniga `mjpython` ishga tushiring.
   Nima chiqishi kerak: polda yurayotgan G1 bilan oyna. Tugatish uchun oynani yoping.
6. Daftarni oching: `jupyter notebook lessons/07-walking/practice.ipynb`. 1–3-kataklarni tartib bilan ishga tushiring (Shift+Enter).
   Nima chiqishi kerak: `SHOW_VIEWER = False`, oyna ochilmaydi, `Шаг физики, с: 0.002` chop etiladi va yo'l oxiri taxminan `[5.04 0.53]`.
7. «Команда и траектория» grafigi katagini ishga tushiring.
   Nima chiqishi kerak: beshta chiziqli yuqoridan ko'rinish: to'g'ri chiziq, turli tomonlarga ikkita yoy, yonga yurish va orqaga yurish.
8. «Насколько точно робот выполняет команду» katagini ishga tushiring.
   Nima chiqishi kerak: jadval, unda 0,2 / 0,4 / 0,6 m/s buyrug'ida robot 0,25 / 0,44 / 0,63 m/s bilan yuradi: u buyurtmadan biroz tezroq yuradi.
9. «Маршрут вслепую: квадрат 2 × 2 м» katagini ishga tushiring.
   Nima chiqishi kerak: robot yo'li kvadratni deyarli takrorlaydigan grafik va `расстояние до старта, м: 0.04` qatori.
10. `TURN_S` ni 2.3 ga, keyin 3.0 ga o'zgartiring va katakni qayta ishga tushiring.
    Nima chiqishi kerak: yo'l kvadratdan chetga chiqadi, oxirida startgacha masofa taxminan 1,5 m va 1,1 m. Burilishdagi kichik xato burchakdan burchakka to'planadi, robot esa uni ko'rmaydi. Topshiriqda aloqani aynan shu sababli yopasiz.

## Topshiriq: G1ni marshrut bo'ylab olib o'tish

«Robot o'rni va maqsad bo'yicha tezlik buyrug'ini beradigan funksiya yozish» va «G1ni marshrut bo'ylab olib o'tish…» bandlarini tekshiradi. ≈ 75 daq vaqt oladi.

Nima uchun: har qanday navigatsiya shunday ishlaydi. Bir qatlam qayerga borishni tanlaydi va tezlik buyruqlarini beradi, boshqa qatlam (tayyor siyosat) oyoqlarni almashtiradi. Siz yozadigan dastur yakuniy loyiha uchun ham kerak.

Qoralama fayl: `lessons/07-walking/assignment.py`. Unda ikkita funksiyani to'ldiring.

1. `command_for(pose, target)` robot o'rni `pose = (x, y, kurs)` va maqsad `target = (x, y)` ni oladi, `(vx, vy, wz)` buyrug'ini qaytaradi. G'oya: maqsad tomon yo'nalishni hisoblaymiz, kurs bilan solishtiramiz, kurs xatosiga proporsional burilamiz. Robot deyarli maqsadga qarab turganda oldinga yuramiz. Maqsad juda yonda yoki orqada bo'lsa, avval joyida burilamiz.
2. `walk_route(walker, waypoints, tolerance=0.3, timeout=60.0)` robotni marshrut nuqtalari bo'ylab tartib bilan olib boradi: siklda `walker.pose()` ni o'qiydi, `command_for` orqali buyruqni hisoblaydi va `walker.step(cmd)` ni chaqiradi. Tos nuqtaga `tolerance` metrdan yaqin bo'lsa, nuqtaga yetilgan hisoblanadi. Funksiya yetilgan nuqtalar sonini qaytaradi va robot yiqilsa, `timeout` soniya simulyatsiya (`walker.time`) o'tsa yoki marshrut tugasa to'xtaydi.

O'zini tekshirish uchun misol: kvadrat `[(2, 0), (2, 2), (0, 2), (0, 0)]`. Namuna uni 19 s simulyatsiyada o'tadi. Ekranda va testda o'rin bu tosning polda metrlardagi koordinatalari; start (0, 0) nuqtada, kurs 0 `x` o'qi bo'ylab.

Yechimni o'z buyrug'ingiz bilan tekshiring: `python tools/grade.py 7 lessons/07-walking/assignment.py`. Test faqat misolni emas, ko'proq narsani tekshiradi: unda boshqa marshrutlar (soat strelkasi bo'ylab kvadrat, zigzag, orqadagi nuqta) bor. Misolga moslab yozilgan yechim o'tmaydi.

Topshiring: `assignment.py` faylini va `tools/grade.py` chiqishini to'liq.

Baholash mezonlari (topshiriq [baholashda](../grading.md) 7 ball turadi). `tests/lessons/test_lesson07.py` testi tekshiradi: nuqta bo'yicha ruxsat 0,3 m, marshrutga 60 s simulyatsiya limiti.

| Nimani tekshiramiz | To'liq ball | Qisman ball |
|---|---|---|
| `command_for`: burilish ishorasi, burilishning qisqa yo'li, to'g'ri yurish, maqsaddan uzoqlashib yurmaslik (`test_command_*` testlari) | 3: to'rtta test ham o'tadi | 1: faqat `test_command_turns_toward_target` o'tadi |
| `walk_route` robotni «soat strelkasi bo'ylab kvadrat» marshrutida olib o'tadi (`test_route_is_walked` testi) | 1: barcha nuqtalarga yetilgan, robot yiqilmagan, 60 s ga sig'ilgan | 0 |
| Xuddi shu «zigzag» marshruti uchun | 1 | 0 |
| Xuddi shu «orqadagi nuqta» marshruti uchun | 1 | 0 |
| `walk_route` `timeout` bo'yicha to'xtaydi (`test_timeout_is_respected`) | 1: o'tadi | 0 |

??? note "Maslahat: robot joyida aylanyapti yoki maqsad atrofida aylanib yuribdi"

    `wz` ishorasini tekshiring: maqsad chapda bo'lsa, burilish soat strelkasiga qarshi, demak `wz` musbat. Yana bir sabab: maqsad yon tomonda uzoq bo'lsa ham oldinga yuryapsiz. Kurs xatosi taxminan 0,6 rad (35°) dan katta bo'lguncha `vx = 0` qo'ying va faqat buriling.

??? note "Maslahat: maqsad orqada, robot esa uzoq yoki boshqa tomonga burilyapti"

    Kurslar ayirmasini −π dan π gacha diapazonga keltirish kerak, masalan, `math.atan2(math.sin(e), math.cos(e))`. Aks holda kurs 3 rad, maqsad −3 rad bo'lganda xato −6 rad chiqadi va robot «uzun yo'ldan» ketadi.

??? note "Maslahat: robot burilishlarda yoki maqsad yonida yiqilyapti"

    Buyruq juda keskin o'zgaryapti. 0,6 m/s dan ortiq tezlik va 0,8 rad/s dan ortiq burilish so'ramang (`Walker` ularni baribir kesadi). Maqsad yonida o'tib ketmaslik va keskin tormozlamaslik uchun `vx` ni masofaga proporsional kamaytiring.

??? note "Maslahat: test qotib qoladi yoki juda uzoq o'tadi"

    `walk_route` da vaqt tekshiruvi yo'q. Siklda `walker.time >= timeout` va `walker.fallen` ni tekshiring.

## O'zingizni tekshiring

1. Siyosat kirishda nimani oladi va nimani qaytaradi?

    ??? note "Javob"

        Kirish: 47 ta son (giroskop, og'irlik kuchi yo'nalishi, tezlik buyrug'i, oyoq bo'g'imlarining burchak va tezliklari, o'tgan harakat, qadam fazasi). Chiqish: oyoq bo'g'imlari burchaklariga 12 ta tuzatish, ulardan PD-regulyator momentlar hosil qiladi.

2. Siyosat qayerdan olingan, uning litsenziyasi qanday va mahkamlangan versiya nega muhim?

    ??? note "Javob"

        Unitree kompaniyasining `unitree_rl_gym` repozitoriysidan, litsenziya BSD 3-Clause, kommit `276801e…`. Versiya mahkamlanmasa, repozitoriydagi fayl o'zgarib ketishi mumkin va turli talabalarda robot turlicha yuradi.

3. Siz `vx = 0,4` so'raysiz, robot esa 0,44 m/s bilan yuradi. Nega buni kodingizdagi xato deb hisoblab bo'lmaydi?

    ??? note "Javob"

        Siyosat neyrotarmoq, u buyruqni faqat taxminiy kuzatadi. Shuning uchun buyruq bo'yicha robot qayerda bo'lishini aniq hisoblab bo'lmaydi va o'rin bo'yicha teskari aloqa kerak.

4. Robot (0, 0) nuqtada, kursi 0, maqsad (0, 2) nuqtada. `wz` ning ishorasi qanday?

    ??? note "Javob"

        Musbat: maqsad chapda, burilish soat strelkasiga qarshi. Maqsad tomon yo'nalish π/2 rad, kurs xatosi +π/2.

5. Nega «ko'r-ko'rona» (vaqt hisobi bo'yicha) marshrut yaramaydi, `walk_route` esa yaraydi?

    ??? note "Javob"

        Burilishdagi kichik xato burchakdan burchakka to'planadi va kvadrat yopilmaydi. `walk_route` har 0,02 s da robot qayerdaligini ko'radi va buyruqni to'g'rilaydi.

## Xulosa

- Siz G1ning tayyor yurish siyosatini protsessorda ishga tushirasiz va unga oldinga, yonga tezlik hamda burilish berasiz.
- Siz siyosat qayerdan olinganini, qanday litsenziya ostida va qaysi versiyada ekanini bilasiz.
- Siz siyosat kirishda nimani olishi va nimani qaytarishini tushuntirasiz.
- Siz o'rin va maqsad bo'yicha tezlik buyrug'ini beradigan funksiya yozasiz va G1ni marshrut bo'ylab olib o'tasiz.
- Siz o'rin bo'yicha teskari aloqasiz xato to'planishini bilasiz va uni yopishni uddalaysiz.

Qanday o'tganini [fikr-mulohaza shaklida](../feedback.md) yozing: qayerda qotib qolganingiz ayniqsa muhim.

## Qo'shimcha

- [unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym): siyosat qayerdan olingan, qanday o'qitiladi va haqiqiy G1da qanday ishga tushiriladi.
- [MuJoCo Menagerie: unitree_g1](https://github.com/google-deepmind/mujoco_menagerie/tree/main/unitree_g1): robot modeli.
