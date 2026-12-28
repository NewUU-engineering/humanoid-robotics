# 6-mashg'ulot: massa markazi va muvozanat

## Bu sizga nima uchun kerak

Siz G1ning ikkala qo'lini xuddi patnis ko'targandek oldinga ko'tardingiz va tanasini qo'yib yubordingiz. Bir yarim soniyadan keyin robot yuzi bilan polga yiqildi. 3-mashg'ulotda bunday bo'lmagan edi: tanani osma ushlab turardi va yiqiladigan joy yo'q edi. Haqiqiy robotda osma yo'q, shuning uchun qo'l yoki oyoqning har qanday harakatini avval «yiqilmaydimi?» degan savol bo'yicha tekshirish kerak.

Bu savolga oddiy rasm javob beradi, ya'ni yuqoridan ko'rinish: oyoq kaftlari qayerda turibdi va massa markazi qayerga «mo'ljallangan». Siz massa markazini hisoblashni, tayanch sohasini chizishni va G1 o'zi turadigan holatni tanlashni o'rganasiz. Bu ko'nikmalar 7-mashg'ulotda kerak bo'ladi: yurish bu boshqariladigan yiqilish, massa markazisiz uni tushuntirib bo'lmaydi.

## Nimalarni o'rganasiz

- G1ning massa markazini jismlar o'rinlarining massalar bo'yicha o'rtacha qiymati sifatida topish.
- Oyoq kaftlarining tayanch sohasini qurish va unda massa markazi proyeksiyasini belgilash.
- Massa markazi proyeksiyasining tayanch sohasiga nisbatan o'rniga qarab robot nega turishini yoki yiqilishini tushuntirish.
- Massa markazi proyeksiyasi tayanch sohasi ichida bo'lsa ham, yiqilish sababini topish.
- G1 tanasi mahkamlanmagan holda 5 s turadigan holatni tanlash.

## Vaqt

| Qism | Vaqt |
|---|---|
| Material | ≈ 40 daq |
| Amaliyot | ≈ 90 daq |
| Topshiriq | ≈ 90 daq |
| O'zingizni tekshiring | ≈ 20 daq |
| Jami | ≈ 4 soat |

Bu [kurs dasturidagi](../syllabus.md) baho bilan mos keladi. Haqiqiy vaqtni sinov guruhidan keyin aniqlaymiz.

## Massa markazi

Misoldan boshlaymiz. Chizg'ichni barmog'ingizga qo'ying. Barmoq o'rtada bo'lsa, u yiqilmaydi, barmoqni chetga surib qo'ysangiz, yiqiladi. Chizg'ich muvozanatda turadigan nuqta uning massa markazidir. Chizg'ichda u o'rtada, chunki chizg'ich butun uzunligi bo'yicha bir xil. Robotda massa notekis taqsimlangan: og'ir tos va tana, yengil kaftlar.

Endi aniq ta'rif. **Massa markazi** bu tananing barcha qismlari o'rinlarining o'rtacha qiymati bo'lib, og'ir qismlar yengillarga qaraganda ko'proq hisobga olinadi. Agar `i`-jismning massasi `mᵢ`, o'z massa markazi esa `rᵢ` nuqtada bo'lsa, butun robotning massa markazi:

```
r = (m₁·r₁ + m₂·r₂ + … ) / (m₁ + m₂ + … )
```

MuJoCo'da jism massasi `model.body_mass[i]` da, uning o'z massa markazining jahon koordinatalar sistemasidagi (2-mashg'ulot) o'rni esa `data.xipos[i]` da turadi. 0-raqamli jism bu jahon, uning massasini hisobga olmaymiz. Butun robot uchun MuJoCo tayyor qiymatni `data.subtree_com[1]` da beradi: bu tos va unga biriktirilgan hamma narsaning massa markazi. Biz raqam ortida nima turganini tushunish uchun uni o'zimiz hisoblaymiz va MuJoCo bilan solishtiramiz.

G1 modelining `stand` kalit kadridagi tik turish holatida robot massasi taxminan 33,3 kg, massa markazi esa taxminan 0,69 m balandlikda, deyarli aynan tos ustida: `x ≈ 0,003 m`, `y ≈ 0 m`. `x` o'qi oldinga, `y` chapga, `z` yuqoriga yo'nalgan.

## Tayanch sohasi

Robotga yuqoridan qarang. Har bir oyoq kafti polga to'rt nuqta bilan tegadi: modelda bular poshnadagi to'rtta kichik sharcha. **Tayanch sohasi** bu ikkala oyoq kaftining barcha tayanch nuqtalarini o'z ichiga olgan eng kichik qavariq ko'pburchakdir. Qavariq degani botiqsiz: agar ichkaridan ikki nuqta olsangiz, ular orasidagi kesma ham ichkarida bo'ladi. Oyoq kaftlari orasidagi pol ham tayanch sohasiga kiradi: soha ham kaftlarni, ham ular orasidagi oraliqni yopadi.

Tik turganda G1ning tayanch sohasi to'g'ri to'rtburchak: `x` bo'yicha −0,05 dan 0,12 m gacha, `y` bo'yicha −0,149 dan 0,149 m gacha (raqamlar Menagerie modelidan, mahkamlangan kommitdan olingan, sharchalar radiusi 5 mm).

**Massa markazining proyeksiyasi** bu massa markazining yuqoridan qaralgandagi, ya'ni `z` balandligisiz `(x, y)` nuqtasi.

## Robot nega turadi yoki yiqiladi

Qimirlamay turgan robot uchun qoida: agar massa markazi proyeksiyasi tayanch sohasi ichida bo'lsa, og'irlik kuchi va pol reaksiyasi muvozanatlashadi va robot tura oladi. Agar proyeksiya tayanch sohasidan chiqib ketsa, pol uni «ko'tarib turolmaydi»: robot tayanch sohasining chetiga nisbatan aylana boshlaydi, ya'ni yiqiladi.

Bu zaruriy shart, kafolat emas. Mashg'ulotda buni o'z ko'zingiz bilan ko'rasiz: qo'llar oldinga ko'tarilganda G1 massa markazining proyeksiyasi atigi 4 sm oldinga siljiydi, tayanch sohasi chetidan 7 sm uzoqda qoladi, robot esa baribir yiqiladi. Sababi yuritmalarda: ular pozitsion, qattiqligi chekli, 500 N·m/rad. Yuk ostida oyoqlar biroz cho'kadi, tana egiladi, massa markazi yanada uzoqqa ketadi, yuk esa yana ham ortadi. Biz tekshirdik: agar modelning nusxasida yuritmalar qattiqligini ikki baravar oshirsak, o'sha holat turadi. Amalda ishonchli mo'ljal shunday: massa markazi proyeksiyasini «biror joyda ichkarida» emas, tayanch sohasining o'rtasiga yaqinroq ushlang.

!!! note "Bu raqamlar qayerdan olingan"

    Ular Menagerie modelining `0b8773ab17a2472e819ac366cd9f73d4df352435` kommitida va MuJoCo 4.2.0 da olingan. Boshqa versiyada raqamlar biroz farq qilishi mumkin, lekin manzara o'sha-o'sha.

## Amaliyot

≈ 90 daq vaqt oladi. Daftar: `lessons/06-balance/practice.ipynb`. 0-mashg'ulotdagi G1 modeli kerak.

!!! warning "Repozitoriy ildizidan va `.venv` muhitida ishga tushiring"

    Daftar modelni 0-mashg'ulotdagi yo'ldan oladi. Agar `third_party/mujoco_menagerie` yo'q bo'lsa, `python lessons/00-setup/fetch_model.py` ni bajaring.

1. Daftarni oching: `jupyter notebook lessons/06-balance/practice.ipynb`.
   Nima chiqishi kerak: brauzerda «Занятие 6. Центр масс и область опоры» daftari ochildi.
2. Dastlabki ikki katakni (Shift+Enter) va «1. Центр масс» katagini ishga tushiring.
   Nima chiqishi kerak: robot massasi 33,34 kg, sizning massa markazingiz `(0.0033, 0.0001, 0.6919)` MuJoCo raqamlari bilan mos keladi.
3. «2. Область опоры» katagini ishga tushiring.
   Nima chiqishi kerak: yuqoridan ko'rinish, oyoq kaftlarining havorang to'g'ri to'rtburchagi va massa markazi proyeksiyasining yashil xochi to'rtburchak deyarli o'rtasida, `внутри области опоры: True` qatori.
4. 3-bo'lim «Что будет без закрепления» kataklarini ishga tushiring.
   Nima chiqishi kerak: xoch oldinga siljidi, lekin tayanch sohasi ichida qoldi (`True`), `stand_test` esa `'stood': False` va taxminan 1,6 s yiqilish vaqtini chiqaradi.
5. 4-bo'limni ishga tushiring va grafikka qarang.
   Nima chiqishi kerak: yashil nuqtalar (robot turibdi) massa markazi `x` bo'yicha tor yo'lakda yotadi, u tayanch sohasidan ancha qisqa; qizil xochlar (yiqiladi) o'ngroqda yotadi: u yerda massa markazi oldinga ketgan (bel burchagi nolga yaqin va undan katta). Grafik ostidagi qator yo'lak chegaralarini aytadi.
6. 5-bo'limda `my_pose` dagi `0.0` ni yashil zonadan olingan bel burchagiga almashtiring va katakni ishga tushiring.
   Nima chiqishi kerak: `'stood': True`, vaqt taxminan 5 s, tayanch sohasida yashil xoch.
7. Xohlasangiz, 6-bo'limni ishga tushiring.
   Nima chiqishi kerak: yuritmalar qattiqligi 1000 N·m/rad bo'lganda o'sha «qo'llar oldinga» holati turadi (`'stood': True`).
8. Xohlasangiz, `SHOW_VIEWER = True` qo'ying va oxirgi katakni ishga tushiring.
   Nima chiqishi kerak: sizning holatingizdagi G1 bilan oyna. macOS'da `python` o'rniga `mjpython` orqali ishga tushiring.

## Topshiriq: robot o'zi turadigan holat

«G1ning massa markazini topish…» va «G1 5 s turadigan holatni tanlash…» bandlarini tekshiradi. ≈ 90 daq vaqt oladi.

Nima uchun: har qanday harakatdan oldin robot yiqilmasligini bilish kerak. O'zingiz hisoblagan massa markazi 7-mashg'ulotda kerak bo'ladi.

Qoralama fayl: `lessons/06-balance/assignment.py`. Unda ikkita funksiyani to'ldiring.

1. `center_of_mass(model, data)` butun robotning jahon sistemasidagi massa markazini qaytaradi: metrlarda uchta son `(x, y, z)`.
2. `balanced_pose(model, data, arm_pitch)` G1 tanasi mahkamlanmagan holda 5 s turadigan holatni `{bo'g'im nomi: burchak rad}` lug'ati ko'rinishida qaytaradi. Ikkala qo'l oldinga ko'tarilgan: `left_shoulder_pitch_joint` va `right_shoulder_pitch_joint` `arm_pitch` ga teng. Qolgan bo'g'imlarni o'zingiz tanlang, masalan, `waist_pitch_joint` yordamida belni egib.

O'zini tekshirish uchun misol: `arm_pitch = -1.5`. Tekshiruv shunday: `set_pose(model, data, pose)` robotni holatga qo'yadi, `stand_test(model, data, pose, 5.0)` unga turib ko'rish imkonini beradi. Bo'g'im nomlarini modeldan oling (1-mashg'ulot).

Yechimni o'z buyrug'ingiz bilan tekshiring: `python tools/grade.py 6 lessons/06-balance/assignment.py`. Test faqat misolni emas, ko'proq narsani tekshiradi: unda massa markazi uchun boshqa holatlar (bukilgan tizza, bel egilishi, yonga cho'zilgan qo'l) va qo'llarning boshqa burchaklari bor. Misolga moslab yozilgan yechim o'tmaydi.

Topshiring: `assignment.py` faylini va `tools/grade.py` chiqishini to'liq.

Baholash mezonlari (topshiriq [baholashda](../grading.md) 9 ball turadi). `tests/lessons/test_lesson06.py` testi tekshiradi: massa markazi bo'yicha ruxsat 1e-4 m (0,1 mm), turish vaqti 5 s simulyatsiya, agar tos 0,6 m dan past bo'lsa yoki tana vertikaldan 26° dan ko'proq og'sa, holat yiqiladi deb hisoblanadi.

| Nimani tekshiramiz | To'liq ball | Qisman ball |
|---|---|---|
| `center_of_mass` to'rt holatda MuJoCo bilan mos keladi (`test_center_of_mass_matches_mujoco` testlari) | 3: to'rttasi ham o'tadi | 1: to'rttadan faqat `standing` (tik turish) testi o'tadi |
| `balanced_pose` robotni qo'l burchaklarining oltita qiymatida (−3,0; −2,5; −2,0; −1,5; −1,0; −0,5 rad) 5 s tura oladigan qilib qo'yadi (`test_balanced_pose_stands_alone`) | 6: har bir burchak uchun 1 ball | robot yiqiladigan burchak uchun 0 |
| Holat burchaklari bo'g'imlar diapazonlari ichida (`test_pose_angles_are_inside_joint_ranges`) | shart: usiz holat uchun ball qo'yilmaydi | 0 |

Test faqat o'tadi yoki yiqiladi, ball hisoblamaydi. Jadvaldagi ballarni o'qituvchi `tools/grade.py` chiqishiga qarab qo'yadi.

??? note "Maslahat: test `NotImplementedError` bilan yiqilmoqda"

    Siz `raise NotImplementedError(...)` ni o'z kodingiz bilan almashtirmagansiz. `center_of_mass` dan boshlang: bu `model.body_mass` va `data.xipos` orqali uch qator.

??? note "Maslahat: massa markazi MuJoCo bilan mos kelmayapti"

    Yig'indiga 0-jismni (jahonni) qo'shmaganingizni va jismlar soniga emas, massalar yig'indisiga bo'layotganingizni tekshiring. O'rinni `data.xpos` dan (jism koordinatalar sistemasining boshi) emas, `data.xipos` dan (jismning massa markazi) oling.

??? note "Maslahat: holat -1,5 ga moslab yozilgan va boshqa burchaklarda yiqilmoqda"

    Bitta `arm_pitch` ga mos keladigan bel burchagi boshqasiga mos kelmaydi. Sikl ichida bel burchaklarini sinab ko'ring, `set_pose` va `center_of_mass` ni chaqiring va massa markazi `x` i amaliyotdagi yo'lakning o'rtasiga eng yaqin bo'lgan burchakni tanlang. `arm_pitch = -3` uchun namunada bel burchagi nolga yaqin (0,02 rad), `-1,5` uchun uni orqaga og'dirish kerak (taxminan -0,36 rad).

??? note "Maslahat: proyeksiya tayanch sohasi ichida, robot esa yiqilmoqda"

    Bu normal, «Robot nega turadi yoki yiqiladi» bo'limiga qarang. Proyeksiyani oyoq kaftlari o'rtasiga yaqinroq suring: robot turadigan yo'lak tayanch sohasining o'zidan ancha qisqa.

## O'zingizni tekshiring

1. Robotning massa markazini topish uchun har bir jism haqida nimani bilish kerak?

    ??? note "Javob"

        Jism massasini va uning o'z massa markazining jahon sistemasidagi o'rnini. Robotning massa markazi «massa × o'rin» yig'indisining massalar yig'indisiga bo'linganiga teng.

2. Tik turgan robot massa markazining proyeksiyasi tayanch sohasining old chegarasidan chiqib ketdi. Nima bo'ladi va nega?

    ??? note "Javob"

        Robot oldinga yiqila boshlaydi: pol massa markazini tayanch ustiga qaytaradigan moment hosil qila olmaydi, og'irlik kuchi esa robotni tayanch sohasining old cheti atrofida aylantiradi.

3. Ikki oyoqda turganda tayanch sohasi ikki kaft yuzidan nimasi bilan farq qiladi?

    ??? note "Javob"

        U kattaroq: bu ikkala oyoq kaftini va ular orasidagi oraliqni yopadigan qavariq ko'pburchak. Shuning uchun massa markazi proyeksiyasi oyoqlar orasida bo'lishi mumkin va robot baribir turadi.

4. Mashg'ulotda qo'llar ko'tarilganda massa markazi proyeksiyasi tayanch sohasida yotadi, robot esa yiqiladi. Buni qanday tushuntirasiz va nima qilish kerak?

    ??? note "Javob"

        Tayanch sohasi ichida bo'lish zaruriy, lekin yetarli emas: qattiqligi chekli yuritmalar yuk ostida cho'kadi, tana egiladi va massa markazi uzoqroqqa ketadi. Proyeksiyani oyoq kaftlari o'rtasiga yaqinroq qaytarish kerak, masalan, belni orqaga og'dirish, yoki yuritmalarni qattiqroq qilish kerak.

5. Siz `arm_pitch = -1,5` uchun bel burchagini tanladingiz, `arm_pitch = -2,5` uchun esa holat yiqilmoqda. Nega?

    ??? note "Javob"

        Qo'llar boshqa burchakda massa markazini boshqacha suradi, shuning uchun uni boshqa egilish bilan kompensatsiya qilish kerak. Belni har bir qo'l burchagi uchun massa markazining o'rniga qarab tanlash kerak, bitta sonni olib bo'lmaydi.

## Xulosa

- Siz robotning massa markazini jismlar o'rinlarining massalar bo'yicha o'rtacha qiymati sifatida hisoblaysiz va MuJoCo bilan solishtirasiz.
- Siz tayanch sohasini oyoq kafti nuqtalari bo'yicha qurasiz va unda massa markazi proyeksiyasini chizasiz.
- Siz yiqilishni proyeksiyaning tayanch sohasidan chiqishi bilan tushuntirasiz va faqat ichkarida bo'lish yetarli emasligini bilasiz.
- Siz G1 tanasi mahkamlanmagan holda 5 s turadigan holatni tanlaysiz va uni avtotekshiruv bilan tekshirasiz.

Qanday o'tganini [fikr-mulohaza shaklida](../feedback.md) yozing: qayerda qotib qolganingiz ayniqsa muhim.

## Qo'shimcha

- [MuJoCo Menagerie'dagi G1 modelining litsenziyasi](https://github.com/google-deepmind/mujoco_menagerie/blob/main/unitree_g1/LICENSE) (BSD-3-Clause).
