"""Build a typeset PDF from paper.md; equations use local mathematical rendering."""
from pathlib import Path
import re,html
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_CENTER,TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
ROOT=Path(__file__).resolve().parents[1]
TMP=ROOT/'build';TMP.mkdir(exist_ok=True)
FONT=Path('C:/Windows/Fonts')
for name,file in [('Body','times.ttf'),('BodyBold','timesbd.ttf'),('BodyItalic','timesi.ttf'),('Sans','arial.ttf'),('SansBold','arialbd.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/file)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyBold',italic='BodyItalic',boldItalic='BodyBold')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle('Main',fontName='Body',fontSize=11,leading=15.2,spaceAfter=8,alignment=TA_JUSTIFY))
styles.add(ParagraphStyle('H',fontName='SansBold',fontSize=14,leading=18,spaceBefore=17,spaceAfter=9,textColor=colors.HexColor('#18344d'),keepWithNext=True))
styles.add(ParagraphStyle('Sub',fontName='SansBold',fontSize=11,leading=15,spaceBefore=10,spaceAfter=7,keepWithNext=True))
styles.add(ParagraphStyle('CaptionX',fontName='Body',fontSize=9,leading=12,spaceAfter=10))
styles.add(ParagraphStyle('CellX',fontName='Body',fontSize=9,leading=12))
styles.add(ParagraphStyle('RefX',fontName='Body',fontSize=9.5,leading=13,spaceAfter=8,splitLongWords=True))
def inline(s):
    s=html.escape(s)
    s=re.sub(r'`([^`]+)`',r'<font name="Sans" size="8.5">\1</font>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'\*([^*]+)\*',r'<i>\1</i>',s)
    # Link text is wrapped naturally by the PDF engine.
    s=re.sub(r'(https?://[^\s<]+)',lambda m:'<link href="'+m[0]+'" color="#007e87">'+m[0]+'</link>',s)
    return s
def footer(c,doc):
    c.setStrokeColor(colors.HexColor('#cbd4db'));c.line(54,40,558,40)
    c.setFont('Sans',8);c.setFillColor(colors.HexColor('#536572'))
    c.drawString(54,28,'JAMES PAUL JACKSON  |  LSS FOR AI SYSTEMS  |  v0.1.0')
    c.drawRightString(558,28,str(doc.page))
    if doc.page>1:
        c.setFont('Sans',7.5);c.drawString(54,760,'RESEARCH WHITE PAPER  /  METHODOLOGICAL SYNTHESIS')
def eq_image(line,index):
    equation=re.sub(r'\\tag\{\d+\}','',line[2:-2]).strip()
    fig=plt.figure(figsize=(9,.58));fig.text(.5,.5,'$'+equation+'$',ha='center',va='center',fontsize=12)
    path=TMP/f'eq_{index}.png';fig.savefig(path,dpi=220,bbox_inches='tight',pad_inches=.08);plt.close(fig)
    from PIL import Image as PILImage
    im=PILImage.open(path);w,h=im.size
    width=min(470,w*72/220);return Image(str(path),width=width,height=width*h/w)
def main():
    lines=(ROOT/'paper.md').read_text(encoding='utf-8').splitlines()
    story=[]
    story.append(Spacer(1,60))
    story.append(Paragraph('LEAN SIX SIGMA<br/>FOR AI SYSTEMS',ParagraphStyle('Cover',fontName='SansBold',fontSize=29,leading=36,textColor=colors.HexColor('#18344d'))))
    story.append(Spacer(1,20))
    story.append(Paragraph('Statistical Process Control, Reliability,<br/>and Evidence-Gated Improvement',ParagraphStyle('CoverSub',fontName='Body',fontSize=18,leading=25)))
    story.append(Spacer(1,35))
    story.append(Paragraph('James Paul Jackson',ParagraphStyle('AuthorX',fontName='SansBold',fontSize=14,leading=20)))
    story.append(Paragraph('Independent researcher',styles['Main']))
    story.append(Spacer(1,24))
    story.append(Paragraph('VERSION 0.1.0  /  NOVEMBER 30, 2026',styles['Sub']))
    story.append(Paragraph('Research white paper',styles['Main']))
    story.append(Spacer(1,64))
    story.append(Paragraph('A statistically stable system can still fail its specifications.<br/>A benchmark improvement does not necessarily establish operational utility.',ParagraphStyle('Thesis',fontName='BodyItalic',fontSize=14,leading=21,textColor=colors.HexColor('#007e87'))))
    story.append(Spacer(1,30))
    story.append(Paragraph('Methodological synthesis and documentary case-study audit.<br/>Not externally peer reviewed.',styles['CaptionX']))
    story.append(PageBreak())
    i=next(i for i,l in enumerate(lines) if l=='### Abstract')
    eq=0;refs=False
    while i<len(lines):
        l=lines[i].strip()
        if not l:i+=1;continue
        if l.startswith('## '):
            title=l[3:];refs=title=='Bibliography'
            story.append(Paragraph(inline(title),styles['H']));i+=1;continue
        if l.startswith('### '):story.append(Paragraph(inline(l[4:]),styles['Sub']));i+=1;continue
        if l.startswith('$$'):
            eq+=1;image=eq_image(l,eq)
            number=Paragraph('('+str(eq)+')',styles['CellX'])
            table=Table([[image,number]],colWidths=[480,24]);table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0)]))
            story.extend([Spacer(1,4),table,Spacer(1,9)]);i+=1;continue
        if l.startswith('!['):
            path=re.search(r'\]\((.+)\)',l)[1]
            from PIL import Image as PILImage
            im=PILImage.open(ROOT/path);w,h=im.size
            story.extend([Spacer(1,6),Image(str(ROOT/path),width=504,height=504*h/w),Spacer(1,4)]);i+=1;continue
        if l.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                row=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[-: ]+',x or '-') for x in row):rows.append(row)
                i+=1
            data=[[Paragraph(inline(x),styles['CellX']) for x in row] for row in rows]
            widths=[80,212,212] if len(rows[0])==3 else [504/len(rows[0])]*len(rows[0])
            table=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8eff3')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.7,colors.HexColor('#18344d')),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#d4dde3')),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
            story.extend([table,Spacer(1,10)]);continue
        para=[l];i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r'^(##|\$\$|!\[|\|)',lines[i].strip()):para.append(lines[i].strip());i+=1
        text=' '.join(para)
        style=styles['RefX'] if refs else styles['CaptionX'] if text.startswith('**Figure') else styles['Main']
        story.append(Paragraph(inline(text),style))
    doc=SimpleDocTemplate(str(ROOT/'Lean_Six_Sigma_for_AI_Systems_v0.1.0.pdf'),pagesize=(612,792),rightMargin=54,leftMargin=54,topMargin=53,bottomMargin=55,title='LEAN SIX SIGMA FOR AI SYSTEMS',author='James Paul Jackson',subject='Statistical Process Control, Reliability, and Evidence-Gated Improvement')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print('PDF built')
if __name__=='__main__':main()
