# 5-dars: silliq harakatlar va trayektoriyalar

## Bu sizga nima uchun kerak

Siz G1 qo'l silkitishini xohlaysiz. Eng oddiy reja: qo'llarga «ko'tarilgan» holatni berib, kutish. Lekin 3-darsdagi
regulyator burchakning ulkan xatosini ko'radi va darhol maksimal moment beradi. Qo'l sekundiga taxminan 1000° tezlik
bilan yuqoriga otiladi, yuritma moment chegarasiga tiraladi, haqiqiy robot uchun esa bunday siltanish xavfli bo'lishi
mumkin. Odam bunday harakatlanmaydi: qo'l tezlanadi, boradi va yumshoq to'xtaydi.

Bu darsda maqsadning bitta sakrashini trayektoriya, ya'ni vaqt funksiyasi sifatidagi burchak bilan almashtirasiz. Keskin
o'tish, to'g'ri chiziq bo'ylab harakat va silliq egri chiziqni solishtirasiz, qo'lni bir necha holat orqali olib
o'tasiz va simulyatordan video yozasiz. Silliq trayektoriyalarsiz butun tananing birorta harakati ham o'tmaydi.

## Nimalarni o'rganasiz

- Maqsadning keskin o'zgarishi nega siltanish va maksimal moment berishini tushuntirish.
- `smoothstep` silliqlash bilan holatlar ro'yxati bo'yicha `t` vaqtdagi maqsadli holatni hisoblaydigan funksiya yozish.
- Burchaklar, tezliklar va momentlar grafiklari bo'yicha keskin o'tish, chiziqli interpolyatsiya va silliq egri chiziqni solishtirish.
- Tana mahkamlangan holda G1 ni holatlar ketma-ketligi bo'ylab olib o'tadigan funksiya yozish.
- 4 ta va undan ko'p holatdan iborat o'z ketma-ketligingizni yig'ish va uning videosini simulyatordan yozish.
- Grafik bo'yicha harakatdagi siltanishni va kuzatish xatosi sababini topish.

## Vaqt

| Qism | Vaqt |
|---|---|
| Material | ≈ 30 daq |
| Amaliyot | ≈ 90 daq |
| Topshiriq | ≈ 100 daq |
| O'zingizni tekshiring | ≈ 20 daq |
| Jami | ≈ 4 soat |

Bu [kurs dasturidagi](../syllabus.md) baho bilan mos keladi. Haqiqiy vaqtni sinov guruhidan keyin aniqlaymiz.

## Holatdan holatga: trayektoriya

Avval misol. Siz stol bir chetidan ikkinchisiga stakan suv olib borasiz. Stakanni birdaniga to'liq tezlikda tortsangiz,
suv to'kiladi. Agar tezlanib, yurib, yumshoq to'xtasangiz, suv stakanda qoladi. Robotga ham xuddi shu kerak.

**Holat** — bo'g'imlar burchaklari to'plami, masalan `{"right_elbow_joint": 1.2}`. **Trayektoriya** — vaqt funksiyasi
sifatida holat `q_target(t)`. 3-darsdagi regulyator o'zgarmaydi. U shunchaki bitta maqsad o'rniga simulyatsiyaning har
bir qadamida (0,002 s) yangi maqsad oladi.

A holatdan B holatga `T` vaqtda o'tishning uch usuli. `s = t / T` 0 dan 1 gacha o'sadi, maqsad burchagi esa
`A + f(s) · (B − A)` ga teng bo'lsin.

| Usul | `f(s)` | Maqsadga nima bo'ladi |
|---|---|---|
| Keskin | `s = 0` da 0, `s > 0` da 1 | Maqsad birinchi lahzadayoq B ga sakraydi |
| To'g'ri chiziq bo'ylab | `s` | Maqsad tezligi darhol `(B − A) / T` ga teng va oxirida nolga uziladi |
| Silliq (`smoothstep`) | `3s² − 2s³` | Maqsad tezligi noldan o'sadi va nolga keladi |

`smoothstep` da o'tish boshida va oxirida tezlik nolga teng. Bu qo'l na boshlashda, na to'xtashda siltanmasligini
anglatadi. Narxi: o'rtada u to'g'ri chiziqdagidan 1,5 marta tez harakatlanadi, shuning uchun juda qisqa `T` ni tanlash
mumkin emas.

Bir necha holatdan iborat ketma-ketlik o'tishlardan yig'iladi: 0-holat → 1-holat → 2-holat. Har bir o'tish
`segment_time` soniya davom etadi va har bir holatda maqsad bir lahza to'xtaydi. Qo'l silkitish uchun bu yetarli. Holatlarda
ham uzluksiz tezlik kerak bo'lsa, murakkabroq egri chiziqlar (splaynlar) quriladi, bu kursdan tashqarida.

!!! note "Nega burchak maqsaddan orqada qoladi"

    Bo'g'im burchagi maqsadga teng emas: regulyator faqat xato bo'lganda moment hosil qiladi. Maqsad harakatlanayotganda
    kuzatish xatosi qoladi. Harakat qanchalik tez bo'lsa, u shunchalik katta. Shuning uchun uzun `T` li silliq harakat
    aniqroq kuzatiladi.

## G1 trayektoriyaga qanday ergashadi

3-darsdagi butun mexanika qoladi: `torque_mode(model)` o'rnatilgan yuritmalar va to'qnashuvlarni o'chiradi,
`hinge_joints(model)` manzillar va moment chegaralarini qaytaradi, `step_with_pinned_base(model, data, base)` qadam
bajaradi va tanani ushlab turadi. Yangilik faqat shuki, har bir qadamda maqsad `pose_at(data.time, waypoints, segment_time)`
dan olinadi.

Qoqilish oson bo'lgan ikki tafsilot:

- Harakat boshida robot allaqachon birinchi holatda turishi kerak. Biz uning burchaklarini to'g'ridan-to'g'ri
  `data.qpos` ga yozamiz va `mujoco.mj_forward` ni chaqiramiz. Bu boshida bir marta mumkin, chunki keyingi harakat
  halol fizika bilan boradi.
- Holatlarda yo'q bo'g'imlar boshida turgan joyida turadi. Ularni ham o'sha regulyator bilan ushlab turish kerak, aks holda
  ular bo'shashib ketadi.

Har bir qadamni yozish shart emas: har 0,02 s da bitta kadr, ya'ni sekundiga 50 kadr yetarli. Shunday kadrlardan
`g1course.video` GIF-animatsiya yig'adi.

!!! warning "Video uchun OpenGL kerak"

    Kadrlarni yozish `mujoco.Renderer` orqali ketadi. Windows va macOS da u darhol ishlaydi. Ekransiz Linux da
    `MUJOCO_GL=egl` bilan ishga tushiring (drayverdan EGL kutubxonasi kerak, `libegl1` paketi). Yozib bo'lmasa ham, daftar va
    avtotekshiruv baribir ishlaydi: video faqat topshiriqni topshirish uchun kerak.

## Amaliyot

≈ 90 daqiqa oladi. Daftar: `lessons/05-trajectories/practice.ipynb`. 0-darsdagi G1 modeli va 3-dars funksiyalari kerak.

!!! warning "Repozitoriy ildizidan va `.venv` muhitida ishga tushiring"

    Agar `third_party/mujoco_menagerie` bo'lmasa, `python lessons/00-setup/fetch_model.py` ni bajaring.

1. Daftarni oching: `jupyter notebook lessons/05-trajectories/practice.ipynb`.
   Nima chiqishi kerak: brauzerda «Занятие 5. Резкий переход и плавная траектория» daftari ochildi.
2. Dastlabki uchta katakni tartib bilan ishga tushiring (Shift+Enter): importlar, maqsad funksiyalari va `run` funksiyasi.
   Nima chiqishi kerak: kataklar xatosiz bajarildi, `SHOW_VIEWER = False`, `RECORD_VIDEO = False`, oyna ochilmaydi.
3. «Резко, по прямой и плавно» katagini ishga tushiring.
   Nima chiqishi kerak: o'ng tirsak uchun uchta grafik (burchak, tezlik, moment). «резко» egri chizig'i 1,2 rad ga
   deyarli vertikal ketadi, uning momenti 25 N·m chegarada turadi. «по прямой» va «плавно» egri chiziqlari silliq boradi.
4. Sonlar katagini ishga tushiring.
   Nima chiqishi kerak: «резко» da tezlik cho'qqisi taxminan 18 rad/s va kuzatish xatosi 1 rad dan katta; qolgan ikkitasida tezlik
   cho'qqisi 2 rad/s dan kam, moment cho'qqisi taxminan 1,5 N·m va kuzatish xatosi 0,1 rad dan kam.
5. Tezlik grafigida «по прямой» o'tish boshida va oxirida «плавно» dan nimasi bilan farq qilishini toping.
   Nima chiqishi kerak: «по прямой» da tezlik boshida birdaniga o'sadi, «плавно» da noldan o'sadi va oxirida nolga tushadi.
6. «Взмах рукой» katagini ishga tushiring.
   Nima chiqishi kerak: o'ng qo'lning uchta burchagi grafigi. Yaxlit egri chiziqlar punktir maqsadlarga ergashadi va
   1, 2 va 3 s lahzalarda ularga deyarli tegadi.
7. «Своя последовательность» katagini ishga tushiring, so'ng burchaklar yoki `MY_SEGMENT_TIME` ni o'zgartirib, yana ishga tushiring.
   Nima chiqishi kerak: siltanishsiz grafik, «наибольший шаг угла между кадрами» soni esa 0,1 rad dan kam. `MY_SEGMENT_TIME` ni
   0,2 s gacha kamaytiring: kuzatish xatosi o'sadi va egri chiziq holatlardan sezilarli orqada qoladi.
8. Xohlasangiz, `RECORD_VIDEO = True` qiling va oxirgi katakni qayta ishga tushiring, so'ng `my_wave.gif` ni oching.
   Nima chiqishi kerak: repozitoriy ildizida `my_wave.gif` fayli, G1 o'ng qo'lini ko'tarib, bilagini silkitadi.
   Agar buning o'rniga OpenGL xatosi chiqsa, yuqoridagi ogohlantirishga qarang.

## Topshiriq: holatlar ketma-ketligi va video

«Maqsadli holatni hisoblaydigan funksiya yozish…», «G1 ni olib o'tadigan funksiya yozish…» va «O'z ketma-ketligingizni
yig'ish…» bandlarini tekshiradi. ≈ 100 daqiqa oladi.

Nega kerak: robotga imo-ishoralar va holatlar shunday beriladi, video esa natijani sonlar bo'yicha sozlamasdan ko'rsatadi. Topshiriqdagi funksiyalar keyingi darslarda ham kerak bo'ladi.

Shablon fayli: `lessons/05-trajectories/assignment.py`. Uch ishni bajaring.

1. `pose_at(t, waypoints, segment_time)` ni to'ldiring: `t` lahzadagi maqsadli holat. Qo'shni holatlar orasidagi o'tish ichida
   burchaklar tayyor `smoothstep` bo'yicha boradi. Boshlanishdan oldin va oxiridan keyin birinchi va oxirgi holat qaytariladi.
   Asl holatlarni o'zgartirmasdan, yangi lug'at qaytaring.
2. `follow_trajectory(model, data, waypoints, segment_time, kp, kd)` ni to'ldiring: robotni yuqorida tasvirlanganidek
   holatlar bo'ylab olib o'ting. Vaqtlar massivini va 0,02 s qadam bilan `qpos` kadrlari massivini qaytaring. Noma'lum
   bo'g'im nomi xato berishi kerak.
3. `MY_WAYPOINTS` ni to'ldiring: kamida 4 ta holat va 2 ta bo'g'imdan iborat o'z ketma-ketligingiz (cho'kkalash, qo'l bilan imo-ishora,
   engashish — o'zingiz tanlang). `python lessons/05-trajectories/assignment.py` ni ishga tushiring: `my_motion.gif` videosi
   hosil bo'ladi. Ekransiz Linux da `MUJOCO_GL=egl python lessons/05-trajectories/assignment.py`.

Bo'g'im nomlari va ruxsat etilgan burchaklarni modeldan oling (1-dars). O'z-o'zini tekshirish uchun misol: daftardagi o'ng qo'l, `kp = 200`,
`kd = 8`, `segment_time = 1`.

Funksiyalarni o'z buyrug'ingiz bilan tekshiring: `python tools/grade.py 5 lessons/05-trajectories/assignment.py`. Test faqat
misolni emas tekshiradi: unda cho'kkalash va belli chap qo'l harakati bor. Misolga moslab yozilgan yechim o'tmaydi.

Topshiring: `assignment.py` faylini, `tools/grade.py` chiqishini to'liq va `my_motion.gif` faylini.

Baholash mezonlari (topshiriq [baholash](../grading.md) bo'yicha 9 ball turadi). Funksiyalarni
`tests/lessons/test_lesson05.py` testi tekshiradi: holatlarda burchak aniqligi 0,15 rad, kadr uchun burchak qadami 0,1 rad dan kam. Videoni o'qituvchi baholaydi.

| Nimani tekshiramiz | To'liq ball | Qisman ball |
|---|---|---|
| `pose_at`: uchlari, o'tish o'rtasi, `smoothstep`, yangi lug'at (`test_pose_at_*` testlari) | 3: barcha testlar o'tadi | 1: faqat `test_pose_at_nodes_and_clamping` o'tadi |
| `follow_trajectory`: holatlardagi burchaklar, silliqlik, qolgan bo'g'imlar va tana turibdi, noto'g'ri nomda xato | 3: barcha testlar o'tadi | 1: `test_follow_trajectory_reaches_every_pose` ning ikkala holati o'tadi, qolgan testlar o'tmaydi |
| O'z ketma-ketligingiz: kamida 4 holat va 2 bo'g'im, video ochiladi, harakat silliq, yiqilishsiz va siltanishsiz | 3: hammasi bajarilgan | 1: video bor, lekin harakat uzuq-yuluq yoki holatlar 4 tadan kam |

??? note "Maslahat: test `NotImplementedError` bilan yiqilyapti"

    Siz `raise NotImplementedError(...)` ni o'z kodingiz bilan almashtirmadingiz. `pose_at` dan boshlang: o'tish raqamini toping `k = int(t // segment_time)`
    (o'tishlar soni minus 1 dan ko'p emas), keyin `s = (t − k · segment_time) / segment_time`.

??? note "Maslahat: `pose_at` doim birinchi holatni qaytaradi yoki oxirida yiqiladi"

    O'tish raqamini cheklang: `k = min(max(k, 0), len(waypoints) − 2)`. Shunda oxiridan keyin siz oxirgi o'tishda qolasiz, u yerda
    `smoothstep` allaqachon 1 ni qaytargan.

??? note "Maslahat: qo'l boshida silkinyapti yoki burchaklar holatlarga yetmayapti"

    Robot birinchi holatdan boshlashi kerak: uning burchaklarini `data.qpos` ga yozing va `mujoco.mj_forward` ni chaqiring. O'tish vaqtini ham
    tekshiring: 0,2 s ichida qo'l ulgurmaydi, 1 s va undan ko'p oling.

??? note "Maslahat: burchaklar `nan` bo'ldi"

    `kd` juda katta yoki moment yuritma chegarasi bo'yicha qirqilmagan. `kp = 200`, `kd = 8` oling va momentni `numpy.clip` bilan qirqing.

## O'zingizni tekshiring

1. Maqsad keskin o'zgarganda moment nega darhol yuritma chegarasiga tiraladi?

    ??? note "Javob"

        Moment `kp · xato` ga teng. Sakrash lahzasida xato butun harakat uzunligiga teng va `kp · xato` chegaradan katta. Xato
        kamayguncha yuritma maksimumni beradi.

2. `smoothstep` egri chizig'ida o'tish o'rtasidagi tezlik xuddi shu vaqtli to'g'ri chiziqdagidan 1,5 marta yuqori. Unda u nega kerak?

    ??? note "Javob"

        Uning boshida va oxirida tezlik nolga teng: qo'l boshlashda ham, to'xtashda ham siltanmaydi. To'g'ri chiziq ikkala uchida ham maqsad
        tezligining sakrashini beradi. Silliqlik uchun to'lov — o'rtadagi yuqoriroq tezlik.

3. Siz `segment_time` ni ikki barobar kamaytirdingiz. Kuzatish xatosiga nima bo'ladi?

    ??? note "Javob"

        O'sadi: maqsad ikki barobar tez harakatlanadi, regulyator esa maqsad tezligiga proporsional miqdorda orqada qoladi. Tez
        harakat uchun kattaroq `kp` (barqarorlik uchun `kd` ni ham oshiring) yoki ko'proq vaqt kerak.

4. Nega `follow_trajectory` boshida birinchi holat burchaklarini `data.qpos` ga yozish mumkin, 3-darsda esa `qpos` ga yozish xato edi?

    ??? note "Javob"

        Bu yerda biz boshlang'ich holatni bir marta qo'yamiz, harakatning o'zi esa momentlar va `mj_step` orqali boradi. 3-darsda `qpos` ga yozish
        boshqaruvning o'zini almashtirgan edi va holatga erishish mumkinmi-yo'qmi ko'rsatmasdi.

5. Burchak grafigida holatlar silliq berilgan bo'lsa ham, 2 s lahzada zina ko'rinadi. Birinchi navbatda nimani tekshirish kerak?

    ??? note "Javob"

        `pose_at` keyingi kesmaga to'g'ri o'tayotganini: `k` o'tish raqami va o'tish ichidagi vaqt `t − k · segment_time`. Odatiy xato:
        o'tish ichidagi vaqt butun harakat boshidan hisoblanadi.

## Xulosa

- Siz maqsadning keskin o'zgarishi siltanish va maksimal moment berishini, trayektoriya esa bo'g'inni tezlatib va tormozlashini tushuntirasiz.
- Siz `pose_at` ni yozasiz: holatlar orasida `smoothstep` egri chizig'i bilan vaqt bo'yicha maqsad.
- Siz burchak, tezlik va moment grafiklarini o'qiysiz va o'tishning uch usulini solishtirasiz.
- Siz G1 ni tana mahkamlangan holda holatlar ketma-ketligi bo'ylab olib o'tasiz va yechimni avtotekshiruv bilan tekshirasiz.
- Siz o'z ketma-ketligingizning videosini simulyatordan yozasiz.

Hammasi qanday o'tganini [fikr-mulohaza shakli](../feedback.md) orqali yozib qoldiring: ayniqsa qayerda tiqilib qolganingiz muhim.
