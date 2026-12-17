# Qorbobo: sahna kliplarini oldindan kesish (bo'laklar, tezlashtirish) + ovozga 3 s oraliq
import subprocess, os
Q="/tmp/claude-0/s/636680723691/scratchpad/qorbobo"; C=f"{Q}/clips"; O=f"{Q}/proj/clips"
def run(c): subprocess.run(c, check=True)
# (nom, [(klip, boshi, oxiri)], tezlik)  tezlik>1 = tezroq
P=[("k01",[("s01a",1.5,8)],1),("k02",[("s01b",0,8)],1),
   ("k03",[("s02",0,2.4),("s02",5.2,8)],1),("k04",[("s03",1.0,8)],1.42),
   ("k05",[("s04a",0,8)],1),("k06",[("s04b",0.7,3.4),("s04b",5.8,8)],1),
   ("k07",[("s05",0,6.0)],1),("k08",[("s06",0,8)],1),("k09",[("s07",0,8)],1),
   ("k10",[("s07b",0.8,6)],1),("k11",[("s08",0,8)],1),("k12",[("s09",0,5.0)],1),
   ("k13",[("s10a",0.5,8)],1),("k14",[("s10b",0,8)],1),("k15",[("s10c",0,8)],1),("k16",[("s10b",3.5,8)],1)]
for n,segs,sp in P:
    ins=[];fc=""
    for i,(c,a,b) in enumerate(segs):
        ins+=["-i",f"{C}/{c}.mp4"]; fc+=f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=24,setsar=1[v{i}];"
    fc+="".join(f"[v{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=0,setpts=PTS/{sp}[o]"
    run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map","[o]","-an","-c:v","libx264","-crf","14","-preset","fast",f"{O}/{n}.mp4"])
# ovoz: 50.95 s da 3.0 s jimlik (7b uchun)
run(["ffmpeg","-v","error","-y","-i",f"{Q}/ovoz/base.wav","-filter_complex",
 "[0:a]atrim=0:50.95,asetpts=PTS-STARTPTS[a];[0:a]atrim=50.95,asetpts=PTS-STARTPTS[b];anullsrc=r=24000:cl=mono,atrim=0:3[s];[a][s][b]concat=n=3:v=0:a=1[o]",
 "-map","[o]","-ar","48000",f"{Q}/proj/voice.wav"])
