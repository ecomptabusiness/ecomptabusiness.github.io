"""Vidéos TikTok « quiz » pour @excel.pro.max (1080x1920, ~16,5 s, musique douce).
Usage : python3 gen_tiktok.py contenu.json dossier_sortie [--stills]
contenu.json = liste de :
 {"id": "2026-12-23_tk", "question": "texte darija (HTML <b>..</b> pour surligner)",
  "options": ["...", "...", "...", "..."], "bonne": 0-3, "explication": "1-2 phrases courtes",
  (Texte arabe + mots français : jamais de point juste après un mot latin ; séparer les phrases par <br> ;
   formule ou calcul en français dans <span class='f'>...</span> pour garder le sens gauche→droite)
  "tag": "optionnel (défaut 🧠 سؤال اليوم)", "promo": false, "promo_q": "optionnel (question de la carte finale eCompta)"}
--stills : écrit seulement 3 images de contrôle <id>_s1/2/3.jpg (question, compte à rebours, réponse) sans vidéo.
Dépendances : pip install playwright numpy scipy soundfile ; python3 -m playwright install chromium ; ffmpeg."""
import asyncio, sys, json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
async def one(b, p, out, stills):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto('file://' + HERE + '/quiz.html'); await pg.evaluate('document.fonts.ready')
    T = await pg.evaluate('p=>setup(p)', p); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
    base = os.path.join(out, p['id'])
    if stills:
        for k, t in enumerate([2.0, 5.0, 10.5, 15.5]):
            await pg.evaluate(f'render({t})'); await pg.screenshot(path=f'{base}_s{k+1}.jpg', type='jpeg', quality=80)
        await pg.close(); return
    dur = T['dur']; tmp = base + '_tmp.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(int(dur * 30)):
        await pg.evaluate(f'render({f/30})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=90))
    ff.stdin.close(); ff.wait(); await pg.close()
    subprocess.run(['python3', os.path.join(HERE, 'music.py'), str(dur), f"0.9,{T['rev']},{T['end']}"], cwd=out, check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', os.path.join(out, 'music.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'volume=0.6', '-c:a', 'aac', '-b:a', '160k', '-shortest', base + '.mp4'], check=True)
    os.remove(tmp); os.remove(os.path.join(out, 'music.wav'))
async def main():
    from playwright.async_api import async_playwright
    data = json.load(open(sys.argv[1])); out = sys.argv[2]; stills = '--stills' in sys.argv; os.makedirs(out, exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for p in data: await one(b, p, out, stills); print('ok', p['id'])
        await b.close()
asyncio.run(main())
