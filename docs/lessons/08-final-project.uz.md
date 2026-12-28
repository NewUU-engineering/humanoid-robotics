# Yakuniy loyiha

## Bu sizga nima uchun kerak

Siz qismlarga bo'lib o'rgandingiz: modelni o'qish, kaft o'rnini hisoblash, bo'g'imni PD-regulyator bilan ushlab turish, robotni holatlar bo'ylab yurgizish. Har bir ko'nikma alohida tekshirilganda har qanday xato bitta joyda edi. Laboratoriya loyihasida bunday bo'lmaydi: siz bitta ssenariy yozasiz, unda hammasi birga ishlaydi, robot silkinganda esa nima aybdorligini tushunish kerak: maqsadmi, koeffitsiyentlarmi yoki bo'g'im chegarasidan chiqqan holatmi.

Yakuniy loyiha aynan shuni tekshiradi. Siz uchta harakatdan birini tanlaysiz, uni yozasiz, simulyatordan video yozib olasiz va qisqa hisobotda nima bo'lganini tushuntirasiz. Laboratoriya loyihasiga qabul qilish uchun suhbatda sizdan aynan shuni so'rashadi: kod va videoni ko'rsatish hamda qayerda qiyin bo'lganini aytish.

## Nimalarni o'rganasiz

- Loyiha variantini tanlash va harakatni shunday holatlarga bo'lishki, uning talablari sonlar bo'yicha tekshirilsin.
- G1 harakati ssenariysini yozish: holatlar, o'tish vaqti, `kp` va `kd` koeffitsiyentlari.
- Burchak grafigiga qarab robot nega holatga yetmayotganini yoki silkinayotganini topish va sababni tuzatish.
- Yechimni avtotekshiruv bilan tekshirish va test xabarini tushuntirish.
- Simulyatordan video yozish va natijani hisobotda tasvirlash.

## Vaqt

| Qism | Vaqt |
|---|---|
| Material | ≈ 30 daq |
| Amaliyot | ≈ 3 soat |
| Topshiriq | ≈ 6 soat |
| O'zingizni tekshiring | ≈ 30 daq |
| Jami | ≈ 10 soat |

Bu [kurs dasturidagi](../syllabus.md) baho bilan mos keladi. Haqiqiy vaqtni sinov guruhidan keyin aniqlaymiz. Kurs tugaguncha istalgan paytda topshirish mumkin, qat'iy muddat yo'q.

## Loyiha nimadan iborat

Misol. Siz G1 qo'l silkitishini xohlaysiz. Buning uchun nima kerak?

1. **Holatlar.** Qo'l ko'tarilishi uchun yelka va tirsak burchaklari qanday bo'lishi kerak va qo'l kuchliroq yoki kuchsizroq bukilishi uchun qanday (1 va 4-mashg'ulotlar). Bo'g'im nomlari va diapazonlari modeldan olinadi.
2. **O'tishlar.** Bitta o'tish uchun vaqt va holatlar orasidagi `smoothstep` egri chizig'i, qo'l uzilib qolmasligi uchun (5-mashg'ulot).
3. **Regulyator.** `kp · (maqsad − burchak) − kd · tezlik` momenti, yuritma chegarasi bo'yicha kesilgan, tana mahkamlangan holda (3-mashg'ulot).
4. **Tekshiruv.** Avtotekshiruv, burchak grafigi va video.

Bularning hammasini siz allaqachon yozgansiz. Loyihada bitta dasturni yig'asiz: `lessons/final/assignment.py` fayli. Unda 5-mashg'ulotdagi o'zingizning `pose_at` va `follow_trajectory` funksiyalaringiz kerak, yangi narsa esa faqat ssenariy: `VARIANT`, `SEGMENT_TIME` va `WAYPOINTS`.

## Uchta variant

Bittasini tanlang. Tana 3–5-mashg'ulotlardagidek mahkamlangan, harakat `smoothstep` bilan holatlar bo'ylab boradi, oxirgi holat birinchisiga teng: robot boshlang'ich holatiga qaytadi.

| Variant | Robot nima qilishi kerak | Avtotekshiruv nimani tekshiradi |
|---|---|---|
| A. Salomlashish | O'ng qo'lni yelkadan yuqoriga ko'tarish, silkitish va tushirish | Kaft yelkadan kamida 0,10 m yuqorida va u shu yerda bo'lganda kamida 0,30 m yo'l bosadi |
| B. O'tirib-turish | O'tirish va turish, oyoqlar simmetrik ishlaydi | Ikkala tizza kamida 1,0 rad bukiladi, ular orasidagi farq 0,2 rad dan oshmaydi |
| C. Yetib olish | Chap kaft bilan (0,36; 0,21; 1,03) m nuqtaga yetish va qaytish | Chap kaft nuqtaga 0,05 m dan yaqin keladi |

Qaysini tanlash kerak? A eng oddiy: holatlar kam, natija darrov ko'rinadi. B oyoqlar simmetriyasini kuzatishni talab qiladi. C murakkabroq: nuqta uchun holatlarni tanlashni 4-mashg'ulotdagi teskari kinematikadan boshlagan ma'qul, keyin topilgan burchaklarni holat sifatida yozish kerak.

Barcha variantlarda umumiy talablar bir xil: kamida 4 ta holat va 2 ta bo'g'im, o'tish 0,5 dan 5 s gacha, butun harakat 30 s dan uzun emas, burchaklar bo'g'im diapazonlari ichida.

## Nimani topshirasiz

To'rt narsa:

1. **Kod**: sizning `pose_at`, `follow_trajectory`, `VARIANT`, `SEGMENT_TIME` va `WAYPOINTS` bilan `assignment.py` fayli. Funksiyalar va holatlarga izohlar majburiy.
2. **Simulyatordan video**: `my_project.gif`. U `assignment.py` ni ishga tushirganda paydo bo'ladi. Butun harakat to'liq ko'rinadi, uzunligi 5–30 s.
3. **Qisqa hisobot**: `lessons/final/report_template.md` shabloni bo'yicha `report.md`. Bir varaq: nima bo'ldi, holatlar jadvali, parametrlar, burchak grafigi, bitta muammo va uni qanday hal qilganingiz, keyin nima qilgan bo'lardingiz.
4. **Avtotekshiruv chiqishi**: `python tools/grade.py 8 lessons/final/assignment.py` to'liq.

## Amaliyot

Vaqt: ≈ 3 soat.

!!! warning "Avval 3–5-mashg'ulotlar"
    Loyihada 5-mashg'ulotdagi o'zingizning `pose_at` va `follow_trajectory` funksiyalaringizdan foydalanasiz. Agar 5-mashg'ulot avtotekshiruvi o'tmasa, undan boshlang: u yerdagi xato loyihani ham buzadi.

!!! note "Ekransiz video"
    Ekransiz Linux'da `MUJOCO_GL=egl python lessons/final/assignment.py` ni ishga tushiring. Model yuklanmagan bo'lsa: `python lessons/00-setup/fetch_model.py`.

1. `lessons/final/assignment.py` ni oching va unga `lessons/05-trajectories/assignment.py` dagi o'zingizning `pose_at` va `follow_trajectory` funksiyalaringizni ko'chiring.

    Nima chiqishi kerak: `NotImplementedError` siz fayl, `smoothstep` o'zgartirilmagan.

2. Variantni tanlang va `VARIANT` ga yozing: `"A"`, `"B"` yoki `"C"`.

    Nima chiqishi kerak: `VARIANT = "A"` (yoki o'zingizning harfingiz).

3. Modeldan variantingizga kerak bo'lgan bo'g'imlarning nomlari va diapazonlarini yozib oling (1-mashg'ulot): A va C uchun yelka, tirsak, B uchun son va tizza.

    Nima chiqishi kerak: 2–6 ta bo'g'im ro'yxati, har birida burchakning minimumi va maksimumi rad bilan.

4. Qog'ozga 4–9 ta holat chizing: boshlang'ich, asosiy va qaytish. A uchun bu tushirilgan qo'l, ko'tarilgan qo'l va silkitishning ikki holati (tirsak bukiladi va yoziladi). C uchun qo'l burchaklarini 4-mashg'ulotdagi teskari kinematika orqali toping.

    Nima chiqishi kerak: holatlar jadvali, har birida variantning barcha bo'g'imlari burchaklari bor, oxirgi holat birinchisiga teng.

5. Holatlarni `WAYPOINTS` ga lug'atlar bilan yozing va `SEGMENT_TIME` ni 0,5 dan 5 s gacha qo'ying.

    Nima chiqishi kerak: bir xil kalitli kamida 4 ta lug'atdan iborat `WAYPOINTS`.

6. Avtotekshiruvni ishga tushiring: `python tools/grade.py 8 lessons/final/assignment.py`.

    Nima chiqishi kerak: ruscha xatolar, masalan, «вариант A: правая кисть должна подняться выше плеча». Ularni birma-bir tuzating.

7. `python lessons/final/assignment.py` ni ishga tushiring.

    Nima chiqishi kerak: papkada `my_project.gif` paydo bo'ldi, unda robot barcha holatlardan yiqilmasdan o'tadi.

8. Bitta bo'g'imning burchak grafigini chizing: maqsad va haqiqiy burchak. `follow_trajectory` vaqtlar va `qpos` kadrlarini qaytaradi: burchakni ulardan oling, maqsadni esa xuddi shu paytlarda `pose_at(t, …)` bilan hisoblang.

    Nima chiqishi kerak: burchak maqsadga biroz kechikish bilan yetib olayotgani ko'rinadigan rasm.

9. Agar qo'l silkinsa yoki holatga yetmasa, birma-bir o'zgartiring: avval `SEGMENT_TIME`, keyin `kp` va `kd`.

    Nima chiqishi kerak: hisobotga kamida bitta o'zgarish haqida «nimani o'zgartirdim va nima bo'ldi» yozuvi.

## Topshiriq

Nima uchun: shu bilan siz kichik loyihani g'oyadan videogacha yetkaza olishingizni va natijani tushuntira olishingizni ko'rsatasiz. Laboratoriyadagi ish shundan boshlanadi.

Vaqt: ≈ 6 soat («Vaqt» jadvalida bu «Topshiriq» qismi).

O'z variantingiz uchun amaliyot bandlarini bajaring va «Nimani topshirasiz» bo'limidagi to'rt narsani topshiring. Loyiha uchun ballar va qabul chegarasi [baholashda](../grading.md) tasvirlangan: loyiha 100 balldan 30 tagacha ball beradi.

Baholash mezonlari (ballarni materiallar muallifi taklif qilgan, kurs muallifi tasdiqlashini kutmoqda). Avtotekshiruv bu `tests/lessons/test_lesson08.py`: holatlarda burchak bo'yicha ruxsat 0,15 rad, kadr bo'yicha burchak qadami 0,1 raddan kichik.

| Nimani tekshiramiz | Ball | Qanday tekshiriladi |
|---|---|---|
| Loyiha e'loni va holatlar: variant, holatlar soni, vaqt, bo'g'imlar diapazonlari (`test_project_declaration`, `test_poses_inside_joint_limits`) | 3 | Avtotekshiruv |
| Sizning harakatingiz: holatlarga yetilgan, silliqlik, variant talabi (`test_my_motion`) | 6 | Avtotekshiruv |
| `follow_trajectory` boshqa bo'g'imlarda ishlaydi, noto'g'ri nomda xato (`test_follow_trajectory_on_other_joints`, `test_unknown_joint_is_reported`) | 3 | Avtotekshiruv |
| Video: ochiladi, butun harakat va variant natijasi ko'rinadi, yiqilishsiz va uzilishlarsiz | 6 | O'qituvchi |
| Hisobot: shablonning barcha bo'limlari, birliklar bilan sonlar, grafik va muammoning halol tahlili bor | 8 | O'qituvchi |
| Kod: funksiyalar va holatlarga izohlar, ortiqcha va izohga olingan kod yo'q | 4 | O'qituvchi |
| **Jami** | **30** | |

Agar avtotekshiruv to'liq o'tmasa, uning qismi uchun ballar guruhdagi o'tgan testlarga proporsional bo'linadi, pastga yaxlitlanadi.

??? note "Maslahat: test `NotImplementedError` bilan yiqilmoqda"

    Siz 5-mashg'ulotdagi `pose_at` yoki `follow_trajectory` ni ko'chirmagansiz. Ularni importlari bilan birga to'liq nusxalang.

??? note "Maslahat: «правая кисть должна подняться выше плеча»"

    Yelkani kuchliroq ko'taring. Yelkaning manfiy `shoulder_pitch` qiymati qo'lni oldinga va yuqoriga ko'taradi, `shoulder_roll` esa uni yonga chetlatadi. Qo'l yelkadan yuqori bo'ladigan holatni kaft o'rniga qarab tanlang (4-mashg'ulot) va diapazonni modelda tekshiring.

??? note "Maslahat: test uzilish haqida shikoyat qilmoqda yoki burchak holatga yetmayapti"

    `SEGMENT_TIME` ni oshiring: 0,2 s da qo'l ulgurmaydi. Agar burchaklar `nan` bo'lib qolsa, `kp = 200`, `kd = 8` ga qayting va momentni yuritma chegarasi bo'yicha kesing.

??? note "Maslahat: «вариант C: левая кисть подошла к точке только на …»"

    Nuqta uchun holatni chap kaft uchun 4-mashg'ulotdagi teskari kinematika bilan toping, keyin olingan burchaklarni holatga yozing. Nuqta jahon koordinatalarida berilgan, tana 4-mashg'ulotdagi bilan bir xil joyda mahkamlangan.

O'qituvchida yechim namunasi bor.

## O'zingizni tekshiring

1. Loyihada nega oxirgi holat burchaklarini shunchaki `data.qpos` ga yozib, video olib bo'lmaydi?

    ??? note "Javob"

        Shunda regulyator robotni bu holatga keltira olishini tekshirmagan bo'lardingiz: moment yuritma chegarasiga tiralishi, holat esa bo'g'im diapazonidan chiqib ketishi mumkin. Video momentlar va `mj_step` dan hosil bo'lishi kerak.

2. Test «правая кисть почти не двигается, нужно помахать» deb yozyapti. Holatlarda nimani tekshirasiz?

    ??? note "Javob"

        Silkitish holatlarida tirsak burchagi haqiqatan sezilarli miqdorga, 0,05 radga emas, o'zgarishini va o'tishlar kerakli silkitishlar soni uchun juda uzun emasligini. Koeffitsiyentlarni emas, holatlardagi burchaklarni o'zgartiring.

3. Siz `kp` ni ikki baravar oshirdingiz va qo'l titray boshladi. Nima qilish kerak?

    ??? note "Javob"

        `kd` ni oshirish yoki `kp` ni qaytarish. Demferlashsiz juda katta `kp` tebranishlar beradi, buni siz 3-mashg'ulotda ko'rgansiz.

4. Testda `follow_trajectory` ni sizning variantingizda yo'q bo'g'imlarda tekshirish nega bor?

    ??? note "Javob"

        Funksiya haqiqiy bo'lishi uchun, sizning ketma-ketligingizga moslab yozilmagan bo'lishi uchun: yaxshi funksiya model bo'g'imlarining istalgan kombinatsiyasida ishlaydi va noto'g'ri nom haqida xato xabar beradi.

5. Hisobotdagi grafik nimani ko'rsatishi kerak?

    ??? note "Javob"

        Bitta bo'g'imning maqsad va haqiqiy burchagini vaqt bo'yicha. Regulyatorning orqada qolishi va kuzatish xatosi eng katta bo'lgan joy ko'rinadi.

## Xulosa

- Siz variantni tanlaysiz va harakatni sonlar bo'yicha tekshirish mumkin bo'lgan holatlarga bo'lasiz.
- Siz G1 harakati ssenariysini yozasiz va o'tish vaqti hamda regulyator koeffitsiyentlarini tanlaysiz.
- Siz grafikka qarab silkinish yoki holatga yetmaslik sababini topasiz.
- Siz avtotekshiruvni ishga tushirasiz va uning xabarlarini tushunasiz.
- Siz simulyatordan video yozasiz va natijani hisobotda tasvirlaysiz.

Qanday o'tganini [fikr-mulohaza shaklida](../feedback.md) yozing: qayerda qotib qolganingiz ayniqsa muhim.
