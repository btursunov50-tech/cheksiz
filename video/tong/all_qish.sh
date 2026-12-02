# Qishki ertalabki videolar (egasi, 2026-12-01): egasi yuborgan «Mürren» qishki videosidan 7 ta qorli tog' bo'lagi (1:1, 6.96 s),
# ustida qor yog'adi, «XAYRLI TONG», kun, tilak, joy, shior va brend (anim.html clear=1 → shaffof PNG qatlam). Ovoz: audio/nashid.m4a.
# Ishlatish: video/tong ichida  bash all_qish.sh  → out_qish/*.mp4 → infinite/media/tong/ (MEDIA_VER ni oshiring).
set -e
export NODE_PATH=/opt/node22/lib/node_modules
OUT=${OUT:-out_qish}; mkdir -p $OUT; SRC=qish/video/murren_manba.mp4
r(){ F=ov_$1; rm -rf $F; PNG=1 DUR=6.96 node frames.js "mode=day&kuz=1&snow=1&clear=1&theme=kuz1&day=$3&wish=$4&place=$5&bg=qish/registon.jpg" $F 25
  ffmpeg -v error -y -ss $2 -t 6.96 -i $SRC -framerate 25 -i $F/f%04d.png -i audio/nashid.m4a -filter_complex \
   "[0:v]crop=720:720:${6:-280}:0,scale=1080:1080:flags=lanczos,fps=25,eq=saturation=1.05:brightness=0.01,setsar=1[b];[b][1:v]overlay=0:0:shortest=1,format=yuv420p[v]" \
   -map "[v]" -map 2:a -c:a aac -b:a 128k -shortest -c:v libx264 -preset slow -crf 22 -movflags +faststart $OUT/$1.mp4; rm -rf $F; echo done $1; }
r dushanba   162 "Dushanba"   "Yangi%20hafta%20muborak!"                        "Shveytsariya,%20M%C3%BCrren" &
r seshanba   169 "Seshanba"   "Kuningiz%20barakali%20o'tsin!"                   "Shveytsariya,%20M%C3%BCrren" &
r chorshanba 178 "Chorshanba" "Ishlaringizga%20omad!"                           "Alp%20tog'lari" &
r payshanba  185 "Payshanba"  "Niyatlaringiz%20ijobat%20bo'lsin!"               "Alp%20tog'lari" &
wait
# juma: egasining Oqsaroy surati (2026-12-02), qishga aylantirilgan (qishla_yashil.py), rasm fon + qor
j(){ F=fr_juma; rm -rf $F; DUR=6.96 node frames.js "mode=day&kuz=1&snow=1&theme=kuz1&day=Juma%20ayyomingiz%20muborak%20bo'lsin!&wish=&place=Shahrisabz,%20Oqsaroy&bg=qish/oqsaroy.jpg" $F 25
  ffmpeg -v error -y -framerate 25 -i $F/f%04d.jpg -i audio/nashid.m4a -map 0:v -map 1:a -c:a aac -b:a 128k -shortest -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart $OUT/juma.mp4; rm -rf $F; echo done juma; }
j &
r shanba     222 "Shanba"     "Kuningiz%20hamisha%20Alloh%20panohida%20o'tsin!" "Alp%20tog'lari,%20Shilthorn" &
r yakshanba  232 "Yakshanba"  "Oilangiz%20bilan%20xayrli%20dam%20oling!"        "Alp%20tog'lari,%20Shilthorn" &
wait; ls -la $OUT
