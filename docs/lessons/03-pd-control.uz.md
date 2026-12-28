# 3-dars: bo'g'imlarni boshqarish va PD-regulyator

## Bu sizga nima uchun kerak

Siz robot qo'liga 60° ga ko'tarilishni buyurib, qo'yib yubordingiz. Qo'l kerakli burchakka keldi, o'tib ketdi, orqaga
chayqaldi va yana bir soniya qaltiradi. Boshqa safar u umuman yetib bormadi: o'z og'irligiga qarshi kuch yetmadi.
Regulyatorsiz boshqaruv shunday ko'rinadi. Gumanoidning har qanday harakati, qo'l silkitishdan qadam tashlashgacha,
bitta savolga keladi: bo'g'imga hozir qanday moment berish kerakki, u kerakli burchakka tez va chayqalmasdan yetib
borsin.

Bu darsda shu savolga javob beradigan regulyatorni o'zingiz yozasiz, uning koeffitsiyentlari nima qilishini
grafiklarda ko'rasiz va G1 ni berilgan holatga qo'yasiz. Kursda keyin (4–6-darslar) qo'llar va tanani harakatlantirasiz,
ularning ostida esa doim shunday regulyator ishlab turadi.

## Nimalarni o'rganasiz

- PD-regulyator yozish: burchak, tezlik va maqsad bo'yicha moment qaytaradigan funksiya.
- `kp` va `kd` koeffitsiyentlari nima qilishini tushuntirish.
- Burchak grafigi bo'yicha uch rejimni solishtirish: juda sust, tebranuvchi va yaxshi sozlangan regulyator.
- `kp` va `kd` ni shunday tanlashki, bo'g'im maqsadga 0,05 rad dan kam xato bilan chiqsin.
- Tana mahkamlangan holda G1 ni berilgan holatga qo'yadigan funksiya yozish.
- Og'irlik kuchi ta'sirida burchakda qoladigan xato sababini topish.

## Vaqt

| Qism | Vaqt |
|---|---|
| Material | ≈ 40 daq |
| Amaliyot | ≈ 120 daq |
| Topshiriq | ≈ 120 daq |
| O'zingizni tekshiring | ≈ 20 daq |
| Jami | ≈ 5 soat |

Bu [kurs dasturidagi](../syllabus.md) baho bilan mos keladi. Haqiqiy vaqtni sinov guruhidan keyin aniqlaymiz.

## Bo'g'im momentni qanday oladi

Avval misol. Siz prujinali yopgichli eshikni ushlab turibsiz. Eshik 90° ochiq bo'lib, 0° kerak bo'lsa, yopgich uni
10° ochiq holatdagidan kuchliroq bosadi. Regulyatorning **proporsional** qismi shunday ishlaydi. Lekin ostonaga tez
uchib borayotgan eshik gursillab yopiladi. Yaxshi yopgich eshikni qanchalik tez harakatlansa, shunchalik kuchli
tormozlaydi. Bu **differensial** qism.

Endi aniqroq. **Moment** (nyuton-metr, N·m) — bo'g'im o'qi atrofidagi «burash kuchi». **Burchak** `q` radianlarda (rad)
o'lchanadi: 1 rad ≈ 57°, π rad = 180°. **Tezlik** `dq` — burchak tezligi, rad/s. **Maqsad** `q_target` — yetib borish
kerak bo'lgan burchak.

PD-regulyator (P — proporsional, D — differensial) `τ` momentni quyidagicha hisoblaydi:

```
τ = kp · (q_target − q) + kd · (dq_target − dq)
```

- `kp` regulyator maqsad tomon qanchalik kuchli tortishini belgilaydi. Birligi: N·m/rad.
- `kd` tormozlashni belgilaydi. Birligi: N·m·s/rad. Maqsad joyida tursa, `dq_target = 0` va ikkinchi qavs `−kd · dq`
  ga aylanadi: bo'g'im qanchalik tez harakatlansa, shunchalik kuchli tormozlanadi.

Turli qiymatlarda nima bo'lishini amaliyotda grafiklarda ko'rasiz. Oldindan, oddiy qilib aytganda:

| Sozlama | Grafikda nima ko'rinadi |
|---|---|
| `kp` kichik | Bo'g'im maqsad tomon sekin sudraladi va yetib bormasligi mumkin |
| `kp` katta, `kd = 0` | Bo'g'im maqsaddan o'tib ketadi va chayqaladi |
| `kp` katta, `kd` me'yorida | Maqsadga tez va silliq yetib keladi |
| `kd` juda katta | Bo'g'im «botqoqqa botadi» va maqsad tomon uzoq boradi |

!!! note "Nega burchak maqsadga butunlay yetmaydi"

    Og'irlik kuchi bo'g'inlarni pastga tortadi. Regulyator faqat xato bo'lganda moment hosil qiladi, shuning uchun
    tinch holatda `q_target − q` ning kichik xatosi qoladi, shu xatoda regulyator momenti og'irlikni muvozanatlaydi.
    `kp` qanchalik katta bo'lsa, bu qoldiq xato shunchalik kichik.

## G1 momentni qanday qabul qiladi

MuJoCo Menagerie dagi G1 modelida har bir bo'g'imning o'z pozitsion turdagi yuritmasi bor: unda allaqachon o'rnatilgan
PD-regulyator bor (kuchaytirish 500 N·m/rad). Biz o'zimizniki yozmoqchimiz, shuning uchun bu darsda o'rnatilgan
regulyator o'chirilgan. Buni `g1course.control` paketidagi tayyor `torque_mode(model)` funksiyasi qiladi: u
yuritmalar kuchaytirishini nolga tushiradi, to'qnashuvlarni o'chiradi (robot osma ustida «osilib» turadi va oyoqlari
polga tiralmaydi) va tanani joyida turishi uchun juda og'ir qiladi. Momentni o'zingiz `data.qfrc_applied` orqali
berasiz: bu MuJoCo keyingi qadamda bo'g'imlarga qo'shadigan kuchlar va momentlar massivi. U bo'g'imning erkinlik
darajasi manzili (`dofadr`) bilan indekslanadi, uni `qpos` dagi burchak manzili bilan adashtirmang.

Boshqa tayyor yordamchilar:

- `hinge_joints(model)` `{bo'g'im nomi: (data.qpos dagi manzil, data.qvel dagi manzil, moment chegarasi)}` lug'atini qaytaradi. Moment chegarasi bo'g'im yuritmasidan olinadi (yelkada 25 N·m, tizzada 139 N·m).
- `step_with_pinned_base(model, data, base)` simulyatsiyaning bir qadamini bajaradi va tanani `base` holatiga qaytaradi.

Bu modelda G1 ning 29 ta sharnirli bo'g'imi (har biri uchun `qpos` da burchak va `qvel` da tezlik) va tananing bitta erkin
birikmasi bor. Simulyatsiya qadami — 0,002 s.

!!! warning "Juda katta kd simulyatsiyani buzadi"

    Yengil bo'g'imlarning (bilaklar) inersiyasi kichik. Agar `kd · 0,002 s` bo'g'im inersiyasining ikkilanganidan katta
    bo'lsa, hisob uzoqlashib ketadi: burchaklar `nan` bo'ladi, robot «portlaydi». Unda `kd` ni kamaytiring. Dars
    testlarida `kp = 200`, `kd = 8` ishlatiladi: G1 ning barcha bo'g'imlarida bu barqaror.

## Amaliyot

≈ 120 daqiqa oladi. Daftar: `lessons/03-pd-control/practice.ipynb`. 0-darsdagi G1 modeli kerak.

!!! warning "Repozitoriy ildizidan va `.venv` muhitida ishga tushiring"

    Daftar va testlar modelni 0-darsdagi yo'l bo'yicha oladi. Agar `third_party/mujoco_menagerie` bo'lmasa, `python lessons/00-setup/fetch_model.py` ni bajaring.

1. Daftarni oching: `jupyter notebook lessons/03-pd-control/practice.ipynb`.
   Nima chiqishi kerak: brauzerda «Занятие 3. PD-регулятор…» daftari ochildi.
2. 1–3-kataklarni tartib bilan ishga tushiring (Shift+Enter): importlar, `pd_control` funksiyasi, `simulate` funksiyasi.
   Nima chiqishi kerak: kataklar xatosiz bajarildi, `SHOW_VIEWER = False`, oyna ochilmaydi.
3. «при разных коэффициентах» grafikli katakni ishga tushiring.
   Nima chiqishi kerak: to'rtta egri chiziq va 1,0 rad maqsadning punktir chizig'i bor grafik. «хороший» egri chiziq maqsadga otilishsiz tez chiqadi, «нет D» maqsaddan 0,5 rad ga o'tib ketadi va chayqaladi, «слабый P» yetib bormaydi.
4. Sonlar katagini ishga tushiring.
   Nima chiqishi kerak: «yaxshi» regulyator uchun maqsaddan oshib ketish 0,02 rad dan kam, ±0,05 rad yo'lagiga kirish vaqti taxminan 0,2 s.
5. «Свои коэффициенты» katagida `my_kp` va `my_kd` ni shunday tanlangki, oxirgi xato 0,05 rad dan kam, oshib ketish esa 0,1 rad dan kam bo'lsin.
   Nima chiqishi kerak: sezilarli chayqalishsiz grafik va moduli 0,05 dan kichik son bilan `ошибка в конце, рад:` qatori.
6. Birinchi katakda bo'g'imni o'zgartiring: `JOINT = "left_shoulder_pitch_joint"`, `TARGET = -1.0` va 1, 3 va 4-kataklarni qayta ishga tushiring (grafiklar va sonlar).
   Nima chiqishi kerak: boshqa bo'g'imning grafiklari; «слабый P» egri chizig'ida qo'l og'irligi tufayli sezilarli xato qoladi.
7. Xohlasangiz: `SHOW_VIEWER = True` qiling va oxirgi katakni ishga tushiring.
   Nima chiqishi kerak: G1 bor oyna, chap tirsak bukiladi. macOS da `python` o'rniga `mjpython` orqali ishga tushiring.

## Topshiriq: G1 ni holatga qo'yish

«PD-regulyator yozish…» va «Tana mahkamlangan holda G1 ni berilgan holatga qo'yadigan funksiya yozish» bandlarini
tekshiradi. ≈ 120 daqiqa oladi.

Nega kerak: robotning barcha harakatlariga holat shunday beriladi. Yozadigan funksiyangiz 5 va 6-darslarda kerak bo'ladi.

Shablon fayli: `lessons/03-pd-control/assignment.py`. Unda ikkita funksiyani to'ldiring.

1. `pd_control(q, dq, q_target, kp, kd, dq_target=0.0)` PD-regulyator formulasi bo'yicha moment qaytaradi.
2. `hold_pose(model, data, pose, kp, kd, duration)` robotni `pose` holatiga qo'yadi (`{bo'g'im nomi: rad da burchak}` lug'ati) va uni `duration` simulyatsiya soniyasi davomida ushlab turadi. `pose` da yo'q bo'g'imlar joyida qoladi. Tana mahkamlangan. Bo'g'im nomlarini modeldan oling (1-dars): masalan, `left_elbow_joint`.

O'z-o'zini tekshirish uchun misol: `pose = {"left_elbow_joint": 1.0, "right_shoulder_pitch_joint": -0.8}`, `kp = 200`, `kd = 8`, `duration = 3`.

Yechimni o'z buyrug'ingiz bilan tekshiring: `python tools/grade.py 3 lessons/03-pd-control/assignment.py`. Test faqat misolni emas tekshiradi: unda boshqa bo'g'imlar va burchaklar bor, masalan tizza, bel va bilak. Misolga moslab yozilgan yechim o'tmaydi.

Topshiring: `assignment.py` faylini va `tools/grade.py` chiqishini to'liq.

Baholash mezonlari (topshiriq [baholash](../grading.md) bo'yicha 12 ball turadi). `tests/lessons/test_lesson03.py` testi tekshiradi: burchak bo'yicha aniqlik 0,1 rad, oxirgi tezlik 0,1 rad/s dan kam, simulyatsiya vaqti 3 s.

| Nimani tekshiramiz | To'liq ball | Qisman ball |
|---|---|---|
| `pd_control`: formula, maqsad tezligi, maqsadda nol (`test_pd_control_*` testlari) | 3: ikkala test o'tadi | 1: faqat «maqsadda nol» testi o'tadi |
| `hold_pose` bo'g'imlarni maqsadga keltiradi (`test_hold_pose_reaches_target` da 3 holat) | 6: har holat uchun 2 dan, burchak aniqlikda va bo'g'im to'xtagan | Har holat uchun 1: burchak aniqlikda, lekin bo'g'im hali harakatlanyapti |
| Qolgan bo'g'imlar turibdi, tana mahkamlangan (`test_other_joints_stay_and_base_is_pinned`) | 2: o'tadi | 0 |
| Noma'lum bo'g'im nomi xato bilan xabar qilinadi (`test_unknown_joint_is_reported`) | 1: o'tadi | 0 |

??? note "Maslahat: test `NotImplementedError` bilan yiqilyapti"

    Siz `raise NotImplementedError(...)` ni o'z kodingiz bilan almashtirmadingiz. `pd_control` dan boshlang: bu bitta qator.

??? note "Maslahat: burchaklar `nan` bo'ldi yoki robot «portladi»"

    `kd` juda katta yoki moment yuritma chegarasi bo'yicha qirqilmagan. `kp = 200`, `kd = 8` oling va momentni `hinge_joints` dagi chegara bo'yicha `numpy.clip` funksiyasi bilan qirqing.

??? note "Maslahat: burchak maqsadga 0,1 rad va undan ko'proq yetmayapti"

    Siz o'rnatilgan yuritmalarni o'chirishni unutdingiz: `hold_pose` boshida `torque_mode(model)` ni chaqiring. Ishorani ham tekshiring: moment `kp * (maqsad − burchak)` bo'lishi kerak, teskarisi emas.

## O'zingizni tekshiring

1. `dq_target = 0` bo'lganda `kd · (dq_target − dq)` qo'shiluvchisi nima qiladi?

    ??? note "Javob"

        U tezlikka qarshi moment hosil qiladi: bo'g'im qanchalik tez harakatlansa, shunchalik kuchli tormozlanadi. Shuning uchun chayqalish so'nadi.

2. Siz `kp` ni ikki barobar oshirdingiz, `kd` ni avvalgidek qoldirdingiz. Grafikda eng ehtimol nimani ko'rasiz?

    ??? note "Javob"

        Bo'g'im maqsadga tezroq keladi, lekin undan kuchliroq o'tib ketadi va uzoqroq chayqaladi: tormozlash nisbatan kamaydi.

3. Regulyator yaxshi sozlangan bo'lsa ham, bo'g'im burchagi maqsaddan 0,04 rad pastda to'xtaydi. Sababi nima va xatoni qanday kamaytirish mumkin?

    ??? note "Javob"

        Og'irlik kuchi bo'g'inni pastga tortadi, regulyator esa uni faqat noldan farqli xatoda momenti bilan muvozanatlaydi. Xatoni kattaroq `kp` kamaytiradi (barqarorlik uchun `kd` ni ham oshiring).

4. Nega `hold_pose` kerakli burchaklarni shunchaki `data.qpos` ga yozmasdan, `mujoco.mj_step` ni chaqirishi kerak?

    ??? note "Javob"

        `qpos` ga yozish — boshqaruv emas, teleportatsiya: u momentdan foydalanmaydi va holatga erishish mumkinmi-yo'qmi ko'rsatmaydi. Test simulyatsiya `duration` soniya o'tganini tekshiradi.

5. Nega `hold_pose` da moment yuritma chegarasi bo'yicha qirqiladi?

    ??? note "Javob"

        Haqiqiy yuritmaning maksimal momenti bor (G1 yelkasida 25 N·m). Qirqmasak, regulyator temir bera oladigandan ko'proq «va'da qilgan» bo'lardi va grafik haqiqatga to'g'ri kelmaydigan darajada yaxshi chiqardi.

## Xulosa

- Siz PD-regulyator yozasiz: moment `kp · burchak xatosi + kd · tezlik xatosi` ga teng.
- Siz `kp` maqsad tomon tortishini, `kd` esa chayqalishni so'ndirishini tushuntirasiz va grafikda otilish hamda «yopishqoqlik» ni topasiz.
- Siz koeffitsiyentlarni shunday tanlaysizki, xato 0,05 rad dan kam bo'ladi.
- Siz G1 ni tana mahkamlangan holda holatga qo'yasiz va yechimni avtotekshiruv bilan tekshirasiz.
- Siz og'irlik ta'sirida nega burchak xatosi qolishini bilasiz.

Hammasi qanday o'tganini [fikr-mulohaza shakli](../feedback.md) orqali yozib qoldiring: ayniqsa qayerda tiqilib qolganingiz muhim.
