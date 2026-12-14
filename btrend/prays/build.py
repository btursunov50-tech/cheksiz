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
 ("SV-BL8G1-AI","IP kamera, uzun silindr (tashqi)"),("SV-BL8-1G1-AI","IP kamera, silindr (qutisi bilan)"),
 ("Shift kamera 4 MP","Shiftga o'rnatiladigan kamera, 4 MP"),("Shift kamera 5 MP","Shiftga o'rnatiladigan kamera, 5 MP"),
 ("SV-BL4G1-AI (?)","IP kamera, silindr, katta (tashqi)")]
rows=[]
rows.append(("cat","Kuzatuv kameralari (IP)"))
for k,(y0,y1) in enumerate(S):
    m,n=cam[k]
    p=own(D+'243.png','cam2') if k==1 else own(D+'242.webp','cam9') if k==8 else crop('239.webp',(172,y0,544,y1),f'cam{k+1}')
    rows.append(("SAMVISION",n,m,p))
rows.append(("cat","Turniketlar"))
rows.append(("SAMVISION","Turniket tripod, Face ID bilan (2 ta Face ID)","—",crop('240.png',(192,237,615,449),'tur1')))
rows.append(("SAMVISION","Turniket tripod (po'lat)","—",crop('240.png',(192,453,615,665),'tur2')))
rows.append(("cat","Konditsionerlar"))
for n,m,k in [("Konditsioner Marvarid","09 · 12 · 18","marvarid"),("Konditsioner Iceberg Inverter","09 · 12 · 18 · 24 · 30","iceberg"),
            ("Konditsioner Everest Inverter","09 · 12 · 18 · 24 · 48 · 60 · 90","everest"),("Konditsioner Shahrisabz Inverter","09 · 12 · 18 · 24 · 60","shahrisabz")]:
    rows.append(("ARTEL",n,m,O+f'img/ac_{k}.png'))
rows.append(("cat","Oshxona texnikasi"))
for b,n,m,i in [("FERRE","Gaz plita","LP-21 B-ECO · LP-22 W-ECO · LP-21 BR · LP-22 W","ferre/ferre_010.jpg"),
 ("FERRE","Gaz panel (varochnaya)","640 Br · 640 C · 631 W","ferre/ferre_035.jpg"),
 ("FERRE","Oshxona so'rg'ichi (vytyajka)","603 Pyramid · 603 Pyramid TURBO · 601 Tablet","ferre/ferre_047.jpg"),
 ("FERRE","Mini pech (elektr duxovka)","MO 3700 · MO 4800","ferre/ferre_050.jpg"),
 ("FERRE","Changyutgich","DVC 18 C · DVC 21 C · DVC 25 C","ferre/ferre_055.jpg")]:
    rows.append((b,n,m,R+'img/'+i))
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
