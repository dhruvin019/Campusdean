"""Rebuilds D:/Office/campusdean-website. Edit content.py (text), extra.css or site.js, then run: python build.py"""
import re,shutil,sys
from pathlib import Path
from content import *
HERE=Path(__file__).parent; OUT=HERE.parent/'campusdean-website'; SRC=HERE.parent/'CAMPUSDEAN ERP Version 1.html'
src=SRC.read_text(encoding='utf-8')
for d in ('assets/css','assets/js','assets/img','modules','products'): (OUT/d).mkdir(parents=True,exist_ok=True)
for f in ('logo.jpg','icon.jpg'): shutil.copy(HERE/f,OUT/'assets/img'/f)
def w(p,t): (OUT/p).write_text(t,encoding='utf-8',newline='\n')
def one(s,a,b):
    if s.count(a)!=1: sys.exit(f'{s.count(a)} matches: {a[:80]}')
    return s.replace(a,b)
def cut(s,a,z,b):
    i=s.index(a); return s[:i]+b+s[s.index(z,i):]
esc=lambda t:t.replace('&','&amp;') if '&amp;' not in t else t

# ---- css / js reused from the approved single page
css=re.findall(r'<style[^>]*>(.*?)</style>',src,re.S)
w('assets/css/style.css',"\n".join(c.strip() for c in css)+(HERE/'extra.css').read_text(encoding='utf-8'))
js=re.findall(r'<script>(.*?)</script>',src,re.S); assert len(js)==2
demo=cut(js[0],'  /* ---------- modules','  /* ---------- tabs','')
demo=cut(demo,'  /* ---------- demo form','})();','')
demo=one(demo,"      document.getElementById(x.getAttribute('aria-controls')).hidden=!on;\n    });","      document.getElementById(x.getAttribute('aria-controls')).hidden=!on;\n    });\n    CDcount(document.getElementById(t.getAttribute('aria-controls')));")
demo=one(demo,"""<div class="track"><i class""","""<div class="track" data-track><i data-bar class""")
demo=one(demo,"""<b>'+c[1]+'%</b>""","""<b data-count>'+c[1]+'%</b>""")
demo=one(demo,"textContent='Present '+c+' of '+names.length","innerHTML='Present <span data-count>'+c+'</span> of <span data-count>'+names.length+'</span>'")
demo=one(demo,"textContent='Collected '+inr(paid)+' of '+inr(tot)","innerHTML='Collected <span data-count>'+inr(paid)+'</span> of <span data-count>'+inr(tot)+'</span>'")
demo=one(demo,"""<td class="n">'+inr""","""<td class="n" data-count>'+inr""")
demo=one(demo,"c.setAttribute('aria-pressed',c===b);}); drawFees();","c.setAttribute('aria-pressed',c===b);}); drawFees(); CDcount(document.getElementById('p-fee'));")
w('assets/js/demo.js',demo.strip()+'\n'); w('assets/js/hero.js',js[1].strip()+'\n'); shutil.copy(HERE/'site.js',OUT/'assets/js/site.js')

svg=lambda ic:f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{IC[ic]}"/></svg>'
CHEV='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg>'
ALL={m['slug']:m for m in MODS+PRODS}
url=lambda m:('products/' if m['group']=='p' else 'modules/')+m['slug']+'.html'
MENU=[('Home','index.html',None),
 ('Company','company.html',[('About us','company.html'),('Clients and testimonials','clients.html'),('Careers','careers.html'),('FAQ','faq.html')]),
 ('Modules','modules.html',[(m['name'],url(m)) for m in MODS]),
 ('Products','products.html',[(m['name'],url(m)) for m in PRODS]+[('Mobile Apps','modules.html#apps')]),
 ('Live demo','index.html#live',None),('Contact','contact.html',None)]
def nav(r,path):
    o=''
    sec={'modules':'modules.html','products':'products.html'}.get(path.split('/')[0],path)
    if path in('clients.html','careers.html','faq.html'): sec='company.html'
    for n,u,sub in MENU:
        cur=' aria-current="page"' if u==path else ' aria-current="true"' if u==sec else ''
        a=f'<a href="{r}{u}"{cur}>{n}</a>'
        if sub: o+=f'<li class="has">{a}<button class="chev" type="button" aria-expanded="false" aria-label="{n} menu">{CHEV}</button><div class="drop{" mega" if len(sub)>8 else ""}">'+''.join(f'<a href="{r}{x}">{esc(t)}</a>' for t,x in sub)+'</div></li>\n'
        else: o+=f'<li>{a}</li>\n'
    return f'''<nav class="nav" aria-label="Main">
  <div class="wrap">
    <a class="brand" href="{r}index.html"><img src="{r}assets/img/logo.jpg" width="250" height="40" alt="CAMPUSDEAN"></a>
    <ul>
{o}    </ul>
    <a class="btn btn-primary" href="{r}contact.html#demo">Request a demo</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-label="Menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</nav>'''
def foot(r):
    li=lambda L:''.join(f'<li><a href="{r if not u.startswith("http") else ""}{u}">{esc(t)}</a></li>' for t,u in L)
    pick=['admission-management','fee-collection','student-attendance','examination-management','school-transport','timetable']
    return f'''<footer>
  <div class="wrap foot-grid">
    <div><img src="{r}assets/img/logo.jpg" width="250" height="40" alt="CAMPUSDEAN"><p>A simple and affordable school management software for schools, colleges, tuition classes and institutions.</p>
      <ul class="contact"><li><b>Sales</b> <a href="tel:+919228282856">+91 92 28 28 28 56</a></li><li><b>Support</b> <a href="tel:+917574865271">+91 75748 65271</a></li><li><b>Email</b> <a href="mailto:info@campusdean.com">info@campusdean.com</a></li></ul></div>
    <div><h2>Company</h2><ul>{li([('About us','company.html'),('Clients','clients.html'),('Careers','careers.html'),('FAQ','faq.html'),('Contact','contact.html'),('Privacy policy','https://campusdean.com/privacy-policy/')])}</ul></div>
    <div><h2>Modules</h2><ul>{li([(ALL[s]['name'],url(ALL[s])) for s in pick]+[('All modules','modules.html')])}</ul></div>
    <div><h2>Products</h2><ul>{li([(m['name'],url(m)) for m in PRODS]+[('Mobile Apps','modules.html#apps')])}</ul></div>
  </div>
  <div class="wrap foot-end"><span>© Unnati Informatics LLP, Ahmedabad</span><span><a href="https://www.facebook.com/Campusdean.schoolmanagamentsoftware/">Facebook</a> · <a href="https://www.instagram.com/campusdean_software/">Instagram</a> · <a href="https://www.linkedin.com/company/campusdean-erp-software/">LinkedIn</a> · <a href="https://www.youtube.com/@campusdeanschoolerp">YouTube</a></span></div>
</footer>'''
FONT=re.search(r'<link rel="stylesheet"[^>]+>',src).group(0)
def page(path,title,desc,body,scripts=()):
    r='../'*path.count('/')
    sc=''.join(f'<script src="{r}assets/js/{s}.js"></script>\n' for s in (*scripts,'site'))
    w(path,f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="icon" href="{r}assets/img/icon.jpg">
{FONT}
<link rel="stylesheet" href="{r}assets/css/style.css">
</head>
<body style="margin:0">
{nav(r,path)}
{body.replace('@/',r)}
{foot(r)}
{sc}</body>
</html>
''')
def head(crumbs,eyebrow,h1,lead,right='',cta=True):
    c=' / '.join(f'<a href="@/{u}">{t}</a>' if u else f'<span>{esc(t)}</span>' for t,u in crumbs)
    b='<div class="sec-cta"><a class="btn btn-primary sx-cta" href="@/contact.html#demo">Request a free demo</a><a class="btn sx-btn2" href="tel:+919228282856">Call +91 92 28 28 28 56</a></div>' if cta else ''
    inner=f'<div><div class="crumbs">{c}</div><span class="eyebrow">{esc(eyebrow)}</span><h1>{esc(h1)}</h1><p class="lede">{esc(lead)}</p>{b}</div>'
    return f'<header class="ph-hero"><div class="wrap{" split" if right else ""}">{inner}{right}</div></header>'
def screen(m):
    return f'''<div class="scr" role="group" aria-label="Sample {esc(m['name'])} screen"><div class="scr-top"><img src="@/assets/img/icon.jpg" alt=""><span>{esc(m['name'])}</span><em>Sample data</em></div><div class="scr-k">{''.join(f'<div><small>{a}</small><b data-count>{b}</b></div>' for a,b in m['kpi'])}</div>{''.join(f'<div class="scr-r"><span>{a}</span><div data-track><i data-bar style="width:{b}%"></i></div><b data-count>{b}%</b></div>' for a,b in m['rows'])}</div>'''
card=lambda m,r='@/':f'<a class="mod" href="{r}{url(m)}">{svg(m["ic"])}<h3>{esc(m["name"])}</h3><p>{esc(m["short"])}</p><small>{esc(m["tag"])}</small></a>'
cards=lambda L:'<div class="mods">'+''.join(card(m) for m in L)+'</div>'
sec=lambda e,h,p,b,cls='',id='':f'<section{" class=band" if cls else ""}{f" id={id}" if id else ""}><div class="wrap"><div class="sec-head"><span class="eyebrow">{e}</span><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>{b}</div></section>'
three=lambda L:'<div class="three">'+''.join(f'<div class="box"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a,b in L)+'</div>'
ticks=lambda L,g=' grid':f'<ul class="ticks{g}">'+''.join(f'<li>{esc(x)}</li>' for x in L)+'</ul>'
CTA='<section class="cta-band"><div class="wrap"><div><h2>See CAMPUSDEAN at work in your school.</h2><p>Request a free demo, then try the ERP free for 1 month.</p></div><a class="btn" href="@/contact.html#demo">Request a free demo</a></div></section>'
STATS=re.search(r'<section class="band" style="padding-block:34px">.*?</section>',src,re.S).group(0)
STATS=re.sub(r'<b>([^<]+)</b>',r'<b data-count>\1</b>',STATS)
quotes='<div class="quotes">'+''.join(f'<figure class="quote"><blockquote>“{q}”</blockquote><figcaption>{n}</figcaption></figure>' for q,n in TESTI)+'</div>'
def region(c):
    for k in ('Ahmedabad','Gandhinagar','Surat','Banaskantha'):
        if c.endswith(k): return k
    if c.endswith(('Vapi','Valsad')): return 'Vapi and Valsad'
    return 'Outside Gujarat' if c.endswith(('Madhya Pradesh','Mumbai','Assam','Arunachal Pradesh','Imphal','Daman')) else 'Rest of Gujarat'
CL=[x.split('|') for x in CLIENTS]
clients=lambda L:''.join(f'<li data-r="{region(c)}"><b>{n}</b><span>{c}</span></li>' for n,c in L)
faq=lambda L:'<div class="faq">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in L)+'</div>'
def form(extra):
    f=lambda i,l,a:f'<label for="{i}">{l}<input id="{i}" data-label="{l}" {a}></label>'
    s=lambda i,l,o:f'<label for="{i}">{l}<select id="{i}" data-label="{l}">'+''.join(f'<option>{x}</option>' for x in o)+'</select></label>'
    return '<form data-demo novalidate>'+f('f-name','Your name','required autocomplete="name"')+f('f-phone','Phone number','required type="tel" autocomplete="tel"')+f('f-school','School name','required placeholder="Your school or institution"')+s('f-board','Board',['CBSE','ICSE','Gujarat State Board','Other state board','Not applicable'])+s('f-size','Number of students',['Under 500','500 to 1,500','1,500 to 3,000','Over 3,000'])+(('<label for="f-msg">Message<textarea id="f-msg" data-label="Message"></textarea></label>') if extra else '')+'<button class="btn btn-primary" type="submit" style="justify-content:center">Request demo</button><p class="msg" aria-live="polite"></p><p class="hint">Submitting opens your email app with the request addressed to info@campusdean.com.</p></form>'

# ---- home: approved page body plus new sections
h=src[src.index('<div class="sx-track"'):src.index('<footer>')]
h=re.sub(r'<img src="data:image/jpeg[^"]+"','<img src="@/assets/img/icon.jpg"',h)
for a,b in [('<small>1,399 students</small>','<small data-to="1399" data-suf=" students">1,399 students</small>'),
  ('<small>94.2% present today</small>','<small data-to="94.2" data-dec="1" data-suf="% present today">94.2% present today</small>'),
  ('<small>₹12.4L collected</small>','<small data-to="12.4" data-dec="1" data-pre="₹" data-suf="L collected">₹12.4L collected</small>'),
  ('<small>86 staff members</small>','<small data-to="86" data-suf=" staff members">86 staff members</small>'),
  ('<p>Fee received, ₹8,500</p>','<p data-to="8500" data-pre="Fee received, ₹">Fee received, ₹8,500</p>'),
  ('<b>96%</b>','<b data-count>96%</b>'),('<b>6 min</b>','<b data-count>6 min</b>'),('<b id="pfee">','<b id="pfee" data-count>'),
  ('<div class="mods" id="mods"></div>',cards(MODS[:15])[:-6]+'<a class="mod" href="@/modules.html#apps">'+svg('app')+'<h3>Mobile Apps</h3><p>Separate apps for management, teachers and parents, for access anytime, anywhere.</p><small>Management, Teacher, Parent</small></a></div>')]: h=one(h,a,b)
h=re.sub(r'(<div class="kpi"><span>[^<]+</span><b)>',r'\1 data-count>',h)
h=one(h,re.search(r'<section class="band" style="padding-block:34px">.*?</section>',h,re.S).group(0),STATS)
h=cut(h,'    <form id="demoform"','  </div>\n</section>',form(False)+'\n')
adv=[('For the school',['Easy data management','Automated and manual timetables','Alumni management','Complete student lifecycle','Simple transport management','Integrated payment gateways']),
('For teachers',['Seamless exam marks entry','Online homework assignment','Lecture access anytime','Automated timetable management','Student progress and behaviour tracking','Efficient attendance management']),
('For parents',['Convenient online fee payment','Study material and homework downloads','Daily attendance tracking','Several children in one app','Instant report card access','Real-time alerts and bus tracking'])]
ADV='<div class="three">'+''.join(f'<div class="box"><h3>{a}</h3>{ticks(l,"")}</div>' for a,l in adv)+'</div>'
apps=[m for m in MODS if m['group']==P]
APPS='<div class="three">'+''.join(f'<a class="mod" href="@/{url(m)}">{svg("app")}<h3>{m["name"]}</h3><p>{m["short"]}</p><small>{m["tag"]}</small></a>' for m in apps)+'</div>'
PLAY='<div class="sec-cta"><a class="btn btn-ghost" href="https://play.google.com/store/apps/developer?id=campusdean">Get the apps on Google Play</a></div>'
new=sec('Advantages','Something better for everyone at school.','',ADV,1,'advantages')+sec('Mobile apps','Three apps, one connected school.','Announcements, attendance, homework and results reach the right people the moment they are ready.',APPS+PLAY)+sec('Clients','Trusted by schools across India.','',quotes+'<ul class="clients" style="margin-top:24px">'+clients(CL[:8])+'</ul><div class="sec-cta"><a class="btn btn-ghost" href="@/clients.html">See more clients</a></div>',1,'clients')+sec('FAQ','Questions schools ask us.','',faq(FAQ[:5])+'<div class="sec-cta"><a class="btn btn-ghost" href="@/faq.html">All questions</a></div>')
h=one(h,'<section class="band" id="rollout">',new+'\n<section class="band" id="rollout">')
page('index.html','CAMPUSDEAN | School Management Software in India','CAMPUSDEAN is a school management software for admissions, fees, attendance, exams, transport and communication, with apps for management, teachers and parents.',h,('demo','hero'))

# ---- modules and products
for m in MODS+PRODS:
    prod=m['group']=='p'; par=('Products','products.html') if prod else ('Modules','modules.html')
    b=head([('Home','index.html'),par,(m['name'],None)],m['name'],m['h1'],m['lead'],screen(m))
    b+=sec('Features',f'What you can do with {esc(m["name"])}.','',ticks(m['feats']))+sec('Benefits','Why schools use it.','',three(m['high']),1)
    b+=sec('Works well with','Connected to the rest of your ERP.','',cards([ALL[s] for s in m['rel']]))+CTA
    page(url(m),f'{m["h1"]} | CAMPUSDEAN',m['short'],b)
grp=lambda g:[m for m in MODS if m['group']==g]
b=head([('Home','index.html'),('Modules',None)],'Modules','School management software modules','CAMPUSDEAN brings student data, academics, finance and communication together. Choose a module to see its features.',screen(dict(name='CAMPUSDEAN ERP',kpi=[('Modules','18'),('Students','1,399'),('Staff','86')],rows=[('Attendance',94),('Fees',72),('Results',88),('Transport',81)])))
for i,(g,e,t,id) in enumerate([(S,'Students','Students and admissions.','students'),(A,'Academics','Attendance, exams and classes.','academics'),(O,'Operations','Office, finance and facilities.','operations'),(P,'Mobile apps','Apps for management, teachers and parents.','apps')]): b+=sec(e,t,'',cards(grp(g)),i%2,id)
page('modules.html','School ERP modules | CAMPUSDEAN','All CAMPUSDEAN modules: admissions, fees, attendance, exams, transport, timetable, HR, library, hostel, inventory and mobile apps.',b+CTA)
b=head([('Home','index.html'),('Products',None)],'Products','Products that integrate with your school ERP','Bulk SMS, biometric attendance, OMR checking and mobile apps, all connected to CAMPUSDEAN.')
b+=sec('Integrations','Add what your school needs.','',cards(PRODS+[dict(apps[2],name='Mobile Apps',short='Apps for management, teachers and parents, connected to the ERP.',tag='Management, Teacher, Parent')]).replace('modules/parent-app.html','modules.html#apps'))
page('products.html','School ERP products and integrations | CAMPUSDEAN','Bulk SMS, biometric attendance system, OMR sheet software and mobile apps that integrate with CAMPUSDEAN.',b+CTA)

# ---- company, clients, faq, careers, contact
b=head([('Home','index.html'),('Company',None)],'Unnati Informatics LLP','Innovating education through technology since 2005','CAMPUSDEAN is the flagship product of Unnati Informatics LLP, an IT solutions company in Ahmedabad with a strong focus on education.')+STATS
b+=sec('Who we are','Built for schools, by a team that knows them.','',three([('Our company','Founded in 2005, Unnati Informatics LLP develops customised software for schools, colleges, universities and academies.'),('Our mission','To be the go-to technology partner for educational institutions in India and globally, with quality-driven, timely and affordable IT services.'),('Our leadership','Co-founder and strategic promoter Mayank Kumar has led project development and strategic planning since the early days.')]))
b+=sec('What sets us apart','A customer-first approach.','',ticks(['Customer-first in every engagement','Fully customisable ERP solutions','Quality, reliability and service','Continuous improvement','Latest tools and technologies','Cost-effective, innovative solutions']),1)
b+=sec('Our team','The people behind CAMPUSDEAN.','',ticks(['Visionary innovators','Project managers','Software developers','Functional consultants','Technical support specialists','UI/UX designers']))
b+=sec('Services','More from Unnati Informatics.','',ticks(['Customised software development','Mobile application development','Web portal development','Dynamic website design and development','Web and software solutions','Software testing service','Infrastructure support','Graphics solutions','Content writing and presentations']),1)
page('company.html','About us | CAMPUSDEAN by Unnati Informatics LLP','Unnati Informatics LLP, Ahmedabad, has been developing technology for education since 2005. CAMPUSDEAN is its flagship school management software.',b+CTA)
regs=['All']+[r for r in ('Ahmedabad','Gandhinagar','Surat','Banaskantha','Vapi and Valsad','Rest of Gujarat','Outside Gujarat')]
b=head([('Home','index.html'),('Company','company.html'),('Clients',None)],'Clients','Over 1,200 clients use CAMPUSDEAN','Schools, colleges and groups of institutions across India. Here are some of them.')+STATS
b+=sec('Client list','Find a school near you.','',f'<div class="filters"><input id="cq" type="search" aria-label="Search clients" placeholder="Search by school or city"><div class="chips" id="cchips">'+''.join(f'<button class="chip" type="button" data-r="{r}" aria-pressed="{str(r=="All").lower()}">{r}</button>' for r in regs)+f'</div></div><ul class="clients" id="clist">{clients(CL)}</ul><p class="hint" id="cnone" hidden>No match in this list. Call us on +91 92 28 28 28 56 to ask about schools in your area.</p>')
b+=sec('Testimonials','What clients say.','',quotes,1)
page('clients.html','Clients and testimonials | CAMPUSDEAN','Schools, colleges and institutions that use CAMPUSDEAN school management software, and what they say about it.',b+CTA)
page('faq.html','Frequently asked questions | CAMPUSDEAN','Answers about CAMPUSDEAN school ERP: free trial, mobile apps, fee payment, biometric attendance, report cards and support.',head([('Home','index.html'),('Company','company.html'),('FAQ',None)],'FAQ','Frequently asked questions','Quick answers about CAMPUSDEAN, from the free trial to daily support.',cta=False)+f'<section><div class="wrap">{faq(FAQ)}</div></section>'+CTA)
jobs=''.join(f'<div class="box job"><div><h3>{t}</h3><p><b>Experience:</b> {x}<br><b>Type:</b> {k}</p><p style="margin-top:12px">{d}</p><a class="btn btn-primary" href="mailto:info@campusdean.com?subject={"Application: "+t}">Apply by email</a></div><div><b>What you will need</b>{ticks(l,"")}</div></div>'.replace('Application: '+t,'Application%20-%20'+t.replace(' ','%20').replace('/','%2F')) for t,x,k,d,l in JOBS)
page('careers.html','Careers | CAMPUSDEAN','Join the CAMPUSDEAN team at Unnati Informatics LLP, Ahmedabad. See current openings.',head([('Home','index.html'),('Company','company.html'),('Careers',None)],'Careers','Help transform education through technology','We look for driven people who want to simplify school operations and improve learning across India and beyond.',cta=False)+sec('Open positions','Current openings.','',jobs))
off=[('Head office, Ahmedabad','28, Malay Bunglows, Nr. Anurag Bunglows, Science City Road, Sola, Ahmedabad 380060, Gujarat','+91 92 28 28 28 56'),('Branch office, Ahmedabad','A-805 Shapath Hexa, opp. Kargil Petrol Pump, above Audi Showroom, S.G Highway, Sola, Ahmedabad 380060','+91 92 28 28 28 56'),('Kanpur, Uttar Pradesh','126/10, R Block, Govind Nagar, Kanpur. Contact: Adhunik Singh','+91 86044 10321'),('Noida and Delhi','6 Avenue Gaur City 2, Greater Noida West. Contact: Anuj Kakkar','+91 80761 60815'),('Surat','Megabytes Computers, 100-102 Anjaliputra Apt., near Dena Bank, Main Road, Udhna, Surat 394210','+91 94271 11025')]
offs='<div class="three">'+''.join(f'<div class="box"><h3>{a}</h3><p>{d}</p><p style="margin-top:10px"><a href="tel:{t.replace(" ","")}">{t}</a></p></div>' for a,d,t in off)+'</div>'
b=head([('Home','index.html'),('Contact',None)],'Contact','Talk to the CAMPUSDEAN team','For a demo, technical support or a general question, we are here Monday to Saturday, 9:00 a.m. to 6:00 p.m.',cta=False)
b+=f'''<section id="demo"><div class="wrap demo"><div><span class="eyebrow">Free demo</span><h2>Request a free demo.</h2><p class="lede">Tell us about your school and our sales team will take you through the software. You can then try it free for 1 month.</p><ul class="contact"><li><b>Sales</b> <a href="tel:+919228282856">+91 92 28 28 28 56</a></li><li><b>Support</b> <a href="tel:+917574865271">+91 75748 65271</a></li><li><b>Email</b> <a href="mailto:info@campusdean.com">info@campusdean.com</a></li><li><a href="https://campusdean.com/wp-content/uploads/2026/04/CAMPUSDEAN-School-ERP-Brochure.pdf">Download brochure</a></li></ul></div>{form(True)}</div></section>'''+sec('Offices','Find us near you.','',offs,1)
page('contact.html','Contact | CAMPUSDEAN','Contact CAMPUSDEAN for a free school ERP demo, sales or support. Offices in Ahmedabad, Kanpur, Noida and Surat.',b)

# ---- link check
from urllib.parse import unquote
bad=0; files=list(OUT.rglob('*.html'))
for f in files:
    t=f.read_text(encoding='utf-8')
    if '@/' in t: print('unresolved @/',f); bad+=1
    for u in re.findall(r'(?:href|src)="([^"]+)"',t):
        if re.match(r'https?:|tel:|mailto:|data:',u): continue
        p,_,a=u.partition('#'); g=(f.parent/unquote(p)).resolve() if p else f
        if not g.exists() or (a and not re.search(rf'id="?{a}[" >]',g.read_text(encoding='utf-8'))): print('BROKEN',f.name,u); bad+=1
print(len(files),'pages,',bad,'problems')
