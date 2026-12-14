"""Gera a imagem de compartilhamento (og-image.jpg, 1200x630) e os ícones do site.

Uso: python3 gerar_imagens.py PASTA_DE_SAIDA
É chamado pelo build.py. As fontes do site (Lora e Source Sans 3) são lidas do sistema;
se não existirem, troque os caminhos abaixo por outras fontes locais parecidas.
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
LORA = '/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
SANS = '/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf'

AREIA = (243, 230, 214); CAFE = (59, 42, 32); TINTA = (42, 34, 28)
SUAVE = (107, 93, 80); SOL = (251, 208, 7); PAPEL = (251, 246, 239)


def fonte(caminho, tam, peso=b'Regular'):
    f = ImageFont.truetype(caminho, tam)
    try:
        f.set_variation_by_name(peso)
    except Exception:
        pass
    return f


def marca_texto(d, xy, texto, f, cor=TINTA):
    """Desenha o texto com uma faixa amarela atrás (assinatura do site)."""
    x, y = xy
    l, t, r, b = d.textbbox((x, y), texto, font=f)
    alt = b - t
    d.rounded_rectangle((l - 8, t + alt * 0.18, r + 8, b + 6), radius=6, fill=SOL)
    d.text((x, y), texto, font=f, fill=cor)
    return b


def og(saida):
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), AREIA)
    d = ImageDraw.Draw(im)
    # foto no centro: a miniatura quadrada do WhatsApp corta o meio da imagem
    # usa a foto em pé (alta resolução), mesmo que ela esteja no "Quem sou eu"
    foto = Image.open(os.path.join(AQUI, 'fotos', 'quem-sou-eu.jpg')).convert('RGB')
    fw = 430
    alt = 720  # um pouco mais alta que a imagem, para cortar da cintura para cima
    larg = round(foto.width * alt / foto.height)
    foto = foto.resize((larg, alt), Image.LANCZOS)
    xc = (larg - fw) // 2
    foto = foto.crop((xc, 20, xc + fw, 20 + H))
    x0 = (W - fw) // 2
    im.paste(foto, (x0, 0))
    # coluna esquerda: nome e profissão
    f_nome = fonte(LORA, 58, b'Medium')
    f_prof = fonte(SANS, 26, b'SemiBold')
    d.text((48, 210), 'Bárbara', font=f_nome, fill=TINTA)
    d.text((48, 276), 'Monteiro', font=f_nome, fill=TINTA)
    d.text((50, 362), 'Hipnoterapeuta Clínica', font=f_prof, fill=SUAVE)
    d.text((50, 396), 'Especialista em ansiedade', font=f_prof, fill=SUAVE)
    # coluna direita: frase, cidade e selo
    xr = x0 + fw + 40
    f_frase = fonte(LORA, 40, b'Medium')
    d.text((xr, 170), 'Cansou de viver', font=f_frase, fill=TINTA)
    d.text((xr, 220), 'em estado', font=f_frase, fill=TINTA)
    marca_texto(d, (xr, 270), 'de alerta?', f_frase)
    f_cid = fonte(SANS, 24, b'Regular')
    d.text((xr, 350), 'Méier, Rio de Janeiro/RJ', font=f_cid, fill=SUAVE)
    d.text((xr, 380), 'e online', font=f_cid, fill=SUAVE)
    f_selo = fonte(SANS, 24, b'Bold')
    selo = 'Agende pelo WhatsApp'
    l, t, r, b = d.textbbox((0, 0), selo, font=f_selo)
    d.rounded_rectangle((xr, 440, xr + (r - l) + 40, 440 + 56), radius=8, fill=CAFE)
    d.text((xr + 20, 440 + 28), selo, font=f_selo, fill=PAPEL, anchor='lm')
    d.rectangle((0, H - 8, W, H), fill=SOL)
    im.save(os.path.join(saida, 'og-image.jpg'), 'JPEG', quality=86, optimize=True, progressive=True)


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
    icone(saida, 180, 'apple-touch-icon.png')
    icone(saida, 32, 'favicon-32.png')
    print('imagens geradas em', saida)
