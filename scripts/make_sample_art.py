"""Draws the placeholder illustrations. Delete once real photos are in place."""
import math, random, io, pathlib, cairosvg
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[1]
def g(x,y,r,s,body): return f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f}) scale({s:.2f})">{body}</g>'
def zongzi(c):
    return (f'<path d="M0-92Q12-92 20-78L96 52Q104 74 80 76L-80 76Q-104 74-96 52L-20-78Q-12-92 0-92Z" fill="{c[0]}"/>'
      f'<path d="M0-92Q12-92 20-78L96 52Q104 74 80 76L10 76Z" fill="{c[1]}"/><path d="M-6-86L-52 74M-3-88L-14 75" stroke="{c[2]}" stroke-width="3" opacity=".55"/>'
      '<path d="M-62-6Q0 22 62-6M-80 28Q0 58 80 28" fill="none" stroke="#F4E3B5" stroke-width="7"/><path d="M0 12Q-30-18-34 6T0 12Q30-18 34 6T0 12L-14 44M0 12L16 42" fill="none" stroke="#F4E3B5" stroke-width="6" stroke-linecap="round"/>')
def mooncake(c):
    s=''.join(f'<circle cx="{78*math.cos(a):.1f}" cy="{78*math.sin(a):.1f}" r="21" fill="{c[1]}"/>' for a in [i*math.pi/7 for i in range(14)])
    p=''.join(f'<ellipse cx="0" cy="-34" rx="13" ry="22" transform="rotate({i*45})" fill="none" stroke="{c[2]}" stroke-width="5"/>' for i in range(8))
    return s+f'<circle r="80" fill="{c[0]}"/><circle r="66" fill="none" stroke="{c[2]}" stroke-width="5"/>{p}<circle r="11" fill="{c[2]}"/>'
def flower(c):
    p=''.join(f'<path d="M0 0C-44-30-34-86 0-88C34-86 44-30 0 0Z" transform="rotate({i*72})" fill="{c[i%2]}"/>' for i in range(5))
    q=''.join(f'<path d="M0 0L{44*math.sin(a):.0f} {-44*math.cos(a):.0f}" stroke="#FFF1D6" stroke-width="3.5"/><circle cx="{44*math.sin(a):.0f}" cy="{-44*math.cos(a):.0f}" r="5" fill="#F2B632"/>' for a in [-.5,-.17,.17,.5,.85])
    return p+f'<circle r="16" fill="{c[2]}"/>'+q
def leaf(c): return f'<path d="M0-110C38-60 38 50 0 110C-38 50-38-60 0-110Z" fill="{c}"/><path d="M0-96V100" stroke="#ffffff" stroke-width="3" opacity=".25"/>'
def sausage(c): return f'<rect x="-100" y="-25" width="200" height="50" rx="25" fill="{c[0]}"/><path d="M-60-24l22 48M-14-24l22 48M32-24l22 48" stroke="{c[1]}" stroke-width="8"/><path d="M-78-12H60" stroke="#fff" stroke-width="5" opacity=".22" stroke-linecap="round"/>'
def corn(): return '<rect x="-95" y="-32" width="190" height="64" rx="32" fill="#F2B632"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#D9921E"/>' for x in range(-72,80,20) for y in(-16,2,20))
def bowl(c): return f'<circle r="74" fill="#fff"/><circle r="66" fill="none" stroke="#3E63A8" stroke-width="5"/><circle r="50" fill="{c}"/><circle cx="-14" cy="-12" r="11" fill="#fff" opacity=".35"/>'
def dumplings(): return '<circle r="88" fill="#C98B4B"/><circle r="74" fill="#E6B97A"/>'+''.join(f'<g transform="rotate({i*90}) translate(0 -36)"><circle r="27" fill="#FFF6E6"/><path d="M0-12v24M-10-7L10 7M10-7L-10 7" stroke="#D9C5A0" stroke-width="3"/></g>' for i in range(4))
def fish(): return '<ellipse rx="125" ry="70" fill="#fff"/><path d="M-90 0C-50-42 30-40 70 0C30 40-50 42-90 0ZM62 0L102-30V30Z" fill="#D8662E"/><circle cx="-60" cy="-7" r="6" fill="#26172F"/><path d="M-30-18q12 18 0 36M0-20q12 20 0 40M28-16q10 16 0 32" stroke="#A9431A" stroke-width="5" fill="none"/>'
def scatter(R,w,h,step,j):
    rows=[]
    for r,y in enumerate(range(0,h+step,int(step*.86))):
        for x in range(-step//2 if r%2 else 0,w+step,step): rows.append((x+R.uniform(-j,j),y+R.uniform(-j,j)))
    return rows
def scene(kind,seed,w,h):
    R=random.Random(kind+str(seed)); z=R.choice([.85,1,1.25,1.6]) if seed else 1; o=''
    if kind=='zongzi':
        bg=['#E9C46A','#B7D0B0','#8C2F39','#EAD7B0'][seed%4]
        for x,y in scatter(R,w,h,int(235*z),14): o+=g(x,y,R.choice([0,180])+R.uniform(-16,16),z,zongzi(R.choice([('#4E7A3A','#3B6230','#2C4A24'),('#6B8F3F','#55762F','#3B5522')])))
    elif kind=='mooncake':
        bg=['#5B2A83','#F1C75B','#2F6F73','#C8452F'][seed%4]
        for x,y in scatter(R,w,h,int(228*z),6): o+=g(x,y,R.uniform(0,40),z,mooncake(R.choice([('#D98E3A','#C2762A','#9A5418'),('#E3A24C','#CC8733','#A5611F')])))
    elif kind=='garden':
        bg=['#1F5A4C','#CFE3D6','#2B6E86','#23483A'][seed%4]
        for x,y in scatter(R,w,h,int(210*z),40): o+=g(x,y,R.uniform(0,360),z,leaf(R.choice(['#3F8364','#2F6E52','#5B9A72'])))
        for x,y in scatter(R,w,h,int(250*z),34): o+=g(x+60,y+50,R.uniform(0,72),z*1.1,flower(R.choice([('#E2457F','#F0689A','#A51F57'),('#F7A8C4','#FBC3D6','#D65A8C'),('#B53BA0','#CB5BB6','#7E1F6E')])))
    elif kind=='bbq':
        bg='#2C2A33'; k=int(62*z)
        for x in range(0,w,k): o+=f'<rect x="{x}" width="12" height="{h}" fill="#6E6A78"/>'
        for x,y in scatter(R,w,h,int(270*z),12):
            r=R.random(); o+=g(x,y,-35+R.uniform(-8,8),z,corn() if r<.27 else sausage(('#B5452C','#7C2817') if r<.7 else ('#D07A3A','#91481B')))
    else:
        bg=['#B3202C','#C8452F','#7A1626','#D9A21B'][seed%4]
        for i,(x,y) in enumerate(scatter(R,w,h,int(265*z),10)):
            o+=g(x,y,R.uniform(-30,30),z,[bowl('#D9A21B'),dumplings(),fish(),bowl('#6F9A4A'),bowl('#8A4B2A')][(i*2+seed+R.randrange(2))%5])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{bg}"/>{o}</svg>'
def save(kind,seed,w,h,path):
    im=Image.open(io.BytesIO(cairosvg.svg2png(scene(kind,seed,w,h).encode()))).convert('RGB'); path.parent.mkdir(parents=True,exist_ok=True); im.save(path,quality=84)
for k in('banquet','zongzi','mooncake','garden','bbq'): save(k,0,720,1200,ROOT/f'assets/art/{k}.webp')
for slug,k,n in(('2023-03-05-agm','banquet',4),('2022-12-18-christmas-bbq','bbq',6),('2019-09-08-mooncakes','mooncake',6),('2019-06-02-rice-dumplings','zongzi',6),('2018-10-21-rhododendron-gardens','garden',6)):
    for i in range(1,n+1):
        w,h=(1500,1125) if i%3 else (1125,1500)
        save(k,i,w,h,ROOT/f'content/events/{slug}/photo-{i}.webp')
