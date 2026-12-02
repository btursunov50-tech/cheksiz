# Qishki ertalabki videolar (egasi, 2026-12-02): 6 ta shahar (egasining qishki rasmlari) + 6 ta tog' (Mürren videosi), navbat bilan;
# juma har doim Shahrisabz, Oqsaroy. Videoda kun nomi yo'q (kun, sana, tilak caption'da), faqat XAYRLI TONG + joy + shior + brend, qor yog'adi.
# Ishlatish: video/tong ichida  bash all_qish.sh  → out_qish/*.mp4 → infinite/media/tong/ (bot/tong.js: QISH ro'yxati, MEDIA_VER).
set -e
export NODE_PATH=/opt/node22/lib/node_modules
OUT=${OUT:-out_qish}; mkdir -p $OUT; SRC=qish/video/murren_manba.mp4; A="mode=day&kuz=1&snow=1&theme=kuz1&wish="
img(){ F=fr_$1; rm -rf $F; DUR=6.96 node frames.js "$A&day=$3&place=$4&bg=qish/$2.jpg" $F 25
  ffmpeg -v error -y -framerate 25 -i $F/f%04d.jpg -i audio/nashid.m4a -map 0:v -map 1:a -c:a aac -b:a 128k -shortest -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart $OUT/$1.mp4; rm -rf $F; echo done $1; }
vid(){ F=ov_$1; rm -rf $F; PNG=1 DUR=6.96 node frames.js "$A&clear=1&day=&place=$3&bg=qish/oqsaroy.jpg" $F 25
  ffmpeg -v error -y -ss $2 -t 6.96 -i $SRC -framerate 25 -i $F/f%04d.png -i audio/nashid.m4a -filter_complex \
   "[0:v]crop=720:720:280:0,scale=1080:1080:flags=lanczos,fps=25,eq=saturation=1.05:brightness=0.01,setsar=1[b];[b][1:v]overlay=0:0:shortest=1,format=yuv420p[v]" \
   -map "[v]" -map 2:a -c:a aac -b:a 128k -shortest -c:v libx264 -preset slow -crf 22 -movflags +faststart $OUT/$1.mp4; rm -rf $F; echo done $1; }
img qish01 chorsu "" "Toshkent,%20Chorsu%20bozori" &
vid qish02 162 "Shveytsariya,%20M%C3%BCrren" &
img qish03 registon_qish "" "Samarqand,%20Registon" &
vid qish04 169 "Shveytsariya,%20M%C3%BCrren" &
wait
img qish05 xiva "" "Xiva,%20Islom%20Xo'ja%20minorasi" &
vid qish06 178 "Alp%20tog'lari" &
img qish07 buxoro "" "Buxoro,%20Minorai%20Kalon" &
vid qish08 185 "Alp%20tog'lari" &
wait
img qish09 sivilizatsiya "" "Toshkent,%20Islom%20sivilizatsiyasi%20markazi" &
vid qish10 222 "Alp%20tog'lari,%20Shilthorn" &
img qish11 yangi_ozbekiston "" "Toshkent,%20Yangi%20O'zbekiston%20bog'i" &
vid qish12 232 "Alp%20tog'lari,%20Shilthorn" &
img juma oqsaroy "Juma%20ayyomingiz%20muborak%20bo'lsin!" "Shahrisabz,%20Oqsaroy" &
wait; ls -la $OUT
