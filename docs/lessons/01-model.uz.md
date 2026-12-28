# 1-mashg'ulot: robot modeli nimadan iborat

## Bu sizga nima uchun kerak

Siz G1 qo'lini ko'tarishini xohlaysiz. Dasturga 3 radian burchakni yozasiz, yelka esa ertaroq to'xtaydi: bo'g'inning
chegarasi bor. Yoki tizzaga 1 signalini berib, 1 N·m moment kutasiz, tizza esa 1 rad burchakka qarab ketadi,
chunki yuritma momentni emas, burchakni qabul qiladi. Bularning hammasi model faylida yozilgan. Uni o'qiy oladigan kishi
robot nega aytganini qilmayotganini taxmin qilib o'tirmaydi, javobni bir daqiqada topadi.

0-mashg'ulotda siz G1'da 30 bo'g'in va 29 yuritma borligini ko'rdingiz va sonlar nega farq qilishini taxmin qildingiz. Endi
aniq javobni bilib olasiz va modelning istalgan ma'lumotini MuJoCo API orqali olishni o'rganasiz.

## Nimalarni o'rganasiz

- MJCF faylida jism, bo'g'in va yuritma teglarini topish va ularning o'zaro bog'liqligini tushuntirish.
- MuJoCo API orqali bo'g'inlar ro'yxatini burchak diapazonlari bilan radian va gradusda chiqarish.
- Yuritmalar ro'yxatini chiqarish va `gainprm` hamda `biasprm` bo'yicha ularning momentni yoki holatni boshqarishini aniqlash.
- Nega bo'g'inlar 30 ta, yuritmalar esa 29 ta ekanini tushuntirish.
- Bitta oyoq yoki qo'lning bo'g'inlar jadvalini diapazonlar, yuritmalar va moment chegaralari bilan tuzish.

## Vaqt

| Qism | Vaqt |
|---|---|
| Material | ≈ 30 daqiqa |
| Amaliyot | ≈ 50 daqiqa |
| Topshiriq | ≈ 60 daqiqa |
| O'zingizni tekshiring | ≈ 10 daqiqa |
| Jami | ≈ 2,5 soat |

[Kurs dasturida](../syllabus.md) mashg'ulotga 3 soat ajratilgan: model faylini o'qish uchun zaxira qoladi. Haqiqiy
vaqtni sinov guruhidan keyin aniqlashtiramiz.

## Model — bu daraxt

Qo'lni telefon orqali tasvirlayotganingizni tasavvur qiling. Siz aytasiz: «Yelka tanaga mahkamlanadi va gorizontal
o'q atrofida aylanadi. Yelkaga bilak mahkamlanadi, u tirsakda 120°dan ko'p bukilmaydi». Siz **jismlarni** (yelka, bilak),
**bo'g'inlarni** (ular qayerda va nima atrofida aylanadi) va **chegaralarni** (qanchagacha) nomladingiz. MJCF —
shunday tavsifning XML tilidagi ko'rinishi, uni MuJoCo o'qiydi.

Mana G1'ning haqiqiy faylidan parcha, chap tizza (MuJoCo Menagerie'dan `g1.xml`):

```xml
<body name="left_knee_link" pos="-0.078273 0.0021489 -0.17734" quat="0.996179 0 0.0873386 0">
  <joint name="left_knee_joint" axis="0 1 0" range="-0.087267 2.8798"/>
  ...
</body>
```

Undan uchta narsa ko'rinadi.

- **Jism** (`body`) — robotning qattiq detali. Jismlar bir-birining ichiga joylashgan: tizza — ota-ona son ichida,
  demak, u bilan birga harakatlanadi. Shunday qilib, `world`dan `pelvis` (chanoq) orqali kaftlar va tovonlargacha daraxt hosil bo'ladi.
  Modelda 31 jism bor, `world` bilan birga.
- **Bo'g'in** (`joint`) jismning ota-onasiga nisbatan qanday harakatlana olishini belgilaydi. `axis` — aylanish o'qi,
  `range` — burchak chegarasi. Bu fayldagi birliklar — radian (fayl boshida `angle="radian"`): 2,88 rad — bu 165°.
- Jismning ota-onadagi o'rni (`pos`, `quat`) detal qayerga mahkamlanishini ko'rsatadi. Burilishlar va kvaternionlar haqida batafsil —
  2-mashg'ulotda.

Alohida bo'g'in — `free` turidagi `floating_base_joint`. U motor emas: u chanoq fazoda qayerda turganini tasvirlaydi
(3 koordinata va burilish). Uning chegarasi ham, yuritmasi ham yo'q. Shuning uchun bo'g'inlar 30 ta, yuritmalar esa 29 ta.

## Yuritma — siz boshqaradigan narsa

Bo'g'in *qanday* harakatlanish mumkinligini tasvirlaydi. Uni **yuritma** (`actuator`) — motor modeli harakatlantiradi. Siz yuritmaga
`ctrl` sonini berasiz, uning ma'nosi esa turiga bog'liq:

- **Moment.** `ctrl` — N·m'dagi aylantiruvchi kuch. Bunday yuritma uchun `gainprm[0] = 1`, `biasprm` nollardan iborat.
- **Holat.** `ctrl` — kerakli burchak. Momentni MuJoCo o'zi hisoblaydi: `kp·(ctrl − burchak) − kv·tezlik`.
  Bunday yuritma uchun `gainprm[0] = kp`, `biasprm = [0, −kp, −kv]`.

G1 faylida barcha yuritmalar `<position class="g1" ... forcerange="-88 88"/>` tegi bilan tasvirlangan: bular holat yuritmalari,
`kp = 500` esa `<default class="g1">`da bir marta berilgan. Har bir yuritmaning `forcerange` chegarasi o'zinikidek: ±88, ±139, ±50, ±25
yoki ±5 N·m (tizza va `hip_roll` — ±139). U yakuniy momentni cheklaydi. Menagerie README'sida
modelni yaratish qadamlari orasida «Added joint position actuators (needs tuning)» deb yozilgan, ya'ni yuritmalar sozlashni talab qiladi. 3-mashg'ulotda siz
ularning ustiga o'z regulyatoringizni yozasiz.

!!! note "Model qayerdan va qaysi litsenziya bilan"

    `unitree_g1` modeli [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie)dan olingan, uning manbasi —
    Unitree Robotics'ning G1 tavsifi. Model litsenziyasi — BSD-3-Clause (model yonidagi `LICENSE` fayli). Biz
    modelni kursga nusxalamaymiz: `fetch_model.py` skripti uni qotirilgan commit bo'yicha yuklab oladi.

## Amaliyot

!!! warning "Boshlashdan oldin modelni yuklab oling"

    `python lessons/00-setup/check_env.py` `Окружение готово.` deb yozmasa, [0-mashg'ulotga](00-setup.md) qayting.
    Modelsiz daftar birinchi yacheykadayoq yiqiladi.

Taxminan ≈ 50 daqiqa oladi. Barcha buyruqlarni repozitoriy ildizidan `.venv` muhiti faollashtirilgan holda bajaring.

1. Model faylini matn muharririda oching: `third_party/mujoco_menagerie/unitree_g1/g1.xml`.
   Nima chiqishi kerak: boshida `<compiler angle="radian" .../>` va oxirga yaqin `<actuator>` blokini ko'rasiz.
2. `<body name="left_knee_link"` tegini va uning ichida `<joint name="left_knee_joint"`ni toping. `range`ni yozib oling.
   Nima chiqishi kerak: `-0.087267 2.8798`.
3. `<actuator>` blokida `left_knee_joint` bor qatorni toping va `forcerange`ni yozib oling.
   Nima chiqishi kerak: `-139 139`.
4. Jupyter'ni ishga tushiring: `python -m jupyter notebook lessons/01-model/practice.ipynb`. `SHOW_VIEWER = False` bor yacheykani
   o'zgartirmay qoldiring.
   Nima chiqishi kerak: daftar ochildi, birinchi yacheykada importlar turibdi.
5. «1. Тела» bo'limigacha yacheykalarni tartib bilan bajaring (Shift+Enter).
   Nima chiqishi kerak: `Тел (nbody): 31`, `Суставов (njnt): 30`, `Приводов (nu): 29`, `nq: 36`, `nv: 35`.
6. «2. Суставы» bo'limini bajaring. Jadvalda chap tizza qatorini toping va 2-qadam bilan solishtiring.
   Nima chiqishi kerak: tizza diapazoni `-0.087 … 2.880` rad, bu `-5.0 … 165.0` gradus. `floating_base_joint`da
   diapazon o'rniga «chegarasiz» turadi.
7. «3. Приводы» va «4. Какой сустав двигает какой привод» bo'limlarini bajaring.
   Nima chiqishi kerak: barcha yuritmalarda `kp` 500 ga teng, tizza momenti ±139 N·m, «Суставы без привода» ro'yxatida
   bitta nom: `floating_base_joint`. Yuritma turlari: `{'позиция'}`.
8. «5. Таблица суставов по префиксу» bo'limini bajaring va `"left_hip"` prefiksini `"left_ankle"` ga almashtiring.
   Nima chiqishi kerak: ikki qator, diapazoni `-0.87 … 0.52` bo'lgan `left_ankle_pitch_joint` va
   diapazoni `-0.26 … 0.26` bo'lgan `left_ankle_roll_joint`. Daftar butun oyoq-qo'l jadvalini qurmaydi: bu topshiriq.
9. «6. Поза по умолчанию» bo'limini bajaring.
   Nima chiqishi kerak: chap tizza burchagi `0.0`, u diapazonga kiradi. Ko'rish oynasi ochilmaydi.

## Topshiriq: oyoq-qo'l bo'g'inlari jadvali

«Yuritmalar ro'yxatini chiqarish…» va «Bitta oyoq yoki qo'lning bo'g'inlar jadvalini tuzish…» bandlarini tekshiradi. Nima uchun: shunday qilib
siz 3 va 4-mashg'ulotlarda ishlaydigan oyoq-qo'l pasportini yig'asiz: qaysi burchaklar ruxsat etilgan va qanday moment
berish mumkin. Taxminan ≈ 60 daqiqa oladi.

**O'ng oyoq** (6 bo'g'in: hip pitch/roll/yaw, knee, ankle pitch/roll) yoki **chap qo'l** (7 bo'g'in:
shoulder pitch/roll/yaw, elbow, wrist roll/pitch/yaw)ni tanlang. Chap oyoq namunada tahlil qilingan, shuning uchun uni olib bo'lmaydi.

Topshiring:

1. Har bir bo'g'in uchun bittadan qator bilan jadval bor `table.md` fayli. Ustunlar: `сустав | мин, рад | макс, рад | привод | предел момента, Н·м`.
   Nomlarni modeldan oling, burchaklarni radianda verguldan keyin ikki xona bilan, momentni butun son sifatida yozing. Qator namunasi:
   `| left_hip_pitch_joint | -2.53 | 2.88 | left_hip_pitch_joint | 88 |`.
2. Jadval ostida ikki-uch qatorli javob: oyoq-qo'lingizning qaysi bo'g'ini gradusda eng tor diapazonga ega va yuritmalar
   qanday turda (moment yoki holat), asoslab.

Topshirishdan oldin jadvalni `python tools/grade.py 1 table.md` buyrug'i bilan tekshiring (skript repozitoriyda, `tools/` papkasida).
Nima chiqishi kerak: oxirida `passed` (model yuklanmagan bo'lsa, `skipped` bo'ladi: avval `python lessons/00-setup/fetch_model.py`ni bajaring). Test yiqilsa, xato qaysi qatorda ekanini yozadi.

## Yechim namunasi

Namuna o'qituvchida, namunalarning yopiq repozitoriysidagi `lesson01/` papkasida turadi: saytga va talabalarga u tushmaydi.
Unda chap oyoq va o'ng oyoq hamda chap qo'l uchun javoblar tahlil qilingan. Topshiriqlarni tekshirish
`tools/grade.py 1` buyrug'i bilan o'tadi, odatda u jadvalni namuna bilan solishtiradi.

## Baholash mezonlari

Topshiriq [baholash](../grading.md) bo'yicha 8 ball turadi; topshiriq ichidagi taqsimotni kurs muallifi tasdiqlagan.

| Nimani tekshiramiz | To'liq ball | Qisman ball |
|---|---|---|
| Oyoq-qo'lning barcha bo'g'inlari | 2: barcha qatorlar joyida, nomlar modeldagidek | 1: bitta bo'g'in yetishmaydi; 0: bundan ko'proq yetishmaydi |
| Diapazonlar | 3: barcha diapazonlar to'g'ri (ruxsat etilgan xato 0,01 rad), `grade.py` e'tiroz bildirmaydi | 2: qatorlarning kamida uchdan ikki qismi to'g'ri; 1: kamida uchdan bir qismi; 0: uchdan birdan kam |
| Yuritmalar va moment chegaralari | 1: barcha qatorlarda yuritma nomi va moment to'g'ri | 0: xatolar bor |
| Jadval ostidagi javob | 2: to'g'ri bo'g'in va «holat» yuritma turi `gainprm`/`biasprm` bo'yicha asoslab nomlangan | 1: ikkitadan biri to'g'ri; 0: javob yo'q |

Ikki tekshiruvchi bir xil natijaga keladi: jadvalni `tools/grade.py` tekshiradi, javob namuna bilan solishtiriladi.

??? note "Odatiy xatolar: jadvalda manfiy va musbat diapazonlar almashib ketgan"

    O'ng tomonda ba'zi diapazonlarning ishoralari chap tomonnikining aksi. Masalan, `hip_roll`da. Chap
    tomondan qatorlarni nusxalamang: daftardan `limb_table` funksiyasini oling va uni o'z tomoningiz prefiksi bilan chaqiring, masalan, `"right_"`.
    Ortiqcha bo'g'inlarni (oyoqni tanlagan bo'lsangiz, qo'llarni) jadvalga olmang.

??? note "Odatiy xatolar: yuritma nomi bo'yicha topilmaydi"

    G1'da yuritma nomi va bo'g'in nomi mos keladi, lekin ishonchli bog'lanish — `model.actuator_trnid`. Daftarning 4-bo'limidagidek,
    qaysi yuritma sizning bo'g'iningizga murojaat qilishini izlab ko'ring.

??? note "Odatiy xatolar: radian o'rniga gradus"

    `grade.py` radian kutadi. Sizda 165 kabi sonlar bo'lsa, siz gradus yozgansiz: `np.radians(...)` bilan o'giring yoki
    qiymatlarni «рад» ustunlaridan nusxalang.

## O'zingizni tekshiring

1. Bo'g'in yuritmadan nimasi bilan farq qiladi?

    ??? note "Javob"

        Bo'g'in jism qanday harakatlana olishini tasvirlaydi (o'q va chegara). Yuritma — siz boshqaradigan motor.
        `floating_base_joint` bo'g'inida yuritma yo'q.

2. G1'da nega 30 bo'g'in va 29 yuritma bor?

    ??? note "Javob"

        Bitta bo'g'in — `free` turidagi `floating_base_joint`. U chanoqning dunyodagi o'rnini belgilaydi va motori yo'q.
        Qolgan 29 bo'g'inning har birida bittadan yuritma bor.

3. Siz tizza yuritmasiga `ctrl = 0.5` berdingiz. Bu nima: 0,5 N·m moment yoki burchak?

    ??? note "Javob"

        0,5 rad burchak, chunki yuritma holat yuritmasi: `gainprm[0] = 500`, `biasprm = [0, −500, −kv]`. Moment
        `kp·(0,5 − burchak) − kv·tezlik` bo'yicha hisoblanadi va ±139 N·m chegarasi bilan kesiladi.

4. Hujjatda bo'g'in burchagi 2,88 deb ko'rsatilgan. Bu radianmi yoki gradusmi, qanday tekshirish mumkin?

    ??? note "Javob"

        MJCF boshidagi `<compiler angle="..."/>` bo'yicha. G1 faylida `radian` turibdi, demak, 2,88 rad ≈ 165°.

## Xulosa

- G1 modeli — jismlar daraxti: jismlar bo'g'inlar bilan ulangan, burchak chegaralari `range`da yotadi.
- MuJoCo API orqali siz bo'g'in nomlari va diapazonlarini hamda yuritma parametrlarini olasiz.
- G1 yuritmalari holat yuritmalari: `ctrl` — burchak, moment emas.
- Bo'g'inlar yuritmalardan bittaga ko'p, chunki chanoqning erkin bo'g'ini bor.
- Siz oyoq-qo'l pasportini yig'a olasiz: bo'g'inlar, diapazonlar, yuritmalar, moment chegaralari.

Hammasi qanday o'tganini [fikr-mulohaza shaklida](../feedback.md) aytib bering.
