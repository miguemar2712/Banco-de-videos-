#!/usr/bin/env python3
"""Copia la colección de @delcarmen__1 (coleccion/) a videos/ con sus alias y genera las versiones limpias 1080x1920
que usan los planes de ediciones/. Seguro de correr varias veces."""
import json, os, shutil, subprocess
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
os.chdir(RAIZ); os.makedirs('videos', exist_ok=True)
inv = json.load(open('coleccion/inventario.json'))
for f, x in inv.items():
    if not os.path.exists(x['alias']):
        shutil.copy(os.path.join('coleccion', f), x['alias']); print('→', x['alias'])
E = 'scale=1080:1920:flags=lanczos,format=yuv420p'
VERT = 'crop=ih*9/16:ih,' + E
limpias = {   # salida: (entrada, filtro, duración máx.)
 'videos/clip-a-1080.mp4': ('videos/clip-a.mov', E, None),
 'videos/clip-b-limpio.mp4': ('videos/clip-b.mov', 'delogo=x=165:y=472:w=250:h=88,' + E, None),
 'videos/clip-e-limpio.mp4': ('videos/clip-e.mov', "delogo=x=205:y=33:w=165:h=152:enable='between(t,0,3.95)+between(t,10.9,13.5)'," + E, 13.4),
 'videos/clip-f-1080.mp4': ('videos/clip-f.mov', E, None),
 'videos/clip-g-limpio.mp4': ('videos/clip-g.mov', 'delogo=x=135:y=465:w=310:h=110,' + E, None),
 'videos/clip-h-1080.mp4': ('videos/clip-h.mp4', E, None),
 'videos/clip-i-1080.mp4': ('videos/clip-i.mov', VERT, None),
 'videos/clip-j-1080.mp4': ('videos/clip-j.mov', E, None),
 'videos/clip-k-limpio.mp4': ('videos/clip-k.mov', 'crop=414:736:150:544,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,format=yuv420p', 4.15),  # sin letras
 'videos/clip-l-1080.mp4': ('videos/clip-l.mov', E, None),
 'videos/clip-n-1080.mp4': ('videos/clip-n.mov', E, None),
 'videos/clip-o-1080.mp4': ('videos/clip-o.mov', E, None),
 'videos/clip-p-1080.mp4': ('videos/clip-p.mov', E, None),
 'videos/clip-q-1080.mp4': ('videos/clip-q.mov', E, None),
 'videos/clip-s-1080.mp4': ('videos/clip-s.mp4', E, None),
 'videos/clip-t-1080.mp4': ('videos/clip-t.mp4', E, None),
 'videos/clip-u-1080.mp4': ('videos/clip-u.mov', E, None),
 'videos/clip-ab-1080.mp4': ('videos/clip-ab.mov', E, None),
 'videos/clip-ac-1080.mp4': ('videos/clip-ac.mov', E, None),
 'videos/clip-af-1080.mp4': ('videos/clip-af.mov', E, None),
 'videos/clip-ag-1080.mp4': ('videos/clip-ag.mov', E, None),
 'videos/clip-aj-limpio.mp4': ('videos/clip-aj.mov', "delogo=x=180:y=598:w=330:h=120:enable='between(t,23.3,33.5)',scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p", None),
 'videos/clip-ak-1080.mp4': ('videos/clip-ak.mov', 'scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p', None),
 'videos/clip-al-1080.mp4': ('videos/clip-al.mov', E, None),
 'videos/clip-am-1080.mp4': ('videos/clip-am.mov', E, None),
 'videos/clip-an-1080.mp4': ('videos/clip-an.mov', E, None),
 'videos/clip-ao-1080.mp4': ('videos/clip-ao.mov', E, None),
 'videos/clip-ap-1080.mp4': ('videos/clip-ap.mov', E, None),
 'videos/clip-aq-1080.mp4': ('videos/clip-aq.mov', E, None),
 'videos/clip-as-1080.mp4': ('videos/clip-as.mov', E, None),
 'videos/clip-at-1080.mp4': ('videos/clip-at.mov', E, None),
 'videos/clip-au-1080.mp4': ('videos/clip-au.mov', E, None),
 'videos/clip-av-1080.mp4': ('videos/clip-av.mp4', E, None),
 'videos/clip-aw-1080.mp4': ('videos/clip-aw.mov', E, None),
 'videos/clip-ax-1080.mp4': ('videos/clip-ax.mp4', 'crop=720:1280,' + E, None),
 'videos/clip-bg-1080.mp4': ('videos/clip-bg.mov', 'crop=450:800:13:0,' + E, None),
 'videos/clip-bh-1080.mp4': ('videos/clip-bh.mov', 'trim=duration=18.9,crop=540:960,' + E, None),
 'videos/clip-bi-1080.mp4': ('videos/clip-bi.mov', 'crop=405:720,' + E, None),
 'videos/clip-bj-1080.mp4': ('videos/clip-bj.mov', E, None),
 'videos/clip-bl-1080.mp4': ('videos/clip-bl.mp4', 'trim=duration=39.9,' + E, None),
 'videos/clip-bm-1080.mp4': ('videos/clip-bm.mp4', 'trim=duration=29,' + E, None),
 'videos/clip-bm-repisas-1080.mp4': ('videos/clip-bm.mp4', 'trim=start=29.2,setpts=PTS-STARTPTS,crop=540:960:90:160,' + E, None),
 'videos/clip-bo-1080.mp4': ('videos/clip-bo.mov', 'trim=duration=28.6,' + E, None),
 'videos/clip-ai-1080.mp4': ('videos/clip-ai.mov', 'scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p', None),
 'videos/clip-ae-limpio.mp4': ('videos/clip-ae.mov', "delogo=x=232:y=952:w=236:h=226:enable='gte(t,10.7)',delogo=x=262:y=535:w=200:h=70:enable='gte(t,10.7)'," + E, None),
 'videos/clip-n-ajustado.mp4': ('videos/clip-n.mov', 'setpts=PTS/1.1376,fps=30,' + E, None),   # acelerado para el audio voz-7 (ediciones/puerta-de-tu-casa)
}
for out, (src, vf, dur) in limpias.items():
    if os.path.exists(out) or not os.path.exists(src): continue
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src] + (['-t', str(dur)] if dur else []) + ['-vf', vf, '-an', '-c:v', 'libx264', '-crf', '15', out]
    subprocess.run(cmd, check=True); print('✓', out)
print('LISTO')
