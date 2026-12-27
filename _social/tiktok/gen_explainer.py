"""Vidéos TikTok « explication pas à pas » pour @excel.pro.max (1080x1920, 60-100 s, musique douce).
Format inspiré des vidéos éducatives : barre du haut (étape n/N + minuteur), titre, icône, liste qui se construit,
sous-titre « karaoké » mot par mot avec barre de progression. Pas de voix off.
Usage : python3 gen_explainer.py contenu.json dossier_sortie [--stills]
contenu.json = liste de vidéos :
 {"id": "2027-01-03_tk", "steps": [
   {"label": "السؤال", "titre": "RAS TVA شنو هي؟", "sous": "sous-titre court (optionnel)", "icone": "❓", "ton": "v|k|r",
    "items": ["✓ texte court|emoji", "✗ texte court|emoji"],   # 0 à 3 lignes, ≤ 22 caractères
    "texte": "sous-titre lu par le spectateur (2-3 lignes, <b>mot</b> surligné, <span class='f'>20 000 × 75%</span>)",
    "duree": 7.0 (optionnel, sinon calculée)}, ...]}
Règles d'écriture : darija en écriture arabe, termes techniques en français ; chiffres et calculs dans <span class='f'>…</span> ;
pas de point juste après un mot latin. 10 à 13 étapes : accroche, explication, chiffres, exemple calculé, conclusion « تابع الصفحة ».
--stills : une image de contrôle par étape (<id>_eNN.jpg), sans vidéo."""
import asyncio, sys, json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
async def one(b, p, out, stills):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto('file://' + HERE + '/explainer.html'); await pg.evaluate('document.fonts.ready')
    T = await pg.evaluate('p=>setup(p)', p); await pg.wait_for_timeout(200)
    base = os.path.join(out, p['id']); dur = T['dur']
    starts = [0] + T['hits']
    if stills:
        for k, s in enumerate(starts):
            e = (starts[k+1] if k+1 < len(starts) else dur)
            await pg.evaluate(f'render({e-0.05})'); await pg.screenshot(path=f'{base}_e{k+1:02d}.jpg', type='jpeg', quality=80)
        await pg.close(); print('durée', round(dur, 1), 's'); return
    tmp = base + '_tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(int(dur * 30)):
        await pg.evaluate(f'render({f/30})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=88))
    ff.stdin.close(); ff.wait(); await pg.close()
    subprocess.run(['python3', os.path.join(HERE, 'music.py'), str(dur), ','.join(str(round(h, 2)) for h in T['hits'])], cwd=out, check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', os.path.join(out, 'music.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'volume=0.18', '-c:a', 'aac', '-b:a', '160k', '-shortest', base + '.mp4'], check=True)
    os.remove(tmp); os.remove(os.path.join(out, 'music.wav'))
async def main():
    from playwright.async_api import async_playwright
    data = json.load(open(sys.argv[1])); out = sys.argv[2]; stills = '--stills' in sys.argv; os.makedirs(out, exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for p in data: await one(b, p, out, stills); print('ok', p['id'])
        await b.close()
asyncio.run(main())
