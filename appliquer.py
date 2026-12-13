import glob, re

def lire(f): return open(f, encoding='utf-8').read()
def ecrire(f, s): open(f, 'w', encoding='utf-8', newline='\n').write(s)

# 1. Masquer les réseaux vides et ajouter le bouton Don sur mobile
s = lire('script.js').replace('var SHOW_EMPTY=true;', 'var SHOW_EMPTY=false;')
if 'don-mobile' not in s:
    s += '''
/* Bouton « Don » toujours visible sur téléphone et tablette */
(function(){
 var m=document.querySelector('header .menu'),d=document.querySelector('nav a[href$="don.html"]');
 if(!m||!d)return;
 var a=d.cloneNode(true);a.className='btn don-mobile';
 m.parentNode.insertBefore(a,m);
})();
'''
ecrire('script.js', s)

s = lire('style.css')
if 'don-mobile' not in s:
    s += '\n.don-mobile{display:none}@media(max-width:1180px){header .don-mobile{display:inline-block;margin-left:auto;padding:7px 12px;font-size:13px;white-space:nowrap}}@media(max-width:420px){.brand small{display:none}.brand{font-size:13px}.brand img{height:38px}header .wrap{gap:8px;padding:0 12px}}\n'
ecrire('style.css', s)

# 2. Retirer les mentions politiques et religieuses
R = [(r'Masjidi Munawara \(Makuti\)', 'Makuti'),
     (r' (et|and) (apolitique|apolitical|non-political)\b', ''),
     (r', (apolitique|apolitical)\b', ''),
     (r' na lisilofungamana na siasa( yoyote)?', ''),
     (r', lisilofungamana na siasa( yoyote)?', ''),
     (r' na <strong>lisilofungamana na siasa</strong>', ''),
     (r'(solidarité|solidarity), (patriotisme|patriotism),', r'\1,'),
     (r'mshikamano, uzalendo,', 'mshikamano,'),
     (r'l’humanité, la solidarité et le patriotisme', 'l’humanité et la solidarité'),
     (r'([Hh]umanity), solidarity and patriotism', r'\1 and solidarity'),
     (r'([Uu]tu), mshikamano na uzalendo', r'\1 na mshikamano')]
for f in glob.glob('*.html'):
    s = lire(f)
    for a, b in R:
        s = re.sub(a, b, s)
    ecrire(f, s)

# 3. Nouvelle présentation sur les trois accueils
fr = 'Association sans but lucratif au service de l’humanité. Nous aidons toute personne dans le besoin, sans aucune distinction. Notre action est socio-éducative, environnementale et culturelle. Nous œuvrons pour l’amélioration de la vie, la participation citoyenne et la formation de la jeunesse burundaise.'
en = 'A non-profit association serving humanity. We help every person in need, without any distinction. Our work is socio-educational, environmental and cultural. We work to improve lives, encourage civic participation and train Burundian youth.'
sw = 'Shirika lisilokusudia kupata faida, linalohudumia ubinadamu. Tunamsaidia kila mtu mwenye uhitaji, bila ubaguzi wowote. Kazi yetu ni ya kijamii, kielimu, kimazingira na kitamaduni. Tunafanya kazi ya kuboresha maisha, kuhimiza ushiriki wa raia na kuwafunza vijana wa Burundi.'
for f, texte in (('index.html', fr), ('en-index.html', en), ('sw-index.html', sw)):
    attr = f' data-en="{en}"' if f == 'index.html' else ''
    ecrire(f, re.sub(r'<p class="sub"[^>]*>.*?</p>', lambda m: f'<p class="sub"{attr}>{texte}</p>', lire(f), count=1, flags=re.S))

# 4. Sitemap complet
exclus = {'404.html', 'blocs-contenu.html', 'don-bloc.html', 'head-snippets.html'}
urls = []
for f in sorted(glob.glob('*.html')):
    h = lire(f)
    if f in exclus or '<title>' not in h or 'noindex' in h:
        continue
    urls.append('https://rumongehalisi.github.io/' + ('' if f == 'index.html' else f))
ecrire('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n')
print('Terminé :', len(urls), 'pages dans le sitemap')
