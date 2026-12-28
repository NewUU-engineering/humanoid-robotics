# Baholash

Har bir mashg'ulotning topshirig'i bor. U orqali siz mashg'ulot va'da qilgan narsani haqiqatan
ham uddalay olishingiz ko'rinadi, faqat materialni o'qib chiqqaningiz emas. Baholash mezonlari
topshiriqning o'zida yozilgan: nimani tekshiramiz, nima uchun to'liq ball beriladi va nima
uchun qismi.

## Topshiriqlar uchun ballar

Butun kurs uchun 100 ball olish mumkin. Ballar murakkablikka qarab taqsimlangan: topshiriqda
ish qancha ko'p bo'lsa, ball shuncha ko'p. 0–7-mashg'ulotlarning barcha topshiriqlari to'liq
ball bilan topshirilsa, 70 ball chiqadi, ya'ni o'tish chegarasi yakuniy loyihasiz ham
to'planadi. Loyiha yana 30 ball beradi.

| Mashg'ulot | Topshiriq | Qanday tekshiriladi | Ball | Majburiy |
|---|---|---|---|---|
| 0 | Muhitni tekshirish | Tekshiruv skriptining chiqishi | 5 | ha |
| 1 | Oyoq yoki qo'l bo'g'inlari jadvali | O'qituvchi | 8 | ha |
| 2 | Sonli javobli masalalar | Javoblarni solishtirish | 8 | yo'q |
| 3 | Robotni holatga keltirish | Avtomatik tekshiruv | 12 | ha |
| 4 | Kaftni berilgan aniqlikda nuqtaga yetkazish | Avtomatik tekshiruv | 12 | ha |
| 5 | Holatlar ketma-ketligi va video | O'qituvchi | 9 | yo'q |
| 6 | Robot o'zi tura oladigan holat | Simulyatsiyani ishga tushirish | 9 | yo'q |
| 7 | Marshrut bo'ylab yurish | Simulyatsiyani ishga tushirish | 7 | yo'q |
| — | Yakuniy loyiha | Qisman avtomatik tekshiruv, qisman o'qituvchi | 30 | yo'q |
| | **Jami** | | **100** | |

Topshiriq qismlari uchun ballar (nimani tekshiramiz, nima uchun to'liq ball, nima uchun qismi)
topshiriqning o'zidagi mezonlar jadvalida yozilgan.

## O'tish chegarasi

Kurs quyidagi ikkala shart bajarilganda hisoblanadi:

1. Siz 100 balldan kamida 70 ball to'pladingiz.
2. Har bir majburiy topshiriq (0, 1, 3 va 4-mashg'ulotlar) bo'yicha ballarning kamida yarmini
   oldingiz. Bu mashg'ulotlar qolgan barchasi uchun asos beradi.

## Qanday topshirish va qayta topshirish

- Sxema qoralamasi, hali tasdiqlanmagan: topshiriq talabalar javoblari uchun alohida
  repozitoriyga pull request orqali topshiriladi, pull request'da esa avtotestlar ishga tushadi.
  Repozitoriyni kim yaratishi va testlar qayerda ishlashi hozircha hal qilinmagan. Yakuniy
  tartibni o'qituvchi xabar qiladi.
- Laboratoriya ishlarini kurs oxirigacha istalgan vaqtda topshirish mumkin. Mashg'ulotlar
  bo'yicha qat'iy muddatlar yo'q.
- Har bir topshiriqni birinchi urinishdan keyin 2 marta qayta topshirish mumkin. Eng yaxshi
  natija hisobga olinadi.

## Avtomatik tekshiruv

Avtomatik tekshiruvli topshiriqlarni topshirishdan oldin o'zingiz tekshirib ko'rishingiz
mumkin. Buyruq sizning yechimingizda testlarni ishga tushiradi va qaysi tekshiruvlar o'tmaganini
ko'rsatadi:

```
python tools/grade.py <mashg'ulot raqami> <yechimingiz yo'li>
```

Test faqat mashg'ulotdagi misolni tekshirmaydi: unda boshqa bo'g'in, boshqa burchak yoki boshqa
nuqta bor. Shuning uchun misolga moslab qo'yilgan yechim o'tmaydi.

## Yakuniy loyiha va laboratoriyaga qabul

Yakuniy loyiha 3–5-mashg'ulotlar ko'nikmalarini birlashtiradi. Siz izohli kodni, simulyatordan
videoni va qisqa hisobotni topshirasiz. Robot holatlar ketma-ketligini bajarishi va
yiqilmasligi kerak.

Kurs laboratoriya loyihalariga qabul qilishning sharti hisoblanadi. Sizni loyihaga quyidagi
hollarda qabul qilishadi:

1. kurs hisoblangan: 100 balldan kamida 70 ball va majburiy topshiriqlar bajarilgan;
2. siz laboratoriya rahbari Aleksandr Kapitonov bilan suhbatdan o'tdingiz.

Yakuniy loyiha qabul uchun majburiy emas, lekin uning ballari 70 ballni to'plashga yordam
beradi. Qabul to'g'risidagi qarorni suhbat yakunlari bo'yicha Aleksandr Kapitonov qabul
qiladi.
