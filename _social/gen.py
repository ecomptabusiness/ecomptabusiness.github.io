"""Générateur des images Instagram eCompta Business (1080x1350).
Usage : python3 gen.py contenu.json dossier_sortie
contenu.json = liste de posts :
  {"id": "2026-12-15_1", "type": "liste", "tag": "FICHE PRATIQUE", "couleur": "FICHE",
   "titre": "...", "intro": "...", "items": [["gros texte", "petit texte"], ...], "note": "optionnel"}
  {"id": "...", "type": "quiz", "question": "...", "options": ["A", "B", "C", "D"], "bonne": 1, "explication": "..."}
Couleurs : LF (orange, actualité/lois), QUIZ (violet), FICHE (vert), AGENDA (rouge), ASTUCE (bleu).
Un quiz produit 2 images : <id>_q.jpg et <id>_r.jpg ; une liste produit <id>.jpg.
Dépendances : pip install cairocffi ; police Inter (fallback DejaVu Sans)."""
import sys, json, math, os, cairocffi as cairo
W, H = 1080, 1350
NAVY = (.06, .11, .28); BLUE = (.145, .388, .922); SOFT = (.35, .40, .52); GREEN = (.06, .55, .32)
ACC = {'LF': (.85, .45, .05), 'QUIZ': (.49, .23, .93), 'FICHE': (.06, .55, .45), 'AGENDA': (.86, .15, .15), 'REP': GREEN, 'ASTUCE': BLUE}
def rrect(c, x, y, w, h, r):
    c.new_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def font(c, size, bold=True, fam='Inter'):
    c.select_font_face(fam, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def text(c, s, x, y, size, rgb=(1, 1, 1), bold=True, align='l', fam='Inter'):
    font(c, size, bold, fam); e = c.text_extents(s)[4]
    xx = x - (e if align == 'r' else e / 2 if align == 'c' else 0); c.set_source_rgb(*rgb); c.move_to(xx, y); c.show_text(s); return e
def nb(s):
    for a in (' %', ' DH', ' ÷', ' MDH', ' €', ' j'): s = s.replace(a, ' ' + a[1:])
    return s
def wrap(c, s, size, maxw, bold=True, fam='Inter Display'):
    font(c, size, bold, fam); lines = []; cur = ''
    for w in nb(s).split(' '):
        t = (cur + ' ' + w).strip()
        if c.text_extents(t)[4] > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur); return lines
def base(tag, acc, page=None):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_rgb(.965, .972, .99); c.paint(); c.set_source_rgb(*acc); c.rectangle(0, 0, W, 14); c.fill()
    font(c, 28); tw = c.text_extents(tag)[4]; c.set_source_rgb(*acc); rrect(c, 70, 70, tw + 48, 56, 28); c.fill(); text(c, tag, 94, 108, 28)
    if page: text(c, page, W - 70, 108, 28, rgb=SOFT, align='r')
    c.set_source_rgb(*NAVY); c.rectangle(0, H - 120, W, 120); c.fill()
    t = 64; lx, ly = 70, H - 92
    g = cairo.LinearGradient(lx, ly, lx + t, ly + t); g.add_color_stop_rgb(0, .23, .51, .96); g.add_color_stop_rgb(1, .15, .39, .92); c.set_source(g); rrect(c, lx, ly, t, t, 15); c.fill()
    text(c, 'e', lx + t / 2, ly + t * .72, t * .78, align='c', fam='Inter Display')
    text(c, 'eCompta Business', 152, H - 66, 32, fam='Inter Display'); text(c, 'Comptabilité & fiscalité au Maroc', 152, H - 32, 24, rgb=(.65, .75, .95), bold=False)
    text(c, 'Enregistrez ce post', W - 70, H - 50, 26, align='r')
    return s, c
def title(c, txt, y, size=70, col=NAVY):
    for ln in wrap(c, txt, size, W - 140): text(c, ln, 70, y, size, rgb=col, fam='Inter Display'); y += size * 1.15
    return y
def para(c, txt, y, size=34, col=SOFT, x=70, maxw=W - 140, bold=False):
    for ln in wrap(c, txt, size, maxw, bold=bold, fam='Inter'): text(c, ln, x, y, size, rgb=col, bold=bold); y += size * 1.4
    return y
def save(s, out):
    s.write_to_png(out[:-4] + '.png')
    try:
        from PIL import Image; Image.open(out[:-4] + '.png').convert('RGB').save(out, quality=92); os.remove(out[:-4] + '.png')
    except ImportError: pass
def liste(out, p):
    acc = ACC.get(p.get('couleur', 'FICHE'), BLUE); items = p['items']; note = p.get('note')
    s, c = base(p['tag'], acc); y = title(c, p['titre'], 235); y = para(c, p.get('intro', ''), y + 5) + 20 if p.get('intro') else y + 20
    n = len(items); avail = H - 150 - y - (60 if note else 0); hh = min(205, (avail - 18 * (n - 1)) / n)
    for big, small in items:
        c.set_source_rgb(1, 1, 1); rrect(c, 70, y, W - 140, hh, 22); c.fill()
        c.set_source_rgba(*NAVY, .08); c.set_line_width(2); rrect(c, 70, y, W - 140, hh, 22); c.stroke()
        c.set_source_rgb(*acc); rrect(c, 70, y, 10, hh, 5); c.fill(); yy = y + 58
        for ln in wrap(c, big, 40, W - 240): text(c, ln, 110, yy, 40, rgb=NAVY, fam='Inter Display'); yy += 46
        para(c, small, yy + 4, 30, x=110, maxw=W - 240); y += hh + 18
    if note: para(c, note, H - 150, 22, col=(.5, .55, .62))
    save(s, out)
def quiz(outq, outr, p):
    acc = ACC['QUIZ']; q, opts, good = p['question'], [nb(o) for o in p['options']], p['bonne']
    s, c = base('QUIZ', acc, '1/2'); y = title(c, q, 240, 62) + 30
    for i, o in enumerate(opts):
        c.set_source_rgb(1, 1, 1); rrect(c, 70, y, W - 140, 120, 24); c.fill()
        c.set_source_rgba(*NAVY, .1); c.set_line_width(2); rrect(c, 70, y, W - 140, 120, 24); c.stroke()
        c.set_source_rgb(*acc); c.arc(140, y + 60, 34, 0, 2 * math.pi); c.fill(); text(c, 'ABCD'[i], 140, y + 73, 36, align='c')
        text(c, o, 200, y + 73, 38, rgb=NAVY); y += 142
    text(c, 'Votre réponse en commentaire, puis glissez →', W / 2, H - 175, 32, rgb=acc, align='c', fam='DejaVu Sans'); save(s, outq)
    s, c = base('RÉPONSE', ACC['REP'], '2/2'); y = title(c, q, 240, 46, col=SOFT) + 20
    for i, o in enumerate(opts):
        ok = i == good
        c.set_source_rgb(*((.86, .97, .9) if ok else (1, 1, 1))); rrect(c, 70, y, W - 140, 96, 22); c.fill()
        c.set_source_rgba(*(GREEN + (1,) if ok else NAVY + (.1,))); c.set_line_width(4 if ok else 2); rrect(c, 70, y, W - 140, 96, 22); c.stroke()
        text(c, ('✓ ' if ok else '') + 'ABCD'[i] + '.  ' + o, 110, y + 62, 34, rgb=GREEN if ok else (.6, .63, .7), fam='DejaVu Sans' if ok else 'Inter'); y += 112
    para(c, p['explication'], y + 30, 32, col=NAVY); save(s, outr)
if __name__ == '__main__':
    posts = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    for p in posts:
        if p['type'] == 'quiz': quiz(f"{out}/{p['id']}_q.jpg", f"{out}/{p['id']}_r.jpg", p)
        else: liste(f"{out}/{p['id']}.jpg", p)
        print('ok', p['id'])
