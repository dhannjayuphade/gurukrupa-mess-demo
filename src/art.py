G,T,R,C,I,S='#1F4D36','#E9A620','#9E2F2B','#FBF6EC','#22201B','#C9CFCB'
def svg(body,vb='0 0 400 300',bg=G):
    r=f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{r}{body}</svg>'
def katori(x,y,f,r=34): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EEF1EF" stroke="#9AA39D" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r-8}" fill="{f}"/>'
def poli(x,y,r=42):
    dots=''.join(f'<ellipse cx="{x+a}" cy="{y+b}" rx="6" ry="4" fill="#B98243" opacity=".7"/>' for a,b in [(-14,-10),(12,-16),(16,12),(-8,18),(2,0)])
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E8C689"/>{dots}'
def rice(x,y): return f'<ellipse cx="{x}" cy="{y}" rx="48" ry="34" fill="#FFFDF6"/><ellipse cx="{x}" cy="{y-10}" rx="20" ry="11" fill="{T}"/>'
def thali(bg=None):
    b=(f'<circle cx="200" cy="200" r="190" fill="{S}"/><circle cx="200" cy="200" r="174" fill="#E4E8E5" stroke="#AEB6B0" stroke-width="3"/>'
       +katori(200,80,T)+katori(285,115,R)+katori(115,115,'#6F8F3A')+katori(318,200,'#F6F1E4')
       +poli(140,235,52)+poli(158,252,50)+rice(258,262)
       +f'<path d="M92 176q30-26 46 0q-24 22-46 0z" fill="#E7D34A"/><circle cx="200" cy="175" r="17" fill="{R}"/>')
    return svg(b,'0 0 400 400',bg)
def dabba():
    b=f'<path d="M145 80q55-60 110 0" fill="none" stroke="{S}" stroke-width="10"/>'
    for i,y in enumerate((80,135,190)):
        b+=f'<rect x="130" y="{y}" width="140" height="50" rx="10" fill="#E4E8E5"/><rect x="130" y="{y+36}" width="140" height="8" fill="{S}"/>'
    b+=f'<rect x="121" y="72" width="10" height="175" rx="4" fill="{T}"/><rect x="269" y="72" width="10" height="175" rx="4" fill="{T}"/>'
    return svg(b)
def steam(x): return ''.join(f'<path d="M{x+d} 95q-16-22 0-42t0-40" fill="none" stroke="{C}" stroke-width="6" stroke-linecap="round" opacity=".6"/>' for d in (-40,0,40))
ART={
 'thali.svg':lambda: svg(f'<g transform="translate(60 10) scale(.7)">{thali()[thali().index(">")+1:-6]}</g>'),
 'dabba.svg':dabba,
 'roti.svg':lambda: svg(poli(170,150,90)+poli(225,168,88)+poli(200,190,86),bg=R),
 'varan.svg':lambda: svg(rice(130,175)+katori(265,155,T,70),bg='#2F6A4C'),
 'soup.svg':lambda: svg(steam(200)+f'<path d="M95 130h210q-10 130-105 130T95 130z" fill="#EEF1EF"/><ellipse cx="200" cy="130" rx="105" ry="20" fill="{R}"/>'),
 'delivery.svg':lambda: svg(f'<circle cx="125" cy="220" r="36" fill="none" stroke="{C}" stroke-width="12"/><circle cx="290" cy="220" r="36" fill="none" stroke="{C}" stroke-width="12"/><path d="M125 220l55-70h70l40 70M180 150l35 70h-90M250 150l-8-35h30" fill="none" stroke="{T}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><rect x="85" y="105" width="70" height="65" rx="8" fill="#E4E8E5"/><path d="M85 127h70M85 148h70" stroke="#9AA39D" stroke-width="4"/>'),
}
LOGO=svg(f'<rect width="64" height="64" rx="16" fill="{G}"/><path d="M22 18q10-12 20 0" fill="none" stroke="{C}" stroke-width="4"/><g fill="{T}"><rect x="16" y="19" width="32" height="11" rx="4"/><rect x="16" y="33" width="32" height="11" rx="4"/><rect x="16" y="47" width="32" height="10" rx="4"/></g>','0 0 64 64',None)
