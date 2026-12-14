"""B-Trend prays-listi (narxsiz): Firma, Mahsulot, Model, Rasm -> B-Trend_prays_namuna.xlsx. Ishga tushirish: python3 build.py"""
import json, subprocess, os
from PIL import Image, ImageChops
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XImg
from openpyxl.drawing.spreadsheet_drawing import OneCellAnchor, AnchorMarker
from openpyxl.drawing.xdr import XDRPositiveSize2D
from openpyxl.utils.units import pixels_to_EMU
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

O=os.path.dirname(os.path.abspath(__file__))+'/'
R=os.path.dirname(O.rstrip('/'))+'/'
D=O+'manba/'  # egasi yuborgan Samvision katalog skrinshotlari
def trim(im):
    im=im.convert('RGB'); bg=Image.new('RGB',im.size,(255,255,255))
    bb=ImageChops.difference(im,bg).convert('L').point(lambda v:255 if v>18 else 0).getbbox()
    return im.crop(bb) if bb else im
def crop(src,box,name):
    im=trim(Image.open(D+src).crop(box)); im.save(O+'img/'+name+'.png'); return O+'img/'+name+'.png'
def own(src,name):
    im=trim(Image.open(src)); im.save(O+'img/'+name+'.png'); return O+'img/'+name+'.png'
S=[(140,270),(272,443),(445,626),(628,786),(788,963),(965,1136),(1138,1322),(1324,1508),(1510,1681),(1683,1854),(1856,1985)]
cam=[("SV-BL4G1-AI","IP kamera, silindr (tashqi)"),("SV-BL5G1-AI","IP kamera, silindr, chiroqli (tashqi)"),
 ("SV-PT4GI-AI","PTZ aylanuvchi kamera, kronshteynli"),("SV-PT2GI-AI","IP kamera, silindr (tashqi)"),
 ("AI PTZ Speed Dome","PTZ Speed Dome aylanuvchi kamera"),("PTZ gumbaz","PTZ gumbaz (kupol) kamera"),
 ("SV-BL8G1-AI","IP kamera, uzun silindr (tashqi)"),("SV-BL8-1G1-AI","IP kamera, silindr (tashqi)"),
 ("Shift kamera 4 MP","Shiftga o'rnatiladigan kamera, 4 MP"),("Shift kamera 5 MP","Shiftga o'rnatiladigan kamera, 5 MP"),
 ("SV-BL4G1-AI (?)","IP kamera, silindr, katta (tashqi)")]
rows=[]
rows.append(("cat","Interaktiv panellar"))
rows.append(("PAPIRUS","65 dyuymli interaktiv sensorli panel, Android, 8 GB / 128 GB, aravachali","LT65",O+'img/panel65.png'))
rows.append(("cat","Kuzatuv kameralari (IP)"))
for k,(y0,y1) in enumerate(S):
    m,n=cam[k]
    p=own(D+'243.png','cam2') if k==1 else own(D+'265.png','cam8') if k==7 else own(D+'242.webp','cam9') if k==8 else crop('239.webp',(172,y0,544,y1),f'cam{k+1}')
    rows.append(("SAMVISION",n,m,p))
rows.append(("cat","Turniketlar"))
rows.append(("SAMVISION","Turniket tripod, Face ID bilan (2 ta Face ID)","—",crop('240.png',(192,237,615,449),'tur1')))
rows.append(("SAMVISION","Turniket tripod (po'lat)","—",crop('240.png',(192,453,615,665),'tur2')))
rows.append(("cat","Konditsionerlar — devorga o'rnatiladigan"))
AC=[("ARTEL","Konditsioner Marvarid (oddiy va inverter)","09 · 12 · 18","marvarid"),
 ("ARTEL","Konditsioner Iceberg Inverter","09 · 12 · 18 · 24","iceberg"),
 ("ARTEL","Konditsioner Everest Inverter","09 · 12 · 18 · 24","everest"),
 ("ARTEL","Konditsioner Shahrisabz Inverter (Full DC, Plus)","09 · 12 · 18 · 24","shahrisabz"),
 ("ARTEL","Konditsioner Baraka (oq, oltin rang)","12","baraka"),
 ("SHIVAKI","Konditsioner Sendo Inverter","09 · 12 · 18 · 24","sendo"),
 ("SHIVAKI","Konditsioner Sensei Inverter","09 · 12 · 18 · 24","sensei"),
 ("SHIVAKI","Konditsioner Elegant (oddiy va inverter)","09 · 12 · 18","elegant"),
 ("SHIVAKI","Konditsioner Emura Inverter","12","emura"),
 ("SHIVAKI","Konditsioner Breeze (oq, qora)","09 · 12 inverter","breeze"),
 ("SHIVAKI","Konditsioner Sakura Inverter (oq, kulrang)","12","sakura"),
 ("SHIVAKI / ARCTIC","Konditsioner Crystal Inverter","09 · 12 · 18 · 24","elegant"),
 ("AVALON","Konditsioner Brugge Inverter (oq, kulrang)","09 · 12","avalon"),
 ("AVALON","Konditsioner Brussel Inverter","09 · 12 · 18 · 24","avalon"),
 ("AVALON","Konditsioner Expert Inverter (oq, oltin)","12","avalon"),
 ("AVALON","Konditsioner Inverter R32 (oq, qora)","18 · 24","avalon"),
 ("PREMIER","Konditsioner Forever Inverter (PRMFR)","09 · 12 · 18 · 24","premier"),
 ("PREMIER","Konditsioner Crown Inverter (PRMCR)","12 · 18","premier"),
 ("PREMIER","Konditsioner Everest (PRMEV)","12 · 18","premier"),
 ("PREMIER","Konditsioner Chimyon (PRMCN)","09 · 12 · 18 · 24","premier"),
 ("PREMIER","Konditsioner PRMZN","09 · 12 · 18 · 24","premier"),
 ("PREMIER","Konditsioner Inverter (ARSPH, LVSPH, GE, SM, SR, XV)","12 · 18","premier"),
 ("SAMSUNG","Konditsioner Inverter (AR09TXHQ, AR12DXHQ)","09 · 12","samsung"),
 ("FERRE","Konditsioner FDC Inverter / FDG","12 · 18","ferre")]
for b_,n_,m_,k_ in AC: rows.append((b_,n_,m_,O+f'img/ac_{k_}.png' if k_ else None))
rows.append(("cat","Konditsionerlar — kolonna (polga qo'yiladigan)"))
COL=[("ARTEL","Kolonna konditsioner Everest (inverter va oddiy)","24 · 48 · 60 · 90","col_everest"),
 ("ARTEL","Kolonna konditsioner Iceberg Inverter","24 · 30","col_iceberg"),
 ("ARTEL","Kolonna konditsioner Sherdor","24 · 30","col_sherdor"),
 ("ARTEL","Kolonna konditsioner Registon","48 · 60","col_registon"),
 ("ARTEL","Kolonna konditsioner Shahrisabz / Shahrisabz Plus Inverter","24 · 60","col_shahrisabz"),
 ("ARTEL","Konditsioner Jayhun","100","col_jayhun"),
 ("SHIVAKI","Kolonna konditsioner Sendo Inverter","24 · 90","col_shivaki"),
 ("SHIVAKI","Kolonna konditsioner Sensei (inverter va oddiy)","24 · 30 · 48 · 60","col_shivaki"),
 ("SHIVAKI","Kolonna konditsioner Sakura Inverter","24","col_shivaki"),
 ("AVALON","Kolonna konditsioner Inverter","24","col_avalon"),
 ("PREMIER","Kolonna konditsioner Floor Stand (PRMFS)","24 · 60","col_premier")]
for b_,n_,m_,k_ in COL: rows.append((b_,n_,m_,O+f'img/ac_{k_}.png' if k_ else None))
rows.append(("cat","Oshxona texnikasi"))
for b,n,m,i in [("FERRE","Gaz plita","LP-21 B-ECO · LP-22 W-ECO · LP-21 BR · LP-22 W","ferre/ferre_010.jpg"),
 ("FERRE","Gaz panel (varochnaya)","640 Br · 640 C · 631 W","ferre/ferre_035.jpg"),
 ("FERRE","Oshxona so'rg'ichi (vytyajka)","603 Pyramid · 603 Pyramid TURBO · 601 Tablet","ferre/ferre_047.jpg"),
 ("FERRE","Mini pech (elektr duxovka)","MO 3700 · MO 4800","ferre/ferre_050.jpg"),
 ("FERRE","Changyutgich","DVC 18 C · DVC 21 C · DVC 25 C","ferre/ferre_055.jpg")]:
    rows.append((b,n,m,R+'img/'+i))
rows.append(("LG","Mikroto'lqinli pech, grilli","MH6565DIS 25 l · MH6595GIH 25 l · MS2535GIS 25 l · MH6336GIB 23 l",O+'img/mw_grill.png'))
rows.append(("LG","Mikroto'lqinli pech (solo)","MS2595DIS 25 l · MS2535GISH 25 l · MS2336GIH 23 l · MW23W35GIB 23 l · MS2044V 20 l · MS2042DB 20 l · MS2042DY 20 l",O+'img/mw_solo.png'))
rows.append(("cat","Muzlatkich va vitrinalar"))
for b,n,m,i in [("KLEO","Sovutish vitrinasi","VS 50 T · VS 100 T · VS 350 T","kleo/kleo_001.jpg"),
 ("KLEO","Muzlatgich (sandiq)","KDF 300 · KDF 300 A+","kleo/kleo_003.jpg"),("KLEO","Muzlatkich No Frost","FNF 440 W · FNF 470 I","kleo/kleo_008.jpg")]:
    rows.append((b,n,m,R+'img/'+i))
rows.append(("cat","Uy-ro'zg'or buyumlari"))
for b,n,m,i in [("MAK PLAST","Bolalar vannasi","Universal · Chiko · Yangi · Dastali","makplast/mp0001.jpg"),
 ("MAK PLAST","Tog'ora (oval)","30 l · 40 l · 90 l","makplast/mp0011.jpg"),
 ("ASL NAFIS","Kosa «Serviz» (chinni)","500 ml","aslnafis/an001.jpg"),("ASL NAFIS","Piyola «Serviz» (chinni)","200 ml","aslnafis/an002.jpg"),
 ("ASL NAFIS","Likopcha «Serviz» (chinni)","150 mm · 175 mm","aslnafis/an003.jpg")]:
    rows.append((b,n,m,R+'img/'+i))
rows.append(("cat","Santexnika"))
rows.append(("ASL NAFIS","Rakovina (chinni, oyoqli)","Oyoqli",O+'img/rakovina.png'))
rows.append(("ASL NAFIS","Unitaz (chinni, bachokli)","Kompakt",O+'img/unitaz.png'))
rows.append(("ASL NAFIS","Chashagen (tovoqli unitaz, polga o'rnatiladigan)","Chashagen",O+'img/chashagen.png'))
rows.append(("cat","Kompyuter texnikasi"))
rows.append(("LENOVO","Noutbuk 15,6\" FHD (AMD Ryzen 5, 8–16 GB, SSD 256–512 GB)","V15 G4",O+'img/nb_lenovo_v15.png'))
rows.append(("—","Monoblok (kompyuter, monitor ichida)","Katalog № O8354179",O+'img/monoblok.png'))
rows.append(("cat","Printerlar va MFU"))
for m_,n_,f_ in [("i-SENSYS MF275dw","Lazerli MFU (printer, skaner, nusxa, faks), Wi-Fi, ikki tomonlama","pr_mf275dw"),
 ("i-SENSYS MF275dw II","Lazerli MFU (printer, skaner, nusxa, faks), Wi-Fi, Ethernet","pr_mf275dw2"),
 ("imageCLASS LBP6030","Lazerli printer, oq-qora","pr_lbp6030")]: rows.append(("CANON",n_,m_,O+f'img/{f_}.png'))
rows.append(("cat","Yong'in xavfsizligi"))
rows.append(("—","Kukunli o't o'chirgich","OP-5 (5 kg)",O+'img/ognetush.png'))
rows.append(("cat","Kanselyariya va ofis tovarlari — eng ko'p talab qilinadigan 30 tur"))
for b_,n_,m_,f_ in json.load(open(O+'deskform.json')): rows.append((b_.upper(),n_,m_,O+'img/'+f_))
rows.append(("cat","Maishiy kimyo va gigiyena vositalari"))
for b_,n_,m_,f_ in [("AXMA","Idish yuvish vositasi ANTIжир","5 kg · 1 kg · 500 g","ch_antijir"),
 ("AXMA","Idish yuvish vositasi Premium","5 kg · 1 kg · 520 g","ch_premium"),
 ("AXMA","Idish yuvish mashinasi uchun kukun","900 g","ch_mashina"),
 ("AXMA","Oyna yuvish vositasi Profline Glass Cleaner","5 l · 500 ml","ch_oyna"),
 ("AXMA","Pol yuvish vositasi","5 kg · 1,5 kg","ch_pol"),
 ("AXMA","Unitaz tozalash vositasi Maxiclean","5 kg · 1 kg","ch_unitaz"),
 ("AXMA","Vanna va hojatxona uchun «Ekspert»","5 kg · 1 kg · 750 g","ch_vanna"),
 ("AXMA","Oshxona uchun «Ekspert» Antijir","5 kg · 1 kg","ch_oshxona"),
 ("AXMA","Kanalizatsiya quvurlarini tozalash vositasi","6 kg · 1,2 kg · 250 g","ch_quvur"),
 ("AXMA","Universal tozalash kukuni","1 kg · 500 g","ch_universal"),
 ("AXMA","Suyuq sovun","5 kg · 1 kg · 320 g","ch_sovun"),
 ("NATURAL BEAUTY","Suyuq krem-sovun","5 kg · 1 kg · 300 g","ch_kremsovun"),
 ("NATURAL BEAUTY","Antiseptik suyuqlik","5 l · 1 l · 300 ml · 100 ml","ch_antiseptik")]: rows.append((b_,n_,m_,O+f'img/{f_}.png'))
rows.append(("cat","Kir yuvish vositalari"))
for n_,m_,f_ in [("Kir yuvish kukuni Standart","5 kg · 2 kg","kir_standart"),("Kir yuvish kukuni Color (rangli kiyim uchun)","5 kg · 2 kg","kir_color"),
 ("Kir yuvish geli (rangli kiyim uchun)","5 kg · 4 kg · 2 kg","kir_gel"),("Kir yumshatgich (konditsioner)","5 l · 1,5 l","kir_konditsioner"),
 ("Dog' ketkazuvchi OXI MAGIC","1 kg · 500 g","kir_oxi"),("Xlorli oqartiruvchi «Belizna»","5 kg · 1 kg","kir_belizna")]: rows.append(("AXMA",n_,m_,O+f'img/{f_}.png'))
rows.append(("cat","Avtokimyo"))
for n_,m_,f_ in [("Oyna yuvish suyuqligi, qishki (-20 °C)","5 l · 1 l","avto_oyna"),("Avtoshampun (qo'lda yuvish)","5 kg · 1 kg","avto_shampun"),
 ("Antifriz G12 (-40 °C)","5 kg · 1 kg","avto_antifriz")]: rows.append(("AXMA",n_,m_,O+f'img/{f_}.png'))
rows.append(("cat","Professional tozalash vositalari (klining)"))
for n_,m_,f_ in [("Zang va ohak qoldig'ini ketkazuvchi universal vosita","VIRlan PRO A2 · 5,2 l","vr_a2"),
 ("Ta'mirdan keyingi tozalagich (sement, ohak izlari)","VIRlan PRO A7 · 5,2 l","vr_a7"),
 ("Faol xlorli tozalash va dezinfeksiya vositasi","VIRlan PRO H1 · 5,2 l","vr_h1"),
 ("Quvur tiqilmasini ochuvchi vosita","VIRlan PRO H3 · 5,2 l","vr_h3"),
 ("Oyna, plastik va ko'zgu yuvish vositasi","VIRlan PRO S1 · 5,2 l","vr_s1"),
 ("Skotch, graffiti va saqich izlarini ketkazuvchi","VIRlan PRO S6 · 5,2 l · 500 ml","vr_s6"),
 ("Neytral, kam ko'pikli pol yuvish vositasi","VIRlan PRO N4 · 5,2 l","vr_n4"),
 ("Kuchli ishqoriy yuvish vositasi (moy, qurum)","VIRlan PRO F1 · 5,2 l","vr_f1"),
 ("Universal ishqoriy, ko'p ko'pikli yuvish vositasi","VIRlan PRO F2 · 5,2 l","vr_f2"),
 ("Pol uchun ishqoriy yuvish vositasi","VIRlan PRO F3 · 5,2 l","vr_f3"),
 ("Yog', kuyindi va qurumni ketkazuvchi (oshxona)","VIRlan PRO F4 · 5,2 l","vr_f4"),
 ("Moy-yog' dog'larini ketkazuvchi (beton, asfalt)","VIRlan PRO F5 · 5,2 l","vr_f5"),
 ("Gilam va yumshoq mebel yuvish vositasi","VIRlan PRO F10 · 5,2 l","vr_f10"),
 ("Antibakterial suyuq sovun (4 xil hid)","VIRida 0+ · 5,2 l","vr_virida"),
 ("Suyuq sovun «Tropik yomg'ir»","VIRio · 5,2 l · 3,78 l","vr_virio"),
 ("Idish yuvish vositasi («Yashil choy», gialuron kislotali)","VIRma · 5,2 l · 3,78 l","vr_virma"),
 ("Mehmonxona to'plami: dush geli, shampun, konditsioner, sovun","VIRika · 10 ml · 13 g","vr_virika")]: rows.append(("VIRIDI GROUP",n_,m_,O+f'img/{f_}.png'))
wb=Workbook(); ws=wb.active; ws.title="Prays"
W={'A':5,'B':22,'C':16,'D':40,'E':34}
for c,w in W.items(): ws.column_dimensions[c].width=w
thin=Side(style='thin',color='BBBBBB'); bd=Border(left=thin,right=thin,top=thin,bottom=thin)
ws.merge_cells('A1:E1'); ws['A1']="B-TREND MCHJ — MAHSULOTLAR RO'YXATI 2026"; ws['A1'].font=Font(bold=True,size=18,color='FFFFFF')
ws['A1'].fill=PatternFill('solid',fgColor='1F2A44'); ws['A1'].alignment=Alignment(horizontal='center',vertical='center'); ws.row_dimensions[1].height=36
ws.merge_cells('A2:E2'); ws['A2']="Narx va mavjudligini so'rang"; ws['A2'].font=Font(italic=True,size=11,color='1F2A44'); ws['A2'].alignment=Alignment(horizontal='center')
for c,t in zip('ABCDE',["№","Rasm","Firma","Mahsulot nomi","Model / turlari"]):
    x=ws[f'{c}3']; x.value=t; x.font=Font(bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='C9A227'); x.alignment=Alignment(horizontal='center',vertical='center'); x.border=bd
ws.row_dimensions[3].height=22
r=4; n=0; H=84
for row in rows:
    if row[0]=="cat":
        ws.merge_cells(f'A{r}:E{r}'); x=ws[f'A{r}']; x.value=row[1].upper(); x.font=Font(bold=True,color='FFFFFF',size=12)
        x.fill=PatternFill('solid',fgColor='2E6BD6'); x.alignment=Alignment(horizontal='center',vertical='center'); ws.row_dimensions[r].height=22; r+=1; continue
    b,nm,m,img=row; n+=1
    for c,v in zip('ACDE',[n,b,nm,m]):
        x=ws[f'{c}{r}']; x.value=v; x.alignment=Alignment(horizontal='center' if c in 'AC' else 'left',vertical='center',wrap_text=True); x.border=bd
        x.font=Font(bold=(c=='C'),size=11)
    ws[f'B{r}'].border=bd; ws.row_dimensions[r].height=76
    if img:
        im=Image.open(img).convert('RGB'); s=min(H/im.height,150/im.width); t=O+f'img/x{n}.png'
        im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS).save(t); xi=XImg(t)
        w,h=xi.width,xi.height; xi.anchor=OneCellAnchor(_from=AnchorMarker(col=1,colOff=pixels_to_EMU(max(4,(160-w)//2)),row=r-1,rowOff=pixels_to_EMU(9)),ext=XDRPositiveSize2D(pixels_to_EMU(w),pixels_to_EMU(h))); ws.add_image(xi)
    else:
        x=ws[f'B{r}']; x.value="rasm kerak"; x.font=Font(italic=True,color='999999'); x.alignment=Alignment(horizontal='center',vertical='center')
    r+=1
ws.freeze_panes='A4'; ws.print_title_rows='3:3'; ws.page_setup.orientation='portrait'; ws.page_setup.fitToWidth=1; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToHeight=0
wb.save(O+'B-Trend_prays_namuna.xlsx'); print(n,'ta mahsulot')
