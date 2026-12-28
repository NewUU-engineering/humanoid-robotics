# 4-dars: qo'lning to'g'ri va teskari kinematikasi

## Bu sizga nima uchun kerak

Robot stakanni olishi kerak. Stakan kamera biladigan nuqtada turibdi: oldinda 30 sm, chapda 20 sm, poldan 1 m
balandlikda. Robotni esa faqat bo'g'imlar burchaklari bilan boshqarish mumkin: yelka, yana yelka, yana yelka, tirsak.
Panja aynan shu nuqtada bo'lishi uchun qanday burchaklar qo'yish kerak? Tavakkaliga sinab ko'rish befoyda: G1 qo'lida
to'rtta asosiy bo'g'im va minglab burchaklar kombinatsiyasi bor.

Bu darsda masalani ikki tomonga yechasiz. Avval berilgan burchaklarda panja qayerda bo'lishini hisoblaysiz
(**to'g'ri kinematika**). Keyin teskarisi: panja berilgan nuqtada bo'ladigan burchaklarni topasiz (**teskari
kinematika**). 3-darsdagi holatlarni endi burchaklar bilan emas, yetib borish kerak bo'lgan nuqta bilan berish mumkin.

## Nimalarni o'rganasiz

- G1 panjasining joylashuvini bo'g'imlar zanjiri bo'yicha hisoblash va natijani MuJoCo ma'lumotlari bilan solishtirish.
- Yakobiyan nimani ko'rsatishini va u `mj_jacBody` da qayerdan kelishini tushuntirish.
- Sonli teskari kinematika iteratsiyasini yozish: xato, yakobiyan bo'yicha qadam, bo'g'imlar diapazonlari bo'yicha qirqish.
- Panjani berilgan nuqtaga 1 sm aniqlikda olib borish va natijani avtotekshiruv bilan tekshirish.
- Oxirgi masofa bo'yicha nuqtaga yetib bo'lmasligini aniqlash va sababini tushuntirish.

## Vaqt

| Qism | Vaqt |
|---|---|
| Material | ≈ 45 daq |
| Amaliyot | ≈ 100 daq |
| Topshiriq | ≈ 120 daq |
| O'zingizni tekshiring | ≈ 20 daq |
| Jami | ≈ 5 soat |

Bu [kurs dasturidagi](../syllabus.md) baho bilan mos keladi. Haqiqiy vaqtni sinov guruhidan keyin aniqlaymiz.

## Panja qayerda: to'g'ri kinematika

Misoldan boshlaymiz. Siz qo'lingizni oldinga cho'zdingiz. Yelka tanadan 0,1 m yonda, bilak undan ham uzoqda. Agar
yelkani 30° ga ko'tarsangiz, butun qo'l panja bilan birga yelka bo'g'imi atrofida buriladi. Panja joylashuvi zanjir
bilan aniqlanadi: har bir bo'g'in oldingisiga nisbatan joylashgan, ular orasidagi bo'g'im esa keyingi bo'g'inni buradi.

**Bo'g'in** (MuJoCo da `body`) — robotning qattiq qismi. **Bo'g'in joylashuvi** — dunyo koordinatalar sistemasidagi
`p` nuqta va `R` burilish (3×3 matritsa, 2-dars). Bo'g'in ota-bo'g'inga `body_pos` nuqtada `body_quat` burilish bilan
mahkamlangan, `jnt_axis` o'qi atrofidagi bo'g'im esa `q` burchakka burilish qo'shadi. Panja joylashuvini olish uchun
tanadan panjagacha boramiz va har bir bo'g'inda uchta amal bajaramiz:

```
p = p + R · body_pos          # сместились к началу звена
R = R · R(body_quat)          # повернулись вместе со звеном
R = R · R(ось, q)             # повернул сам сустав
```

Bu to'g'ri kinematikaning o'zi. Bu darsda «panja» deganda `left_wrist_yaw_link` (yoki `right_wrist_yaw_link`)
bo'g'ini koordinatalar sistemasining boshini tushunamiz: bilak sohasidagi nuqta. `scene.xml` sahnasidagi G1 modelida panja
uchun alohida nuqta yo'q, bo'g'in joylashuvini esa MuJoCo o'zi hisoblaydi: `mujoco.mj_forward(model, data)` dan keyingi
`data.xpos` massivi. Amaliyotda o'z hisobingizni `data.xpos` bilan solishtirasiz: ular 10⁻¹⁶ m aniqlikda mos keladi.

G1 qo'lida yetti bo'g'im bor: `shoulder_pitch`, `shoulder_roll`, `shoulder_yaw`, `elbow`, `wrist_roll`, `wrist_pitch`
va `wrist_yaw`, `left_` yoki `right_` prefiksi va `_joint` suffiksi bilan. Burchak diapazonlarini modeldan oling:
masalan, `model.joint("left_elbow_joint").range`.

## Yakobiyan: burchak panjani qanday siljitadi

Misol: tirsakni 0,01 rad ga burdik. Panja taxminan 0,184 m · 0,01 = 1,8 mm ga siljidi. Turli bo'g'imlarda koeffitsiyent
har xil va u holatga bog'liq. **Yakobiyan** `J` — shu koeffitsiyentlar jadvali: satrlar panjaning x, y, z o'qlariga,
ustunlar bo'g'imlarga mos keladi. Burchaklarning kichik o'zgarishlari `Δq` uchun panja siljishi quyidagiga teng:

```
Δp ≈ J · Δq
```

MuJoCo yakobiyanni `mujoco.mj_jacBody(model, data, jacp, jacr, body_id)` funksiyasi bilan hisoblaydi. O'lchami
(3, `model.nv`) bo'lgan `jacp` massiviga joylashuv yakobiyani tushadi. Ustunlar `model.jnt_dofadr` **erkinlik darajalari
manzillari** bilan raqamlanadi (3-darsdagi `qfrc_applied` kabi), `qpos` dagi manzillar bilan emas. Kerakli ustunlarni
shunday tanlaymiz: `jacp[:, qo'l_bo'g'imlari_dofadr]`.

## Iteratsiyalar bilan teskari kinematika

Endi teskarisi. Kerakli nuqta `target`, panja hozir `p` da. **Xato** `e = target − p`. Agar `Δp = J · Δq` aniq bajarilganida,
`J · Δq = e` ni yechish kerak bo'lardi. Lekin `J` — 3×4 yoki 3×7 matritsa, kvadrat emas. **So'nuvchi eng kichik
kvadratlar** qadamini olamiz:

```
Δq = Jᵀ · (J · Jᵀ + λ² · I)⁻¹ · e
```

Bu yerda `λ` (so'ndirish, 0,05 oling) qo'l «cho'zilgan» va ba'zi yo'nalishlar yetib bo'lmaydigan maxsus holatlar yonida
qadam ulkan bo'lib ketishiga yo'l qo'ymaydi. Yakobiyan faqat kichik qadamlar uchun to'g'ri bo'lgani uchun, takrorlaymiz:

1. `mj_forward`, `e` xatoni hisoblash. Agar `|e|` `tol` aniqlikdan kichik bo'lsa, to'xtash.
2. `J` va `Δq` qadamni hisoblash. Qadamning har bir komponentini 0,3 rad bilan chegaralash.
3. `Δq` ni burchaklarga qo'shish va burchaklarni `model.jnt_range` bo'g'imlar diapazonlari bo'yicha **qirqish** (`np.clip`).
4. 1-qadamga qaytish, ko'pi bilan `max_iter` marta.

!!! note "Nega aniq formula yo'q"

    Teskari kinematikaning yagona javobi yo'q: to'rtta bo'g'imli qo'l va fazodagi nuqta (3 ta son) uchun yechimlar
    cheksiz ko'p, ba'zi nuqtalar uchun esa umuman yo'q. Sonli usul boshlang'ich holat yaqinidagi yechimlardan birini topadi.

Agar nuqtaga yetib bo'lmasa (cho'zilgan qo'ldan uzoqda), usul halol ravishda bo'g'imlar chegaralariga tiraladi va oxirgi
masofa katta qoladi. Yetib bo'lmaslik belgisi shu: «panjani olib bordik» yechimini kod tugagani bo'yicha emas, masofa
bo'yicha tekshirish kerak.

## Amaliyot

≈ 100 daqiqa oladi. Daftar: `lessons/04-kinematics/practice.ipynb`. 0-darsdagi G1 modeli kerak.

!!! warning "Repozitoriy ildizidan va `.venv` muhitida ishga tushiring"

    Daftar va testlar modelni 0-darsdagi yo'l bo'yicha oladi. Agar `third_party/mujoco_menagerie` bo'lmasa, `python lessons/00-setup/fetch_model.py` ni bajaring.

1. Daftarni oching: `jupyter notebook lessons/04-kinematics/practice.ipynb`.
   Nima chiqishi kerak: brauzerda «Занятие 4…» daftari ochildi.
2. Dastlabki ikkita katakni ishga tushiring (Shift+Enter): importlar va `hand_by_hand` funksiyasi.
   Nima chiqishi kerak: `суставов в руке: 7 | звено-кисть: left_wrist_yaw_link` chop etildi, oyna ochilmaydi (`SHOW_VIEWER = False`).
3. «Сравнение с MuJoCo» katagini ishga tushiring.
   Nima chiqishi kerak: beshta holatdan iborat jadval, har birida «вручную» va «MuJoCo» mos keladi, farq 10⁻¹⁰ m dan kam, xuddi shunday son bilan «наибольшее расхождение» qatori.
4. Yakobiyanli katakni ishga tushiring.
   Nima chiqishi kerak: to'rtta bo'g'im uchun MuJoCo yakobiyan ustuni va sonli baho mos keladi (masalan, tirsakda `[-0.01 0. -0.184]`).
5. Teskari kinematika va grafik kataklarini ishga tushiring.
   Nima chiqishi kerak: `итераций: 4`, oxirgi masofa taxminan 0,004 m (0,005 m aniqlikdan kam), tushuvchi egri chiziq grafigi aniqlik punktiridan pastda.
6. «Свои точки» katagini ishga tushiring, so'ng ro'yxatga `[0.3, 0.1, 1.0]` nuqtasini qo'shing va yana ishga tushiring.
   Nima chiqishi kerak: dastlabki ikki nuqta uchun oxirgi masofa 0,005 m dan kam; `[1.0, 0.2, 1.05]` uchun — 500 iteratsiya va masofa taxminan 0,63 m: nuqtaga yetib bo'lmaydi. O'z nuqtangiz uchun xulosani o'zingiz chiqaring: unga erishildimi va buni qaysi son bo'yicha aniqladingiz.
7. Xohlasangiz: `SHOW_VIEWER = True` qiling va oxirgi katakni ishga tushiring.
   Nima chiqishi kerak: G1 bor oyna, chap qo'l nuqtaga cho'zilgan. macOS da `python` o'rniga `mjpython` orqali ishga tushiring.

## Topshiriq: panjani nuqtaga olib borish

«Sonli teskari kinematika iteratsiyasini yozish…» va «Panjani berilgan nuqtaga 1 sm aniqlikda olib borish…» bandlarini
tekshiradi. ≈ 120 daqiqa oladi.

Nega kerak: robotga qaysi burchaklarni qo'yishni emas, qayerga yetib borishni shunday aytishadi. Funksiya 5 va 6-darslarda hamda yakuniy loyihada kerak bo'ladi.

Shablon fayli: `lessons/04-kinematics/assignment.py`. Unda ikkita funksiyani to'ldiring.

1. `hand_position(model, data, body)` `mj_forward` dan keyin `body` bo'g'inining dunyo sistemasidagi joylashuvini qaytaradi (3 ta sondan iborat massiv, m).
2. `solve_ik(model, data, target, joints, body, tol=0.005, max_iter=500)` `body` bo'g'inini `target` nuqtaga (m) olib boradi, `data.qpos` da faqat `joints` ro'yxatidagi bo'g'imlar burchaklarini o'zgartiradi. Oxirida bo'g'indan nuqtagacha masofani (m) qaytaradi. Burchaklar bo'g'imlar diapazonlarida qoladi. Noma'lum bo'g'im yoki bo'g'in nomi — `KeyError` istisnosi.

O'z-o'zini tekshirish uchun misol: chap qo'l, `joints = ["left_shoulder_pitch_joint", "left_shoulder_roll_joint", "left_shoulder_yaw_joint", "left_elbow_joint"]`, `body = "left_wrist_yaw_link"`, `target = [0.3, 0.2, 1.05]`.

Yechimni o'z buyrug'ingiz bilan tekshiring: `python tools/grade.py 4 lessons/04-kinematics/assignment.py`. Testda boshqa holatlar bor: o'ng qo'l, yetti bo'g'im, boshqa burchaklardan olingan nuqta, yetib bo'lmaydigan nuqta. Misolga moslab yozilgan yechim o'tmaydi.

Topshiring: `assignment.py` faylini va `tools/grade.py` chiqishini to'liq.

Baholash mezonlari (topshiriq [baholash](../grading.md) bo'yicha 12 ball turadi). `tests/lessons/test_lesson04.py` testi tekshiradi: panja joylashuvi aniqligi 0,01 m (1 sm), `tol = 0,005 m`, burchaklar bo'g'imlar diapazonlari ichida.

| Nimani tekshiramiz | To'liq ball | Qisman ball |
|---|---|---|
| `hand_position` burchak o'zgargandan keyin `data.xpos` bilan mos (`test_hand_position_matches_mujoco`) | 2: o'tadi | 0 |
| `solve_ik` panjani erishsa bo'ladigan nuqtaga olib boradi (`test_solve_ik_reaches_reachable_target` da 4 holat, ikkitasi diapazon chegaralarida) | 6: har holat uchun 1,5 dan | 0 |
| Faqat `joints` dagi bo'g'imlar o'zgaradi (`test_other_joints_do_not_move`) | 2: o'tadi | 0 |
| Yetib bo'lmaydigan nuqta katta masofa beradi va burchaklar diapazonlarda (`test_unreachable_target_is_reported_by_distance`) | 1: o'tadi | 0 |
| Noma'lum bo'g'im — `KeyError` (`test_unknown_joint_is_reported`) | 1: o'tadi | 0 |

??? note "Maslahat: test `NotImplementedError` bilan yiqilyapti"

    Siz `raise NotImplementedError(...)` ni o'z kodingiz bilan almashtirmadingiz. `hand_position` dan boshlang: `mj_forward` va `data.xpos` dagi qator kerak.

??? note "Maslahat: panja nuqtadan uzoqlashyapti yoki burchaklar `nan` bo'ldi"

    Xato ishorasini tekshiring: `e = target − p`, teskarisi emas. Agar qadam juda katta bo'lsa, `λ = 0,05` so'ndirishni qo'shing va qadamni 0,3 rad bilan qirqing.

??? note "Maslahat: yakobiyan o'lchami mos kelmayapti yoki noto'g'ri bo'g'imlar harakatlanyapti"

    `jacp` ustunlari `model.jnt_dofadr` manzillari bilan, `data.qpos` dagi burchaklar esa `model.jnt_qposadr` manzillari bilan raqamlanadi. Bu turli massivlar, ularni adashtirmang.

## O'zingizni tekshiring

1. Tirsakka mos keladigan yakobiyan ustuni nimani ko'rsatadi?

    ??? note "Javob"

        Qolgan burchaklar hozirgidek bo'lganda, tirsak burchagi 1 rad ga kichik o'zgarsa, panja (x, y, z bo'yicha) qanday siljishini. Kichik `Δq` uchun siljish `J · Δq` ga teng.

2. Nega teskari kinematika bir qadamda emas, iteratsiyalar bilan yechiladi?

    ??? note "Javob"

        Yakobiyan faqat joriy holat yaqinida to'g'ri: siljishdan keyin qo'l boshqa holatda turadi va koeffitsiyentlar o'zgaradi. Shuning uchun xato aniqlikdan kichik bo'lguncha qadam takrorlanadi.

3. Qadamda nega `λ² · I` qo'shiluvchisi bor?

    ??? note "Javob"

        Maxsus holatlar yonida (masalan, cho'zilgan qo'l) `J · Jᵀ` matritsasi deyarli aynigan bo'ladi va qadam ulkan bo'lib ketadi. So'ndirish uni biroz sekinroq yaqinlashuv evaziga chegaralaydi.

4. `solve_ik` xatosiz tugadi. Panja nuqtada deb hisoblash uchun bu yetarlimi?

    ??? note "Javob"

        Yo'q. Nuqtaga yetib bo'lmasa ham funksiya tugaydi, lekin oxirgi masofa katta bo'ladi. Natijani qaytarilgan masofa (yoki `data.xpos`) bo'yicha tekshirib, aniqlik bilan solishtiriladi.

5. Panja joylashuvini qo'lda hisoblashingiz `data.xpos` dan 0,3 m farq beryapti. Birinchi navbatda nimani tekshirish kerak?

    ??? note "Javob"

        Almashtirishlar tartibini: avval `body_pos` ga siljish, keyin `body_quat` ga burilish, keyin bo'g'im burchagiga burilish. Shuningdek, `data.xpos` o'qishdan oldin `mj_forward` chaqirilganmi.

## Xulosa

- Siz panja joylashuvini bo'g'imlar zanjiri bo'yicha hisoblaysiz va uni MuJoCo bilan solishtirasiz.
- Siz yakobiyan burchaklarning kichik o'zgarishlarini panja siljishi bilan bog'lashini tushuntirasiz.
- Siz sonli teskari kinematikani yozasiz: xato, so'ndirishli yakobiyan bo'yicha qadam, burchaklarni diapazonlar bo'yicha qirqish.
- Siz panjani nuqtaga 1 sm aniqlikda olib borasiz va yechimni avtotekshiruv bilan tekshirasiz.
- Siz yetib bo'lmaydigan nuqtani oxirgi katta masofa bo'yicha ajratasiz.

Hammasi qanday o'tganini [fikr-mulohaza shakli](../feedback.md) orqali yozib qoldiring: ayniqsa qayerda tiqilib qolganingiz muhim.
