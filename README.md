# Your Mom's Most Repeated Line — Makan Dulu Sebelum Nasinya Dingin

[![Make.fun competition](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![Rank](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/hassh353/makefun-your-moms-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)
[![Reward](https://make.fun/badge/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7/hassh353/makefun-your-moms-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7)

Entry untuk bounty **Your Mom's Most Repeated Line** di make.fun: satu kalimat yang rasanya pernah diucapkan oleh hampir semua ibu di Indonesia, dalam satu program Python yang sangat sederhana.

## Kalimat Entry

> Makan dulu sebelum nasinya dingin, karena kalau kamu sakit nanti yang repot ujung-ujungnya ibu juga.

## Cara Menjalankan

```bash
python3 main.py
```

Program akan mencetak kalimat di atas ke layar — tepat satu baris — dan menyalin teks yang sama ke `/output/entry.txt` bila folder tersebut bisa dibuat.

## Kenapa Kalimat Ini Begitu Khas Ibu Indonesia

Nasi yang dibiarkan dingin itu bukan sekadar soal rasa. Di rumah-rumah Indonesia, nasi hangat di meja makan adalah tanda bahwa seseorang sudah repot sejak pagi: menanak, menyiapkan lauk, lalu menunggu semua orang duduk bersama. Waktu seorang ibu berkata "makan dulu sebelum nasinya dingin", ia sebenarnya sedang menjaga hasil kerja itu supaya tidak sia-sia, dan menjaga anaknya supaya makan tepat waktu, selagi makanan masih enak dan masih hangat.

Bagian keduanya justru yang paling ibu banget. Ancaman di kalimat ini bukan hukuman atau omelan, melainkan kekhawatiran yang dibungkus candaan: kalau kamu sakit, yang repot ujung-ujungnya ibu juga. Logikanya lucu sekaligus jujur — ibu tahu betul siapa yang akhirnya begadang mengompres, memasak bubur, dan mengantar ke dokter. Jadi kalimat ini bukan sekadar suruhan makan; ini cara ibu berkata "aku peduli sama kamu" tanpa harus mengatakannya secara langsung.

Di banyak keluarga, kalimat seperti ini terucap hampir setiap hari sampai anaknya hafal di luar kepala, bahkan sampai menirukannya bertahun-tahun kemudian ketika sudah punya anak sendiri. Itulah yang membuat kalimat ini layak jadi entry: ia singkat, mudah diingat, dan hampir semua orang langsung membayangkan suara ibunya sendiri saat membacanya.

## Cara Kerja Program

`main.py` menyimpan kalimat entry dalam satu variabel, lalu memeriksa panjangnya dengan sebuah helper kecil sebelum mencetak. Kalau kalimat ternyata lebih dari 200 karakter — batas yang ditetapkan bounty — program menolak mencetak dan berhenti dengan pesan kesalahan. Kalau panjangnya aman, kalimat dicetak ke layar dan ditulis juga ke `/output/entry.txt`. Tidak ada dependensi tambahan dan tidak ada masukan dari pengguna: jalankan, dan kalimatnya muncul.
