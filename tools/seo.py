import re, os, json, glob, html, datetime
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SITE='https://redseal.life'

ALT = {
'2026-03-14-log-002-1':'Van de Stadt Design 260, Seal 36: sail plan, profile and deck layout, with steel hull, 9.25 tonnes displacement, centre cockpit and ocean capable noted',
'2026-03-14-log-002-2':'A Seal 36 sailing close-hauled under main and genoa in a grey sea, a Dutch flag at the stern',
'2026-03-21-log-003-1':'The bow of SEAL, a white steel Seal 36, with her anchor in the bow roller and the forestays above',
'2026-03-24-log-005-1':'A man in a red jacket and red hat crouching at the mast, coiling a halyard before the haul-out in Flensburg',
'2026-03-24-log-005-2':'SEAL, the white steel Seal 36, moored in Flensburg harbour before the haul-out',
'2026-03-24-log-005-3':'SEAL alongside a pontoon in Flensburg, the town and a church spire behind her',
'2026-03-24-log-005-5':'A man in a woollen hat and blue overalls leans by a red shed with a sign about using the slipway at your own risk',
'2026-03-24-log-005-4-poster':'Two men beside the slipway cradle at the fishermen’s harbour in Flensburg',
'2026-03-24-log-005-6-poster':'From SEAL’s deck: approaching the fishing association’s slipway in Flensburg',
'2026-03-24-log-005-7-poster':'From SEAL’s deck: her white side and fenders as she moves towards the slipway',
'2026-04-17-log-004-1':'A watercolour of Red Seal with a yellow hull, red waterline and the wolf-and-seal mark on her bow, under a night sky',
'2026-05-26-log-006-1':'Red Seal’s steel hull in red primer on a cradle in a yard in Kampen, during her build in the 1990s',
'2026-05-26-log-006-2':'The bare steel hull, red primer and dark steel, seen from the stern on a cradle by the water in Kampen',
'2026-05-27-log-007-1':'Original Van de Stadt deck plan for the Seal 36, cutter version, stamped with hull number 0256',
'2026-05-27-log-007-2':'Original Van de Stadt interior plan and profile drawing of the Seal 36',
'2026-05-27-log-007-3':'Original Van de Stadt hardware layout drawing of the Seal 36 deck, with its parts list',
'2026-06-24-log-008-1-poster':'Red Seal moored at Hemmeland under a cloudy sky, a red-topped pole in the foreground',
'2026-07-12-log-009-1':'Five red binders with the Red Seal mark for engine, rigging, refits, ownership and heritage, beside a boat mechanical manual',
'2026-07-15-log-010-1':'The Van de Stadt Design plate, design No. 260, registration No. 256, with the Red Seal crest engraved, fixed to teak',
'2026-07-15-log-010-2-poster':'Close-up of the Van de Stadt plate: registration No. 256 and the engraved Red Seal crest',
'2026-07-24-log-011-1-poster':'Red Seal’s galley and saloon: a double steel sink, teak and green upholstered seats',
'2026-08-12-log-012-1-poster':'Looking up at the low sun from Red Seal’s cockpit during the partial solar eclipse of 12 August 2026',
'2026-11-28-log-014-1-poster':'An empty pontoon in Monnickendam on a cold November afternoon, masts on both sides',
'2026-04-27-passage-clinometer-poster':'The clinometer on Red Seal’s bulkhead during the passage towards Harlingen',
}

BASE = ['Red Seal','Red Seal Sailing','Red Seal Life','redseal.life','Van de Stadt','Van de Stadt Seal 36','Seal 36','Zeehond 36','Van de Stadt Zeehond','E.G. van de Stadt','Design 260','steel boat','steel sailing boat','steel sailboat','steel yacht','steel hull','cutter','sailing blog','boat blog','sailing lifestyle','life aboard','liveaboard','boat refit','ship’s log','sailing in the Netherlands','Dutch sailing','Monnickendam','Markermeer']

EXTRA = {
'2026-02-13-i-flew-north-to-meet-her':['buying a sailing boat','second-hand yacht','boat viewing','Flensburg','Germany','Seal 36 for sale'],
'2026-03-14-i-put-a-down-payment':['buying a boat','down payment','motion comfort ratio','capsize screening ratio','centre cockpit','bluewater boat','ocean capable','heavy displacement'],
'2026-03-21-the-zeehond-36-it-is':['flush deck','centre cockpit','aft cabin','pre-purchase survey','boat survey','hull 256','Van de Stadt designs'],
'2026-03-24-haul-out-day':['haul-out','slipway','boat survey','hull survey','steel hull thickness','bow thruster','antifouling','Flensburg','fishermen’s harbour'],
'2026-04-17-why-red-seal':['boat name','boat naming','naming a boat','urucum','Bixa orellana','annatto','Tupi','Brazilian roots','Foca'],
'2026-04-24-bringing-her-home':['delivery passage','Kiel Canal','Nord-Ostsee-Kanal','Kiel-Holtenau','Brunsbüttel','German Bight','North Sea','Stortemelk','Harlingen','Enkhuizen','Flensburg to the Netherlands','nautical miles'],
'2026-05-22-branding-my-boat':['boat branding','boat design','graphic design','maned wolf','lobo-guará','urucum','boat doormat','sense of ownership'],
'2026-05-26-red-primer-on-bare-steel-before-the-splash':['amateur boat building','self-built yacht','zelfbouw','Kampen','steel yacht building','red primer','boat build history'],
'2026-05-27-earlier-archaeology-moments':['Van de Stadt drawings','original boat plans','deck plan','interior plan','hardware layout','Zaandam','hull 0256'],
'2026-06-24-paperwork-limbo':['Dutch boat registration','boat paperwork','Kadaster','teboekstelling','Hemmeland','new boat owner'],
'2026-07-12-after-and-before':['boat documentation','ship’s papers','boat manuals','organising boat documents','document library','graphic design'],
'2026-07-15-the-original-certification-plate':['Van de Stadt Design plate','builder’s plate','design plate','hull 256','engraving','boat heritage'],
'2026-07-24-a-friendly-community-makerspace':['makerspace','Buurtwerkplaats Noorderhof','Amsterdam','galley refit','sink covers','cutting boards','DIY boat projects','woodworking'],
'2026-08-12-the-partial-solar-eclipse-from-her-deck':['solar eclipse','eclipse 2026','total solar eclipse 2045','Belém','Amazon','Atlantic crossing','sailing to Brazil'],
'2026-10-05-every-niche-gets-measured':['driftwood','spice rack','spice mills','galley storage','boat storage','birch','Zandvoort','boat carpentry'],
'2026-11-28-winterising-through-an-early-november-freeze':['winterising','winterizing','winterisation','boat winterisation','frost','antifreeze','raw water cooling','engine winterising','fresh water system','steel boat in winter'],
'2026-11-29-it-is-real-now':['first boat','boat ownership','new boat owner','condensation','bilge','carbon monoxide sensor','boat sensors','winter aboard'],
'2026-11-30-she-is-dutch-again':['Kadaster','brandmerk','Dutch flag','Dutch ship registration','teboekstelling','registration number','Kadaster inspection','Groningen'],
'2026-11-30-registering-a-pleasure-boat-in-the-netherlands':['Kadaster','cadastre','Dutch ship registration','boat registration Netherlands','registering a boat in the Netherlands','pleasure craft registration','teboekstelling','teboekstelling schip','schip teboekstellen','nationaliteitstoets','brandmerk','brandmerk schip','registration number','ILT','Inspectie Leefomgeving en Transport','Certificate of Registry','zeebrief','Dutch flag','Kadaster inspection','MMSI','call sign','AIS','marine VHF','marifoon','DSC','RDI','Basiscertificaat Marifonie','Marcom-B','boat insurance'],
}

OVR={'2026-11-30-she-is-dutch-again':'Red Seal is Dutch again. Thirty years after her first registration in Groningen, she is back on the Dutch register.',
'2026-04-24-bringing-her-home':'Delivery passage from Flensburg to Monnickendam, 24 to 28 April 2026: about 342 nautical miles in five days, through the Kiel Canal and across the German Bight.',
'2026-07-12-after-and-before':'I could not help it. I decided to standardise all of Red Seal\u2019s documentation, putting my visual design skills and the son-of-a-librarian legacy to work.',
'2026-11-30-registering-a-pleasure-boat-in-the-netherlands':'Registering a pleasure boat in the Netherlands with Kadaster: forms, documents, cost, timing, the brandmerk and the inspection. The guide I was looking for before it all began.'}
def strip_tags(s): return html.unescape(re.sub(r'<[^>]+>','',s))
def noemoji(s): return re.sub(r'\s+',' ',re.sub(r'[\U0001F000-\U0001FFFF☀-➿️‍]','',s)).strip()

def describe(t):
    art=t[t.index('<article'):]
    paras=[noemoji(strip_tags(p)) for p in re.findall(r'(?s)<p(?: class="[^"]*")?>(.*?)</p>',art)]
    paras=[p for p in paras if p and not p.startswith('[AI note') and not p.startswith('Draft')]
    sents=re.split(r'(?<=[.?!])\s+',' '.join(paras))
    out=''
    for s in sents:
        if len(out)+len(s)+1>165 and len(out)>=60: break
        out=(out+' '+s).strip()
        if len(out)>=110: break
    if len(out)>165: out=out[:160].rsplit(' ',1)[0].rstrip(',;:')+'\u2026'
    return re.sub(r'\s+([?!.,\u2019\'])',r'\1',out)

def img_size(rel):
    try: return Image.open(rel).size
    except Exception: return None

def headblock(d):
    m=[f'<meta name="robots" content="index, follow, max-image-preview:large">',
       f'<meta name="author" content="Bernardo van de Schepop">',
       f'<meta name="keywords" content="{html.escape(", ".join(d["kw"]))}">',
       f'<meta property="og:site_name" content="Red Seal">',
       f'<meta property="og:locale" content="en_GB">',
       f'<meta property="og:type" content="{d["type"]}">',
       f'<meta property="og:title" content="{html.escape(d["title"])}">',
       f'<meta property="og:description" content="{html.escape(d["desc"])}">',
       f'<meta property="og:url" content="{d["url"]}">',
       f'<meta property="og:image" content="{SITE}/{d["img"]}">']
    if d.get('isz'): m+= [f'<meta property="og:image:width" content="{d["isz"][0]}">',f'<meta property="og:image:height" content="{d["isz"][1]}">']
    m.append(f'<meta property="og:image:alt" content="{html.escape(d["ialt"])}">')
    if d['type']=='article':
        m+=[f'<meta property="article:published_time" content="{d["date"]}">',f'<meta property="article:author" content="Bernardo van de Schepop">']
        m+=[f'<meta property="article:tag" content="{html.escape(k)}">' for k in d['kw'][len(BASE):][:12]]
    m+=['<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{html.escape(d["title"])}">',
        f'<meta name="twitter:description" content="{html.escape(d["desc"])}">',
        f'<meta name="twitter:image" content="{SITE}/{d["img"]}">',
        '<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">',
        '<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<link rel="alternate" type="application/rss+xml" title="Red Seal log" href="/feed.xml">',
        '<script type="application/ld+json">\n'+json.dumps(d['ld'],ensure_ascii=False,indent=1)+'\n</script>']
    return '<!-- seo -->\n'+'\n'.join(m)+'\n<!-- /seo -->\n'

PERSON={"@type":"Person","@id":SITE+"/#bernardo","name":"Bernardo van de Schepop","url":SITE+"/#crew","sameAs":["https://www.instagram.com/be.come.ocean/"]}
BOAT={"@type":"Thing","@id":SITE+"/#boat","name":"Red Seal","alternateName":["SEAL","Red Seal Sailing","Red Seal sailing boat"],"description":"A 1997 Van de Stadt Zeehond (Seal) 36, Design 260, steel cutter, hull No. 256 of 286, built in Kampen, the Netherlands.","url":SITE+"/#boat"}
BLOG={"@type":"Blog","@id":SITE+"/#blog","name":"Red Seal","url":SITE+"/","inLanguage":"en-GB","author":{"@id":PERSON["@id"]},"about":{"@id":BOAT["@id"]},"sameAs":["https://www.instagram.com/redseal.life/"]}

posts=[]
for f in sorted(glob.glob('log/*/index.html')):
    slug=f.split('/')[1]; t=open(f).read()
    t=re.sub(r'(?s)<!-- seo -->.*?<!-- /seo -->\n','',t)
    # alt texts
    for k,a in ALT.items():
        t=re.sub(r'(<img src="\.\./\.\./images/log/'+re.escape(k)+r'\.jpg"[^>]*?)alt=""', lambda m: m.group(1)+'alt="'+html.escape(a)+'"', t)
        t=re.sub(r'(<video(?![^>]*aria-label)[^>]*poster="\.\./\.\./images/log/'+re.escape(k)+r'\.jpg")', lambda m: m.group(1)+' aria-label="'+html.escape(a)+'"', t)
    title=strip_tags(re.search(r'<h1>(.*?)</h1>',t).group(1))
    sub=re.search(r'<p class="standfirst">(.*?)</p>',t)
    if sub: title=title+': '+strip_tags(sub.group(1))[0].lower()+strip_tags(sub.group(1))[1:]
    desc=OVR.get(slug) or describe(t)
    t=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+html.escape(desc)+'">',t)
    cm=re.search(r'<header class="cover">\s*<img src="\.\./\.\./([^"]+)"[^>]*alt="([^"]*)"',t)
    img,ialt=cm.group(1),html.unescape(cm.group(2)) or title
    date=slug[:10]; url=f'{SITE}/log/{slug}/'
    kw=BASE+EXTRA.get(slug,[])
    imgs=[SITE+'/'+p for p in dict.fromkeys(re.findall(r'src="\.\./\.\./(images/log/[^"]+|images/[^/"]+\.jpg)"',t))]
    ld={"@context":"https://schema.org","@graph":[{"@type":"BlogPosting","@id":url+"#post","headline":title,"description":desc,"datePublished":date,"dateModified":datetime.date.today().isoformat(),"inLanguage":"en-GB","url":url,"mainEntityOfPage":url,"image":imgs[:6] or [SITE+'/'+img],"keywords":kw,"author":PERSON,"publisher":PERSON,"isPartOf":BLOG,"about":BOAT,"license":"https://creativecommons.org/licenses/by/4.0/"}]}
    d=dict(kw=kw,type='article',title=title,desc=desc,url=url,img=img,isz=img_size(img),ialt=ialt,date=date,ld=ld)
    t=t.replace('<link rel="preconnect" href="https://fonts.googleapis.com">',headblock(d)+'<link rel="preconnect" href="https://fonts.googleapis.com">',1)
    open(f,'w').write(t)
    posts.append(dict(slug=slug,title=title,desc=desc,url=url,date=date,img=img,imgs=imgs))
    print(slug,'|',desc)

# front page
f='index.html'; t=open(f).read()
t=re.sub(r'(?s)<!-- seo -->.*?<!-- /seo -->\n','',t)
for tag in ['og:site_name','og:title','og:description','og:url']:
    t=re.sub(r'<meta property="'+tag+r'" content="[^"]*">\n','',t)
t=t.replace('<meta name="author" content="Bernardo van de Schepop">\n','')
t=t.replace('<title>Red Seal</title>','<title>Red Seal · A Van de Stadt Seal 36 steel sailing boat and her log</title>')
desc='Life with Red Seal, a 1997 Van de Stadt Seal 36 (Zeehond 36) steel cutter: the refit, learning to sail and live aboard, one year at a time, from the Netherlands.'
t=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+desc+'">',t)
posts.sort(key=lambda p:p['date'],reverse=True)
blog=dict(BLOG); blog["description"]=desc
blog["blogPost"]=[{"@type":"BlogPosting","headline":p['title'],"url":p['url'],"datePublished":p['date']} for p in posts]
ld={"@context":"https://schema.org","@graph":[{"@type":"WebSite","@id":SITE+"/#website","name":"Red Seal","alternateName":["redseal.life","Red Seal Sailing","Red Seal Life"],"url":SITE+"/","inLanguage":"en-GB","publisher":{"@id":PERSON["@id"]}},blog,PERSON,BOAT]}
kw=BASE+['Kadaster','cadastre','Dutch boat registration','winterising','delivery passage','Kiel Canal','North Sea','Kampen','amateur boat building','sailing to Brazil','Ubatuba','Paraty','Ilhabela','Norway','Spitsbergen','urucum','solo sailing','learning to sail','Bernardo van de Schepop']
d=dict(kw=kw,type='website',title='Red Seal · A Van de Stadt Seal 36 steel sailing boat and her log',desc=desc,url=SITE+'/',img='images/red-seal-first-visit-full.jpg',isz=img_size('images/red-seal-first-visit-full.jpg'),ialt='Red Seal, a white steel Van de Stadt Seal 36, moored in the snow with her mast up',ld=ld)
t=t.replace('<link rel="preconnect" href="https://fonts.googleapis.com">',headblock(d)+'<link rel="preconnect" href="https://fonts.googleapis.com">',1)
open(f,'w').write(t)

# sitemap
today=datetime.date.today().isoformat()
boat_u=[f'  <url>\n    <loc>{SITE}/boat/</loc>\n    <lastmod>{today}</lastmod>\n    <image:image><image:loc>{SITE}/images/seal36-design-260.jpg</image:loc></image:image>\n  </url>']
u=[f'  <url>\n    <loc>{SITE}/</loc>\n    <lastmod>{today}</lastmod>\n    <image:image><image:loc>{SITE}/images/red-seal-first-visit-full.jpg</image:loc></image:image>\n  </url>']
u+=boat_u
u+=[f'  <url>\n    <loc>{SITE}/log/</loc>\n    <lastmod>{today}</lastmod>\n  </url>']
u+=[f'  <url>\n    <loc>{SITE}/galley/</loc>\n    <lastmod>{today}</lastmod>\n  </url>']
for p in posts:
    ims=''.join(f'\n    <image:image><image:loc>{html.escape(i)}</image:loc></image:image>' for i in p['imgs'][:20])
    u.append(f'  <url>\n    <loc>{p["url"]}</loc>\n    <lastmod>{today}</lastmod>{ims}\n  </url>')
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'+'\n'.join(u)+'\n</urlset>\n')

# RSS feed
def rfc(d): return datetime.datetime.strptime(d,'%Y-%m-%d').strftime('%a, %d %b %Y 12:00:00 +0100')
items=''.join(f'''  <item>
    <title>{html.escape(p["title"])}</title>
    <link>{p["url"]}</link>
    <guid>{p["url"]}</guid>
    <pubDate>{rfc(p["date"])}</pubDate>
    <description>{html.escape(p["desc"])}</description>
  </item>
''' for p in posts)
open('feed.xml','w').write(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Red Seal</title>
  <link>{SITE}/</link>
  <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>{html.escape(desc)}</description>
  <language>en-gb</language>
{items}</channel>
</rss>
''')
