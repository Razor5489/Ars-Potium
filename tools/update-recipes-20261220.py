"""Update the two game recipes and render book pages with fixed typography.
Run from the repository root. Requires Pillow and Inkscape.
"""
import json,re,html,subprocess,tempfile,xml.etree.ElementTree as ET
from pathlib import Path
from PIL import ImageFont, Image
V=Path('viewer'); target=V/'book-content.html'; source=target.read_text(); pattern=r'(<script id="book-data" type="application/json">)(.*?)(</script>)'; d=json.loads(re.search(pattern,source,re.S)[2]); pages=d['pages']; changed=[]
def replace(i,a,b): pages[i]['text']=pages[i]['text'].replace(a,b)
for p in pages: p['text']=p['text'].replace('Protezione e antidoti','Antidoti e precisione').replace('Praesidia et Antidota','Antidota et Diligentia').replace('Specificità, protezione, gesto magico.','Specificità, ordine e mescolamento.')
for p in pages:
 if 'title' in p:p['title']=p['title'].replace('Protezione e antidoti','Antidoti e precisione')
for c in d['chapters']: c['title']=c['title'].replace('Protezione e antidoti','Antidoti e precisione')
replace(3,'Abilità 25 / Wiggenweld Concentrata','Abilità non indicata / Scintilla di Polvere Stellata')
pages[37]['text']='''ARS POTIONUM
ANNO 5
Le preparazioni composte
Più fasi, un solo metodo
Il quinto anno richiede di leggere una ricetta come una successione di fasi, mantenendo intatti tutti i comandi. Cambiare fuoco o senso di mescolamento segna un passaggio che lo studente deve saper anticipare.
La Scintilla di Polvere Stellata
La formula mantiene il fuoco basso e prevede due aggiunte separate di Assenzio. Dopo la prima si mescola in senso orario; dopo la seconda in senso antiorario. Solo allora entra il Frammento di Pietra Lunare, seguito dall’attesa di 9–20 secondi. Non è previsto un gesto di bacchetta.
Sequenze termiche diverse
Ossofast passa dal fuoco alto a quello basso; Maxima compie il percorso inverso. Il cambio deve essere ricordato insieme alla sua posizione: dopo il secondo mescolamento in Ossofast, prima delle Uova di Doxy nella Maxima.
Competenza medimagica
Il caso di Ossofast permette di distinguere preparazione e impiego. Un prodotto associato alla cura non è una licenza per diagnosticare o intervenire in qualsiasi situazione. Il corso valuta la formula; l’utilizzo segue la competenza e le regole previste nella finzione.
Esercitazione
Ricostruire gli undici passaggi della Scintilla di Polvere Stellata, distinguendo le due aggiunte di Assenzio e i rispettivi mescolamenti. Confrontare poi le fasi di fiamma di Ossofast e Maxima. La suddivisione in fasi serve a studiare, non ad abbreviare il procedimento.
«La padronanza non consiste nel fare più in fretta, ma nel sapere quale precisione richiede ogni istante.»
MANUALE DIDATTICO DI POZIONI
22'''
ing=[('Acqua Distillata','1'),('Assenzio','2'),('Frammento di Pietra Lunare','1'),('Boccetta Vuota','1')]
steps=['Aggiungi Acqua Distillata','Imposta il fuoco basso','Aggiungi Assenzio','Mescola in senso orario','Aggiungi Assenzio','Mescola in senso antiorario','Aggiungi Frammento di Pietra Lunare','Attendi 9–20 secondi','Spegni il fuoco','Aggiungi Boccetta Vuota','Imbottiglia']
intro='Due aggiunte separate di Assenzio, due versi di mescolamento e un Frammento di Pietra Lunare. Abilità minima, resa ed effetti non sono specificati nella ricetta disponibile.'
check='Il Frammento di Pietra Lunare entra dopo il mescolamento antiorario. L’attesa di 9–20 secondi precede lo spegnimento del fuoco; la boccetta si aggiunge prima di imbottigliare.'
question='Quale mescolamento segue ciascuna delle due aggiunte di Assenzio?'
pages[38]['text']='\n'.join(['ARS POTIONUM','ANNO 5 · RICETTARIO','Scintilla di Polvere Stellata','Calderone di peltro / Scheda 10','FORMULA DIDATTICA · PRATICA CON AUTORIZZAZIONE',intro,'Ingredienti e contenitori','Unità di gioco']+[v for row in ing for v in row]+['Procedimento']+[v for n,t in enumerate(steps,1) for v in [f'{n:02}',t]]+['Punto di controllo',check,'Domanda di ripasso. '+question,'MANUALE DIDATTICO DI POZIONI','23'])
replace(58,'Assenzio\n12, 14','Assenzio\n10, 12, 14');replace(58,'Foglie di Dittamo\n01, 05, 10','Foglie di Dittamo\n01, 05\nFrammento di Pietra Lunare\n10')
replace(59,'Tentacoli di Murtlap\n01, 10','Tentacoli di Murtlap\n01');replace(59,'Uovo di Runespoor\n10, 16, 17','Uovo di Runespoor\n16, 17')
replace(60,'In che cosa la Wiggenweld Concentrata differisce dalla formula base?','Quale mescolamento segue ciascuna aggiunta di Assenzio nella Scintilla di Polvere Stellata?')
pages[61]['text']=re.sub(r'8\. Cambiano dosi,.*?gesto magico\.', '8. Dopo la prima aggiunta si mescola in senso orario; dopo la seconda in senso antiorario.',pages[61]['text'],flags=re.S)
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'; SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
class Page:
 def __init__(self,title,subtitle,header,folio):
  self.a=['<svg xmlns="http://www.w3.org/2000/svg" width="1608" height="2274" viewBox="0 0 1608 2274">','<rect width="1608" height="2274" fill="#f8f4e8"/>']; self.y=440
  self.t('ARS POTIONUM',145,103,19,color='#585c4e');self.t(header,1463,103,19,color='#585c4e',anchor='end');self.line(133)
  size=67.5
  if self.width(title,size,True)>1318: size=62
  self.t(title,145,281,size,True,color='#234638');self.t(subtitle,145,358,32.4,color='#7b8174')
  self.line(2142);self.t('ARS POTIONUM · HOGWARTS · MDCCC',145,2185,18.9,color='#585c4e');self.t(folio,1463,2185,18,anchor='end')
 def width(self,s,size,bold=False,sans=False):
  f=SANS if sans else SERIF
  if bold:f=f.replace('.ttf','-Bold.ttf')
  return ImageFont.truetype(f,round(size*4)).getlength(s)/4
 def t(self,s,x,y,size=27,bold=False,sans=False,color='#3e4538',anchor='start'):
  assert y<2100 or y==2185, (s,y)
  self.a.append(f'<text x="{x}" y="{y}" font-family="DejaVu {"Sans" if sans else "Serif"}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}" text-anchor="{anchor}">{html.escape(str(s))}</text>')
 def line(self,y):self.a.append(f'<path d="M145 {y}H1463" stroke="#9b823e" stroke-width="1.5"/>')
 def para(self,s,size=27,sans=False,color='#3e4538',gap=28):
  words=s.split();cur=''
  for w in words:
   if self.width((cur+' '+w).strip(),size,sans=sans)>1318:
    self.t(cur,145,self.y,size,sans=sans,color=color);self.y+=size*1.38;cur=w
   else:cur=(cur+' '+w).strip()
  if cur:self.t(cur,145,self.y,size,sans=sans,color=color);self.y+=size*1.38
  self.y+=gap
 def heading(self,s):self.y+=12;self.t(s,145,self.y,29.7,True,True,color='#234638');self.y+=56
 def table(self,rows,labels=('Ingredienti e contenitori','Unità di gioco'),split=1195,size=25.65,rowheight=56):
  self.a.append(f'<rect x="145" y="{self.y-32}" width="1318" height="48" fill="#2a5143"/>');self.t(labels[0],167,self.y,size,True,True,'#f8f4e8');self.t(labels[1],split,self.y,size,True,True,'#f8f4e8');self.y+=56
  for a,b in rows:
   self.t(a,167,self.y,size,sans=True);self.t(b,split,self.y,size,sans=True);self.y+=rowheight
  self.y+=28
 def save(self,i,folio):
  path=V/f'pages/revised-20261220-{folio}.svg';path.write_text('\n'.join(self.a+['</svg>']))
  with tempfile.TemporaryDirectory() as tmp:
   png=Path(tmp)/'page.png';subprocess.run(['inkscape',str(path),f'--export-filename={png}'],check=True,capture_output=True)
   output=path.with_suffix('.webp');Image.open(png).convert('RGB').save(output,quality=94,method=6)
  pages[i]['image']=str(output.relative_to(V));changed.extend([str(path),str(output)])
def generic(i,heads):
 lines=pages[i]['text'].splitlines();p=Page(lines[2],lines[3],lines[1],lines[-1]);buf=[]
 for l in lines[4:-2]:
  if l in heads:
   if buf:p.para(' '.join(buf));buf=[]
   p.heading(l)
  elif l.startswith('«'):
   if buf:p.para(' '.join(buf));buf=[]
   p.para(l,25,color='#737969')
  else:buf.append(l)
 if buf:p.para(' '.join(buf))
 p.save(i,lines[-1])
generic(32,['Antidoto comune e antidoto specifico','Studio dei veleni','La Brezza del Grifone','Esercitazione'])
generic(37,['La Scintilla di Polvere Stellata','Sequenze termiche diverse','Competenza medimagica','Esercitazione'])
generic(60,['Primo e secondo anno','Terzo e quarto anno','Quinto anno','Sesto e settimo anno','Responsabilità','Criteri di valutazione'])
generic(61,['Risposte 1-5','Risposte 6-10','Risposte 11-14','Risposte 15-17','Errore che richiede un chiarimento immediato'])
def recipe(i,title,year,folio,sheet,ingredients,actions,description,control,q):
 p=Page(title,f'Calderone di peltro / Scheda {sheet}',f'ANNUS {year} · FORMULARIUM',folio)
 p.para('FORMULA DIDATTICA · PRATICA CON AUTORIZZAZIONE',21.6,color='#737969',gap=24)
 p.para(description,25.65,gap=34);p.table(ingredients);p.heading('Procedimento')
 for n,s in enumerate(actions,1):p.t(f'{n:02}',145,p.y,23,sans=True,color='#737969');p.t(s,218,p.y,29.7);p.y+=37.4
 p.y+=34;p.heading('Punto di controllo');p.para(control,29.7,gap=24);p.para('Domanda di ripasso. '+q,22,sans=True,color='#737969');p.save(i,folio)
recipe(38,'Scintilla di Polvere Stellata','V','23','10',ing,steps,intro,check,question)
bsteps=['Aggiungi Acqua Distillata','Imposta il fuoco alto','Aggiungi Cavolo Cinese Mordace','Aggiungi Ali di Cavalluccio','Aggiungi Ali di Cavalluccio','Mescola in senso antiorario','Aggiungi Acqua Distillata','Mescola in senso orario','Attendi 6–15 secondi','Spegni il fuoco','Aggiungi Boccetta Vuota','Aggiungi Boccetta Vuota','Imbottiglia']
recipe(34,'Brezza del Grifone','IV','21','09',[('Acqua Distillata','2'),('Cavolo Cinese Mordace','1'),('Ali di Cavalluccio','2'),('Boccetta Vuota','2')],bsteps,'La preparazione richiede due aggiunte d’acqua in momenti distinti e un cambio del senso di mescolamento. Abilità minima, resa ed effetti non sono specificati nella ricetta disponibile.','La seconda unità d’acqua entra dopo il mescolamento antiorario. Segue un mescolamento orario, quindi l’attesa di 6–15 secondi. Le due boccette vanno aggiunte con due azioni separate prima di imbottigliare.','In quali due passaggi viene aggiunta l’Acqua Distillata?')
for i in [58,59]:
 lines=pages[i]['text'].splitlines();end=lines.index('Leggere i rinvii' if i==58 else 'Materiali simili non sono sostituibili');body=lines[6:end];body=[x for x in body if x!='17'];body=[x+' 17' if x.endswith('16,') else x for x in body];rows=list(zip(body[::2],body[1::2]));p=Page(lines[2],lines[3],lines[1],lines[-1]);p.table(rows,('Ingrediente / contenitore','Schede'),split=800,size=23,rowheight=58)
 # The long all-recipe references use a concise, exact range.
 for j in range(len(p.a)):p.a[j]=p.a[j].replace('01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17','01–17')
 p.heading(lines[end]);rest=' '.join(lines[end+1:-2]);
 if 'Nomenclatura del gioco' in rest:
  a,b=rest.split('Nomenclatura del gioco');p.para(a);p.heading('Nomenclatura del gioco');p.para(b)
 else:p.para(rest)
 p.save(i,lines[-1])
# Course grid: one consistent sans-serif table, retaining all original requirements.
lines=pages[3]['text'].splitlines();p=Page(lines[2],lines[3],lines[1],'04');p.a.append('<rect x="145" y="408" width="1318" height="48" fill="#2a5143"/>')
for x,s in [(165,'Anno'),(280,'Abilità'),(505,'Preparazione'),(1370,'Pag.')]:p.t(s,x,440,23,True,True,'#f8f4e8')
p.y=503
for l in lines[4:21]:
 m=re.fullmatch(r'Anno (\d) / Abilità (.*?) / (.*?) / Pagina (\d+)',l);assert m,l
 for x,s in zip([165,280,505,1370],m.groups()):p.t(s,x,p.y,23,sans=True)
 p.y+=64
p.y+=34;p.para(lines[21],25);p.save(3,'04')
# Index page, including the renamed fourth year.
lines=pages[2]['text'].splitlines();p=Page(lines[2],lines[3],lines[1],'03')
for l in lines[4:-2]:p.para(l,25.65,gap=23)
p.save(2,'03')
# Existing divider and plate keep their original decoration and illustration.
for name in ['pages/page-28.svg','illustrations/plate-IV.svg']:
 f=V/name;s=f.read_text().replace('Protezione e antidoti','Antidoti e precisione').replace('Praesidia et Antidota','Antidota et Diligentia').replace('Specificità, protezione, gesto magico.','Specificità, ordine e mescolamento.');f.write_text(s);changed.append(str(f))
pages[30]['image']='pages/page-28.svg?v=20261220';pages[31]['image']='illustrations/plate-IV.svg?v=20261220'
payload=json.dumps(d,ensure_ascii=False,separators=(',',':'));target.write_text(re.sub(pattern,lambda m:m[1]+payload+m[3],source,flags=re.S));(V/'book-data.json').write_text(payload);changed.extend([str(target),str(V/'book-data.json')])
for f in [Path('index.html'),V/'ars-potionum-viewer.html']:
 s=f.read_text();s=re.sub(r'(ars-potionum-viewer\.html|book-content\.html)(?:\?v=[^"\s<]+)?',r'\1?v=20261220-stellata',s);f.write_text(s);changed.append(str(f))
changed.append('tools/update-recipes-20261220.py');Path('/tmp/ars-changed.json').write_text(json.dumps(changed));print('\n'.join(changed))
