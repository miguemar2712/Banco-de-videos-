# Genera tarjetas de ejemplo (producto + precio 'lo compras' / 'lo vendes') para el campo "imagenes" de tomas.json.
# Uso: editar la lista del final y correr .venv/bin/python scripts/tarjetas-precio.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/Banco-de-videos-/'
big=ImageFont.truetype(R+'fx-camara/fonts/ArchivoBlack-Regular.ttf',150)
sm=ImageFont.truetype(R+'fuentes/PlayfairDisplayBlackItalic.ttf',66)
def lado(prod, precio, etiqueta, W=520):
    p=Image.open(R+'assets/ejemplos/'+prod); s=min(490/p.width, 390/p.height); p=p.resize((int(p.width*s),int(p.height*s)),Image.LANCZOS)
    c=Image.new('RGBA',(W,680),(0,0,0,0))
    sp=Image.new('RGBA',p.size,(0,0,0,0)); sp.putalpha(p.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*.8)))
    c.alpha_composite(sp,((W-p.width)//2,400-p.height+10)); c.alpha_composite(p,((W-p.width)//2,400-p.height))
    t=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(t)
    for txt,f,y in [(precio,big,405),(etiqueta,sm,585)]:
        w=d.textlength(txt,font=f); d.text(((W-w)/2,y),txt,font=f,fill='white')
    sh=Image.new('RGBA',c.size,(0,0,0,0)); sh.putalpha(t.getchannel('A').filter(ImageFilter.GaussianBlur(6)).point(lambda v:int(v*.75)))
    c.alpha_composite(sh,(0,6)); c.alpha_composite(t)
    return c
for n,prod,a,b in [(1,'bolsa-negra-cadena.png','$12','$50'),(2,'carteras-rojo-azul.png','$11','$60'),(3,'set-blanco-cadena.png','$14','$50')]:
    lado(prod,a,'lo compras').save(R+f'ediciones/que-importar-precios/img/ej{n}-compra.png')
    lado(prod,b,'lo vendes').save(R+f'ediciones/que-importar-precios/img/ej{n}-venta.png')
