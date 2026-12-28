# 2-dars: robot uchun matematika

## Bu sizga nima uchun kerak

Siz G1 panjasi «robot oldidagi 30 sm masofada, stol balandligida» yotgan kubikka tegishini xohlaysiz. Kamera kubikning
joyini o'z koordinatalar sistemasida aytadi. Robotning tos qismi burilgan va dunyo boshida turmaydi. Tirsak 60° ga
bukilgan. Koordinatalarni bir sistemadan ikkinchisiga o'tkazishni va MuJoCo har bir bo'g'inni tasvirlash uchun
ishlatadigan burilishlarni o'qishni o'rganmaguningizcha, bunday har qanday masala ishoralarni taxmin qilishga aylanadi.

Bu yerda matematika aynan keyingi darslarga yetadigancha: vektorlar, koordinatalar sistemalari, burchaklar va
kvaternionlar. Matritsa algebrasi va burilishlar nazariyasini o'rganmaysiz, amaliy usullarni olasiz va ularni G1
modelida tekshirasiz.

## Nimalarni o'rganasiz

- Dunyo koordinatalar sistemasi bo'g'in koordinatalar sistemasidan nimasi bilan farq qilishini tushuntirish.
- G1 ning istalgan bo'g'inining joylashuvi va yo'nalishini `data.xpos` va `data.xquat` dan topish.
- Nuqtani bo'g'in sistemasidan dunyo sistemasiga va teskarisiga o'tkazish.
- O'q va burchakdan kvaternion yasab, u bilan vektorni burish.
- `(w, x, y, z)` kvaternionini o'qish: burilish burchagi va o'qini topish.
- Bo'g'im burchagi bo'g'inning yo'nalishini qanday o'zgartirishini tushuntirish.

## Vaqt

| Qism | Vaqt |
|---|---|
| Material | ≈ 40 daq |
| Amaliyot | ≈ 60 daq |
| Topshiriq | ≈ 90 daq |
| O'zingizni tekshiring | ≈ 20 daq |
| Jami | ≈ 3,5 soat |

[Kurs dasturida](../syllabus.md) bu dars uchun 4 soat ajratilgan: yarim soat zaxirada qoladi. Haqiqiy vaqtni sinov
guruhidan keyin aniqlaymiz.

## Vektorlar va koordinatalar sistemalari

Misoldan boshlaymiz. G1 modelida tos (`pelvis`) `(0, 0, 0.79)` nuqtada turadi: sonlar metrda, tartib bilan `x`, `y`, `z`.
Uzunligi va yo'nalishi bor uchta son — bu **vektor**. `(x, y, z)` vektorning uzunligi `√(x² + y² + z²)` ga teng. Ikki
nuqta ayirmasi — biridan ikkinchisiga yo'nalgan vektor, nuqtalar orasidagi masofa esa shu vektorning uzunligi.

Lekin «(0, 0, 0.79)» faqat «nimaga nisbatan» degan savol bilan birga ma'no beradi. Javobni **koordinatalar sistemasi**
beradi: boshlang'ich nuqta va uchta o'q. MuJoCo da ularning ikki turi bor.

- **Dunyo sistemasi** butun sahna uchun bitta. Boshi polda yotadi, `z` o'qi yuqoriga qaragan, og'irlik kuchi esa `-z`
  bo'ylab ta'sir qiladi (modelda `(0, 0, -9.81)` m/s²).
- **Bo'g'inning lokal sistemasi** har bir bo'g'in (`body`) uchun alohida. Boshi bo'g'inning mahkamlangan nuqtasida,
  o'qlari u bilan birga buriladi. Tirsak bukilganda bilak sistemasi panja bilan birga siljiydi va buriladi.

Panja sistemasidagi `(0.1, 0, 0)` nuqta — «panjaning `x` o'qi bo'ylab 10 sm oldinda». Dunyo sistemasida uning
koordinatalari boshqacha va robot qo'lini qimirlatganda o'zgaradi. Ikkala variantni ham hisoblay bilish kerak.

## Bo'g'inning joylashuvi va yo'nalishi

Bo'g'inning dunyo sistemasidagi holati ikki obyektdan iborat:

- **joylashuv** — uchta sondan iborat vektor: bo'g'in sistemasining boshi qayerda yotadi;
- **yo'nalish** — burilish: bo'g'in sistemasining o'qlari qayoqqa qaraydi.

MuJoCo ularni `mujoco.mj_forward(model, data)` chaqirilganda hisoblab, `data` ga joylaydi:

| Massiv | Ichida nima bor | Shakli |
|---|---|---|
| `data.xpos[i]` | `i`-bo'g'inning dunyo sistemasidagi joylashuvi, m | 3 ta son |
| `data.xquat[i]` | `i`-bo'g'inning yo'nalishi, kvaternion `(w, x, y, z)` | 4 ta son |
| `data.xmat[i]` | o'sha yo'nalish 3×3 matritsa ko'rinishida, 9 ta songa yozilgan | 9 ta son |

Bo'g'inning `i` indeksi nomi bo'yicha olinadi: `mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "pelvis")`.
`mj_forward` chaqirilmasa, massivlarda eski qiymatlar turadi — bu tez-tez uchraydigan xato.

## Burchaklar va burilishlar

Bo'g'im burchagi `data.qpos` va MuJoCo dagi barcha burchaklar **radianlarda** o'lchanadi: `180° = π ≈ 3,1416 rad`,
`90° ≈ 1,5708 rad`. O'tkazish: `np.radians(gradus)` va `np.degrees(radian)`. G1 bo'g'imlarining `model.jnt_range`
dagi diapazonlari ham radianlarda: masalan, chap tirsakniki `-1,0472` dan `2,0944` rad gacha, ya'ni −60° dan 120° gacha.

Burchak ishorasini o'ng qo'l qoidasi belgilaydi: bosh barmoq bo'g'im o'qi bo'ylab, qolgan barmoqlar esa musbat
yo'nalishni ko'rsatadi.

Ikki xil burilishni bilish kerak: bitta o'q atrofidagi burilish va bunday burilishlar ketma-ketligi. Fazodagi
burilish maktabdagi «qo'shiluvchilarning o'rni almashsa, yig'indi o'zgarmaydi» qoidasiga bo'ysunmaydi. Misol:
`(0, 1, 0)` vektorni oling.

- `x` atrofida 90° ga, keyin `z` atrofida 90° ga burdingiz: `(0, 0, 1)` chiqdi.
- `z` atrofida 90° ga, keyin `x` atrofida 90° ga burdingiz: `(-1, 0, 0)` chiqdi.

Shuning uchun burilishlar tartibi doim muhim.

## Burilish matritsasi

Burilish 3×3 matritsa bilan yoziladi. Uning siz foydalanadigan uchta xossasi bor:

- matritsa ustunlari — burilgan sistemaning o'qlari, dunyo sistemasida yozilgan;
- vektorni burish uchun uni matritsaga ko'paytiriladi: `R @ v`;
- teskari burilish — murakkab hisob emas, transponirlangan `R.T` matritsa.

Bundan sistemalar orasida o'tish formulalari kelib chiqadi. Bo'g'inning joylashuvi `p`, yo'nalish matritsasi `R` bo'lsin:

```text
dunyo nuqtasi = p + R @ lokal nuqta
lokal nuqta = R.T @ (dunyo nuqtasi − p)
```

Birinchi formula avval nuqtani buradi, keyin siljitadi. Ikkinchisi hammasini teskari tartibda bajaradi.

## Kvaternion

MuJoCo burilishni faqat matritsa bilan emas, **kvaternion** bilan ham saqlaydi — to'rtta son `(w, x, y, z)`. U
matritsadan ixchamroq, yaxlitlash xatolarini to'plamaydi va o'q hamda burchakdan oson tuziladi.

`n` o'q (uzunligi 1 bo'lgan vektor) atrofida `θ` burchakka burilish quyidagicha yoziladi:

```text
q = (cos(θ/2), sin(θ/2)·nx, sin(θ/2)·ny, sin(θ/2)·nz)
```

Misol: `z` o'qi atrofida 90° ga burilish — bu `(0,7071; 0; 0; 0,7071)`: `cos 45° = sin 45° ≈ 0,7071`.

Nimani esda tutish muhim:

- **`(w, x, y, z)` tartibi**: `w` soni birinchi turadi. SciPy va ROS kutubxonalarida tartib `(x, y, z, w)`. Agar
  aralashtirsangiz, burilish noto'g'ri chiqadi, xato haqida esa xabar berilmaydi.
- Burilish kvaternionining uzunligi 1 ga teng. «Burilish yo'q» — bu `(1, 0, 0, 0)`.
- Kvaterniondan burchak: `θ = 2·arccos(w)`. O'q `(x, y, z)` bo'ylab yo'nalgan.
- `q` va `−q` kvaternionlari bir xil burilishni beradi.
- `v` vektorni `q = (w, u)` kvaternion bilan burish, bunda `u = (x, y, z)`:
  `v' = v + 2w·(u × v) + 2·u × (u × v)`. `×` belgisi — vektor ko'paytma, `np.cross`.
- «Avval `b`, keyin `a`» murakkab burilishi — `a·b` ko'paytma (MuJoCo da `mujoco.mju_mulQuat`). Tartib yana muhim.

MuJoCo da tayyor funksiyalar bor: `mju_rotVecQuat` vektorni buradi, `mju_axisAngle2Quat` o'q va burchakdan
kvaternion yasaydi, `mju_mulQuat` kvaternionlarni ko'paytiradi, `mju_negQuat` teskari burilishni beradi.

## Amaliyot

!!! warning "Avval mj_forward"

    `data` dagi bo'g'inlar joylashuvi faqat `mujoco.mj_forward` dan keyin yangilanadi. Agar `data.qpos` ni o'zgartirib,
    uni chaqirmasangiz, `xpos` va `xquat` oldingi holatni ko'rsatadi.

!!! note "G1 modeli kerak"

    Daftar G1 ni `g1course.model.load_model` orqali yuklaydi. Model bo'lmasa, `python lessons/00-setup/fetch_model.py`
    ni bajaring (0-dars). Model MuJoCo Menagerie dan `0b8773ab17a2472e819ac366cd9f73d4df352435` commitida olinadi.

≈ 60 daqiqa oladi. `lessons/02-math/practice.ipynb` daftarini oching (repozitoriy ildizidan `jupyter lab` yoki
`jupyter notebook`). Kataklarni yuqoridan pastga qarab bajaring; videokartasiz noutbukda butun daftarning bajarilish
vaqti bir necha soniya.

1. Birinchi katakni bajaring: u G1 ni yuklaydi va «tik turibdi» holatiga qo'yadi.
   Nima chiqishi kerak: `Звеньев в модели: 31` qatori.
2. 1-bo'limni bajaring va `pelvis`, chap tirsak va chap panja tanalarining `xpos` va `xquat` qiymatlarini o'qing.
   Nima chiqishi kerak: `pelvis` uchun `xpos=[0. 0. 0.79]` va `xquat=[1. 0. 0. 0.]`, ya'ni tos `(0, 0, 0,79)` m da turibdi va burilmagan.
   `left_wrist_yaw_link` uchun joylashuv `[-0.017 0.2218 0.7209]` ga yaqin.
3. 2-bo'limni bajaring: `xmat` matritsasi va panja o'qlari.
   Nima chiqishi kerak: o'qlarning uchta vektori va `R @ R.T` da birlik matritsa, ya'ni panja o'qlari o'zaro perpendikulyar va uzunligi 1.
4. 3-bo'limni bajaring: panja sistemasidagi `(0,1; 0; 0)` nuqta dunyo sistemasiga uch usulda o'tkaziladi.
   Nima chiqishi kerak: `совпадают: True`, dunyo nuqtasi `[-0.0078 0.2419 0.6234]` ga yaqin.
5. 4-bo'limni bajaring: teskari o'tkazish va panjaning tos sistemasidagi joylashuvi.
   Nima chiqishi kerak: `вернулись в систему кисти: [0.1 0. 0.]` va `начало кисти в системе таза: [-0.017 0.2218 -0.0691]`: panja tosdan 22 sm chapda va 7 sm pastda.
6. 5-bo'limni bajaring: chap tirsak 0, 0,5 va 1 rad ga bukiladi.
   Nima chiqishi kerak: panjaning `xpos` va `xquat` qiymatlari har xil bo'lgan uchta qator. Panja `z` balandligi qanday o'zgarganini yozib oling (u ≈ 0,86 dan ≈ 0,73 m gacha tushadi).
7. 6-bo'limni bajaring: panja kvaternioni burchak va o'qqa ajratiladi.
   Nima chiqishi kerak: taxminan `69.5°` burilish, kvaternion uzunligi `1.0000`, qaytadan yig'ilgan kvaternion esa asliga mos keladi.
8. 5-bo'lim katagida `left_elbow_joint` bo'g'imini `left_shoulder_pitch_joint` ga, 0,5 qiymatini esa `model.jnt_range`
   diapazonidagi istalgan qiymatga o'zgartiring, so'ng 5–6-kataklarni qayta ishga tushiring.
   Nima chiqishi kerak: panja joylashuvi va kvaternioni o'zgardi, kvaternion uzunligi esa avvalgidek 1.

Robotni oynada ko'rmoqchi bo'lsangiz, daftarda `SHOW_VIEWER = True` qiling. Odatda oyna o'chirilgan, shunda daftarni
interfeyssiz ishga tushirish mumkin.

## Topshiriq: G1 da matematika

Topshiriq «Nuqtani bo'g'in sistemasidan dunyo sistemasiga va teskarisiga o'tkazish» hamda «O'q va burchakdan kvaternion
yasab, u bilan vektorni burish» bandlarini tekshiradi.

Nega kerak: koordinatalarni sistemalar orasida o'tkazish qo'lni boshqarishning har bir masalasida kerak. Uni o'zingiz
yozib, MuJoCo bilan solishtirsangiz, 4-darsda xato bu yerda emasligini bilasiz. ≈ 90 daqiqa oladi.

Ikki natijani topshiring:

1. Yozilgan funksiyalar bilan `lessons/02-math/assignment.py` fayli. Yechimda `mujoco.mju_*` va SciPy dan foydalanish
   mumkin emas: hisobni o'zingiz yozishingiz kerak. NumPy va `data` dan ma'lumot o'qish mumkin.
2. Yettita son javobdan iborat jadval, o'nli kasrdan keyin uch xona, birliklar metrda.

Topshirishdan oldin funksiyalarni tekshiring: `python tools/grade.py 2 lessons/02-math/assignment.py`. Test matndagi
misollar bilan cheklanmaydi: unda boshqa bo'g'in va boshqa burchaklar bor.

Javoblarni o'z funksiyalaringizni chaqirib oling:

| № | Savol | Javob |
|---|---|---|
| 1 | `y` o'qi atrofida 90° ga burilish kvaternioni | 4 ta son `(w, x, y, z)` |
| 2 | Bu burilish `(1, 0, 0)` vektorni qayerga o'tkazadi | 3 ta son |
| 3 | Boshi `(1, 2, 3)` da bo'lgan va `z` atrofida 90° ga burilgan sistemadagi `(1, 0, 0)` nuqtaning dunyo koordinatalari | 3 ta son |
| 4 | «Tik turibdi» holatida `right_knee_joint` = 1,2 rad bo'lsa, `right_ankle_pitch_link` ning dunyo koordinatalari | 3 ta son |
| 5 | «Tik turibdi» holatida `left_wrist_yaw_link` va `right_wrist_yaw_link` boshlari orasidagi masofa, m | 1 ta son |
| 6 | `left_elbow_joint` = 1 rad bo'lganda `left_wrist_yaw_link` boshining `pelvis` sistemasidagi koordinatalari | 3 ta son |
| 7 | `left_elbow_joint` = 1 rad bo'lganda `left_wrist_yaw_link` sistemasidagi `(0,1; 0; 0)` nuqtaning `pelvis` sistemasidagi koordinatalari | 3 ta son |

«Tik turibdi» holati — modelning 0-kalit kadri (`mujoco.mj_resetDataKeyframe(model, data, 0)`). Burchakni
`data.qpos[model.jnt_qposadr[bo'g'im_id]]` ga yozib bering, so'ng `mujoco.mj_forward` chaqiring.

Baholash mezonlari (topshiriq [baholash](../grading.md) bo'yicha 8 ball turadi):

| Nimani tekshiramiz | To'liq ball | Qisman ball |
|---|---|---|
| `assignment.py` dagi funksiyalar | 4: `python tools/grade.py 2 …` barcha 5 ta tekshiruvdan o'tadi | 2: faqat sof matematika tekshiruvlari (kvaternion, burish, nuqtani o'tkazish) o'tadi, G1 modeli bilan ishlaydigan funksiyalar o'tmaydi; 0: test ishga tushmaydi |
| 1–3-javoblar (sof matematika) | 2: uchalasi ham 0,001 aniqlikda to'g'ri | 1: uchtadan ikkitasi to'g'ri |
| 4–7-javoblar (G1 modeli) | 2: to'rttasi ham 0,001 aniqlikda to'g'ri | 1: to'rttadan uchtasi to'g'ri yoki to'rttasi ham to'g'ri, lekin boshqa sistemada (lokal o'rniga dunyo) |

Javoblari bilan yechim namunasi o'qituvchida turadi va tekshirishdan oldin talabalarga ko'rsatilmaydi.

??? note "Maslahat: 2-javob siz kutganday emas"

    Kvaternion tartibini tekshiring. MuJoCo da `w` birinchi turadi. `y` atrofida 90° uchun `(0,7071; 0; 0,7071; 0)`
    chiqishi kerak, `x` o'qi esa `-z` ga o'tadi.

??? note "Maslahat: 4–7-javoblar burchak o'zgarganda o'zgarmayapti"

    Siz `data.qpos` ga yozgandan keyin `mujoco.mj_forward` ni chaqirmadingiz yoki burchakni `jnt_qposadr` bo'yicha
    emas, boshqa manzilga yozdingiz: G1 da bo'g'im indeksi va uning `qpos` dagi burchak indeksi har xil, chunki `qpos`
    da birinchi bo'lib erkin tananing 7 ta soni turadi.

??? note "Maslahat: lokal sistemaga o'tkazish g'alati sonlar beryapti"

    Dunyodan bo'g'inga o'tish uchun avval bo'g'in joylashuvini ayirishadi, keyin **teskari** burilish bilan burishadi.
    Kvaternion uchun teskari burilish — `(w, −x, −y, −z)`.

## O'zingizni tekshiring

1. `(0,7071; 0; 0; 0,7071)` kvaternioni qanday burilish?

    ??? note "Javob"

        `(0, 0, 1)` o'q, ya'ni `z` atrofida `2·arccos(0,7071) = 90°` burilish. Tartib `(w, x, y, z)`: `w` birinchi.

2. Tos `(0, 0, 0,79)` da turibdi va burilmagan. Tos sistemasidagi `(0,1; 0; 0)` nuqtaning dunyo koordinatalari qanday?

    ??? note "Javob"

        `(0,1; 0; 0,79)`. Burilish yo'q (`R` birlik matritsa), shuning uchun tos joylashuvini qo'shish yetarli.

3. Siz `(0, 1, 0)` vektorni avval `z` atrofida 90° ga, keyin `x` atrofida 90° ga burdingiz. Nima chiqdi va burilishlar
   o'rni almashsa, natija o'zgaradimi?

    ??? note "Javob"

        Birinchi burilishdan keyin `(-1, 0, 0)`, ikkinchisidan keyin ham `(-1, 0, 0)` qoladi. Avval `x`, keyin `z` atrofida
        burilsa, `(0, 0, 1)` chiqadi. Natija o'zgardi: fazodagi burilishlar o'rin almashtirilmaydi.

4. Siz `data.qpos` ga tirsakning yangi burchagini yozdingiz, lekin panjaning `data.xpos` i o'zgarmadi. Nima unutildi?

    ??? note "Javob"

        `mujoco.mj_forward(model, data)` chaqiruvi. Bo'g'inlar joylashuvi faqat u (yoki simulyatsiya qadami) bilan qayta hisoblanadi.

5. Kvaternion uzunligi 1 bo'lishini nega kuzatish kerak va buni qanday tekshirish mumkin?

    ??? note "Javob"

        Burilish formulalari faqat birlik kvaternion uchun to'g'ri: aks holda vektor yana cho'ziladi. Tekshirish:
        `np.linalg.norm(q)` yaxlitlash xatolari aniqligida 1 ga teng bo'lishi kerak.

6. `R` burilish matritsasiga teskari matritsa nimaga teng?

    ??? note "Javob"

        Transponirlangan `R.T` ga. Shuning uchun dunyodan bo'g'in sistemasiga `R.T @ (nuqta − joylashuv)` deb o'tish mumkin.

## Xulosa

- Siz dunyo koordinatalar sistemasini bo'g'in sistemasidan ajratasiz va `data` da bo'g'inning joylashuvi hamda yo'nalishi qayerda turishini bilasiz.
- Siz nuqtani `p + R @ v` va `R.T @ (w − p)` formulalari bilan bo'g'in sistemasidan dunyo sistemasiga va teskarisiga o'tkazasiz.
- Siz o'q va burchakdan `(w, x, y, z)` kvaternionini yig'asiz va uning burchagi hamda o'qini o'qiysiz.
- Siz burilishlar tartibi muhimligini va MuJoCo burchaklari radianlarda o'lchanishini bilasiz.
- Siz o'z formulalaringizni G1 modelida `tools/grade.py` testi bilan tekshirdingiz.

Hammasi qanday o'tganini [fikr-mulohaza shakli](../feedback.md) orqali yozib qoldiring.

## Qo'shimcha

- [MuJoCo hujjatlari: hisoblashlar, koordinatalar sistemalari va kvaternionlar](https://mujoco.readthedocs.io/en/stable/computation/index.html)
- [MuJoCo API ma'lumotnomasi: `mju_*` funksiyalari](https://mujoco.readthedocs.io/en/stable/APIreference/APIfunctions.html)

Hammasi qanday o'tganini [dars haqida fikr](../feedback.md) orqali yozib qoldiring: ayniqsa qayerda tiqilib qolganingiz muhim.
