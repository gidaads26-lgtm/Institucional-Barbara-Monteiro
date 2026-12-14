"""Gera a prévia do link (og-image.jpg, 1200x630), as artes para Instagram e WhatsApp
(pasta compartilhamento/) e os ícones do site.

Uso: python3 gerar_imagens.py PASTA_DE_SAIDA
É chamado pelo build.py. As fontes do site (Lora e Source Sans 3) são lidas do sistema;
se não existirem, troque os caminhos abaixo por outras fontes locais parecidas.
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
LORA = '/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
SANS = '/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf'

AREIA = (243, 230, 214); CAFE = (59, 42, 32); TINTA = (42, 34, 28)
SUAVE = (107, 93, 80); SOL = (251, 208, 7); PAPEL = (251, 246, 239); TEXTO = (61, 52, 44)


def fonte(caminho, tam, peso=b'Regular'):
    f = ImageFont.truetype(caminho, tam)
    try:
        f.set_variation_by_name(peso)
    except Exception:
        pass
    return f


def marca_texto(d, xy, texto, f, cor=TINTA, folga=10):
    """Desenha o texto com a faixa amarela de marca-texto atrás (assinatura do site)."""
    x, y = xy
    l, t, r, b = d.textbbox((x, y), texto, font=f)
    alt = b - t
    d.rounded_rectangle((l - folga, t + alt * 0.16, r + folga, b + alt * 0.12), radius=max(4, alt // 12), fill=SOL)
    d.text((x, y), texto, font=f, fill=cor)


def centro(d, y, texto, f, W, cor=TINTA, marca=False):
    w = d.textlength(texto, font=f)
    x = (W - w) / 2
    if marca:
        marca_texto(d, (x, y), texto, f, cor)
    else:
        d.text((x, y), texto, font=f, fill=cor)


def moldura(im, foto_path, caixa, borda, foco=(0.5, 0.25)):
    """Cola a foto recortada (cover) com moldura branca e sombra suave, como no topo do site."""
    x, y, w, h = caixa
    sombra = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sombra)
    ds.rounded_rectangle((x + 10, y + 40, x + w - 10, y + h + 30), radius=12, fill=(42, 34, 28, 95))
    sombra = sombra.filter(ImageFilter.GaussianBlur(28))
    im.paste(Image.alpha_composite(im.convert('RGBA'), sombra).convert('RGB'))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + w, y + h), radius=max(6, borda // 2), fill=(255, 255, 255))
    iw, ih = w - 2 * borda, h - 2 * borda
    foto = Image.open(foto_path).convert('RGB')
    esc = max(iw / foto.width, ih / foto.height)
    foto = foto.resize((round(foto.width * esc), round(foto.height * esc)), Image.LANCZOS)
    cx = min(max(0, round(foto.width * foco[0] - iw / 2)), foto.width - iw)
    cy = min(max(0, round(foto.height * foco[1] - ih / 2)), foto.height - ih)
    im.paste(foto.crop((cx, cy, cx + iw, cy + ih)), (x + borda, y + borda))


def selo(d, x, y, texto, f, h, centro_x=None):
    l, t, r, b = d.textbbox((0, 0), texto, font=f)
    w = (r - l) + h * 0.9
    if centro_x is not None:
        x = centro_x - w / 2
    d.rounded_rectangle((x, y, x + w, y + h), radius=h // 6, fill=CAFE)
    d.text((x + w / 2, y + h / 2), texto, font=f, fill=PAPEL, anchor='mm')


FOTO = os.path.join(AQUI, 'fotos', 'hero.jpg')  # mesma foto do topo do site


def og(saida):
    """Prévia do link (WhatsApp, Facebook, LinkedIn): 1200x630.
    O WhatsApp corta um quadrado no meio da imagem, por isso o rosto fica no centro."""
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), AREIA)
    moldura(im, FOTO, (395, 34, 410, 562), 12, foco=(0.56, 0.36))
    d = ImageDraw.Draw(im)
    f_nome = fonte(LORA, 54, b'Medium')
    f_prof = fonte(SANS, 25, b'SemiBold')
    d.text((50, 214), 'Bárbara', font=f_nome, fill=TINTA)
    d.text((50, 276), 'Monteiro', font=f_nome, fill=TINTA)
    d.text((52, 356), 'Hipnoterapeuta Clínica', font=f_prof, fill=SUAVE)
    d.text((52, 390), 'Especialista em ansiedade', font=f_prof, fill=SUAVE)
    xr = 850
    f_frase = fonte(LORA, 38, b'Medium')
    d.text((xr, 168), 'Cansou de viver', font=f_frase, fill=TINTA)
    d.text((xr, 216), 'em estado', font=f_frase, fill=TINTA)
    marca_texto(d, (xr, 264), 'de alerta?', f_frase, folga=7)
    f_cid = fonte(SANS, 23, b'Regular')
    d.text((xr, 344), 'Méier, Rio de Janeiro/RJ', font=f_cid, fill=SUAVE)
    d.text((xr, 373), 'e online', font=f_cid, fill=SUAVE)
    selo(d, xr, 430, 'Agende pelo WhatsApp', fonte(SANS, 23, b'Bold'), 54)
    d.rectangle((0, H - 8, W, H), fill=SOL)
    im.save(os.path.join(saida, 'og-image.jpg'), 'JPEG', quality=88, optimize=True, progressive=True)


def story(saida):
    """Story do Instagram e status do WhatsApp: 1080x1920 (texto fora das bordas de 250px)."""
    W, H = 1080, 1920
    im = Image.new('RGB', (W, H), AREIA)
    moldura(im, FOTO, (160, 660, 760, 930), 18, foco=(0.56, 0.33))
    d = ImageDraw.Draw(im)
    centro(d, 262, 'Bárbara Monteiro', fonte(LORA, 50, b'Medium'), W)
    centro(d, 326, 'Hipnoterapeuta Clínica', fonte(SANS, 32, b'SemiBold'), W, cor=SUAVE)
    f_t = fonte(LORA, 84, b'Medium')
    centro(d, 412, 'Cansou de viver em', f_t, W)
    centro(d, 508, 'estado de alerta?', f_t, W, marca=True)
    selo(d, 0, 1640, 'Agende pelo WhatsApp', fonte(SANS, 38, b'Bold'), 92, centro_x=W / 2)
    centro(d, 1752, 'Méier, Rio de Janeiro/RJ e online', fonte(SANS, 32, b'Regular'), W, cor=SUAVE)
    d.rectangle((0, H - 14, W, H), fill=SOL)
    im.save(os.path.join(saida, 'story-instagram-whatsapp.jpg'), 'JPEG', quality=90, optimize=True, progressive=True)


def feed(saida):
    """Post do feed do Instagram: 1080x1350."""
    W, H = 1080, 1350
    im = Image.new('RGB', (W, H), AREIA)
    moldura(im, FOTO, (70, 330, 520, 850), 16, foco=(0.56, 0.36))
    d = ImageDraw.Draw(im)
    f_t = fonte(LORA, 78, b'Medium')
    d.text((70, 96), 'Cansou de viver em', font=f_t, fill=TINTA)
    marca_texto(d, (70, 186), 'estado de alerta?', f_t)
    xr = 640
    f_txt = fonte(SANS, 34, b'Regular')
    for i, linha in enumerate(['Com hipnose, regressão', 'e PNL, ensinamos a', 'sua mente a sair do', 'modo automático.']):
        d.text((xr, 420 + i * 50), linha, font=f_txt, fill=TEXTO)
    f_nome = fonte(LORA, 44, b'Medium')
    d.text((xr, 700), 'Bárbara', font=f_nome, fill=TINTA)
    d.text((xr, 752), 'Monteiro', font=f_nome, fill=TINTA)
    f_prof = fonte(SANS, 28, b'SemiBold')
    d.text((xr, 818), 'Hipnoterapeuta Clínica', font=f_prof, fill=SUAVE)
    d.text((xr, 856), 'Especialista em ansiedade', font=f_prof, fill=SUAVE)
    selo(d, xr, 1000, 'Agende pelo WhatsApp', fonte(SANS, 30, b'Bold'), 76)
    d.text((xr, 1100), 'Méier, Rio de Janeiro/RJ', font=fonte(SANS, 28, b'Regular'), fill=SUAVE)
    d.text((xr, 1138), 'e online', font=fonte(SANS, 28, b'Regular'), fill=SUAVE)
    d.rectangle((0, H - 12, W, H), fill=SOL)
    im.save(os.path.join(saida, 'post-feed-instagram.jpg'), 'JPEG', quality=90, optimize=True, progressive=True)


def icone(saida, tam, nome):
    S = 512
    im = Image.new('RGB', (S, S), CAFE)
    d = ImageDraw.Draw(im)
    f = fonte(LORA, 330, b'Medium')
    d.rounded_rectangle((120, 318, 400, 388), radius=14, fill=SOL)
    d.text((S / 2, S / 2 + 6), 'B', font=f, fill=PAPEL, anchor='mm')
    im.resize((tam, tam), Image.LANCZOS).save(os.path.join(saida, nome), 'PNG')


if __name__ == '__main__':
    saida = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(saida, exist_ok=True)
    og(saida)
    redes = os.path.join(AQUI, '..', 'compartilhamento')
    os.makedirs(redes, exist_ok=True)
    story(redes)
    feed(redes)
    icone(saida, 180, 'apple-touch-icon.png')
    icone(saida, 32, 'favicon-32.png')
    print('imagens geradas em', saida)
