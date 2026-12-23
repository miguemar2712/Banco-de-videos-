# Tarjetas de ejemplo: producto en tarjeta blanca redondeada + precio 'lo compras' / 'lo vendes' (campo "imagenes" de tomas.json).
# Uso: editar la lista del final y correr .venv/bin/python scripts/tarjetas-precio.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/Banco-de-videos-/'
big=ImageFont.truetype(R+'fx-camara/fonts/ArchivoBlack-Regular.ttf',140)
sm=ImageFont.truetype(R+'fuentes/PlayfairDisplayBlackItalic.ttf',64)
def texto(c,txt,f,y):
    W=c.width; t=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(t)
    w=d.textlength(txt,font=f); d.text(((W-w)/2,y),txt,font=f,fill='white')
    sh=Image.new('RGBA',c.size,(0,0,0,0)); sh.putalpha(t.getchannel('A').filter(ImageFilter.GaussianBlur(6)).point(lambda v:int(v*.8)))
    c.alpha_composite(sh,(0,6)); c.alpha_composite(t)
def lado(prod, precio, etiqueta, W=510):
    c=Image.new('RGBA',(W,720),(0,0,0,0))
    cw,ch=470,400; x0=(W-cw)//2; y0=10
    sh=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+10,x0+cw,y0+ch+10),40,fill=(0,0,0,110))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    card=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(card).rounded_rectangle((x0,y0,x0+cw,y0+ch),40,fill=(255,255,255,255)); c.alpha_composite(card)
    p=Image.open(R+'assets/ejemplos/'+prod); s=min((cw-50)/p.width,(ch-50)/p.height); p=p.resize((int(p.width*s),int(p.height*s)),Image.LANCZOS)
    c.alpha_composite(p,(x0+(cw-p.width)//2, y0+(ch-p.height)//2))
    texto(c,precio,big,y0+ch+15); texto(c,etiqueta,sm,y0+ch+185)
    return c
for n,prod,a,b in [(1,'bolsa-negra-cadena.png','$12','$50'),(2,'carteras-rojo-azul.png','$11','$60'),(3,'set-blanco-cadena.png','$14','$50')]:
    lado(prod,a,'lo compras').save(R+f'ediciones/que-importar-precios/img/ej{n}-compra.png')
    lado(prod,b,'lo vendes').save(R+f'ediciones/que-importar-precios/img/ej{n}-venta.png')
