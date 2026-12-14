"""Monta o site da Bárbara Monteiro.

Uso: python3 build.py
Lê template.html e as fotos de img/, e escreve o site pronto em ../site/
(index.html autocontido, og-image.jpg, apple-touch-icon.png e favicon-32.png).

Para atualizar dados, mude só as constantes abaixo e rode de novo.
Para trocar uma foto, substitua o arquivo em fotos/ e rode preparar_fotos() (fim do arquivo).
"""
import base64, json, os, subprocess, sys
from urllib.parse import quote

# ---------------- dados da profissional ----------------
NOME = 'Bárbara Monteiro'
PRIMEIRO_NOME = 'Bárbara'
PROFISSAO = 'Hipnoterapeuta Clínica'
LINHA_CAB = 'Hipnoterapeuta'
WHATSAPP = '5521966725126'          # DDI + DDD + número, só números
INSTAGRAM = 'https://www.instagram.com/barbaracris.monteiro/'
GOOGLE_NEGOCIO = ''                 # link do perfil no Google Meu Negócio; vazio = busca no Google Maps
ENDERECO = 'Galeria Oxford, R. Dias da Cruz, 188, Loja 239, Méier, Rio de Janeiro/RJ, CEP 20720-012'
RUA = 'R. Dias da Cruz, 188, Loja 239, Galeria Oxford'
BAIRRO, CIDADE_NOME, UF, CEP = 'Méier', 'Rio de Janeiro', 'RJ', '20720-012'
CIDADE = 'Méier, Rio de Janeiro/RJ'
DESCRICAO = ('Hipnoterapeuta clínica especialista em ansiedade no Méier, Rio de Janeiro, e online. '
             'Hipnose, regressão e PNL com o Método V.E.')

# ---------------- publicação ----------------
DOMINIO = 'https://barbaramonteiro.vercel.app'   # troque pelo endereço final, sem barra no fim
OG_VERSAO = 2                                     # aumente a cada troca da imagem de compartilhamento

# ---------------- depoimentos ----------------
# Sem depoimentos reais e autorizados, a seção não aparece. Formato: {'nome':..., 'tema':..., 'texto':...}
DEPOIMENTOS = []

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', 'site')

IC_WA = ('<svg class="ic-wa" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 20.5l1.3-4.1A8.5 8.5 0 1 1 8 19.6z"/>'
         '<path d="M9 8.6c.2-.5.6-.6.9-.6h.5c.2 0 .4.1.5.4l.7 1.6c.1.2 0 .5-.1.6l-.5.6c.4.9 1.2 1.7 2.1 2.1l.6-.5c.2-.1.4-.2.6-.1l1.6.7'
         'c.3.1.4.3.4.5v.5c0 .3-.2.7-.6.9-.6.3-1.6.4-3-.4a8.3 8.3 0 0 1-3.2-3.2c-.8-1.4-.7-2.4-.5-3.1z" fill="currentColor" stroke="none"/></svg>')
IC_IG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/>'
         '<circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".9" fill="currentColor" stroke="none"/></svg>')


def b64(nome):
    with open(os.path.join(AQUI, 'img', nome), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()


def wa(msg):
    return 'https://wa.me/' + WHATSAPP + '?text=' + quote(msg)


def main():
    mapa = 'https://www.google.com/maps/search/?api=1&query=' + quote('Galeria Oxford, Rua Dias da Cruz 188, Méier, Rio de Janeiro')
    google = GOOGLE_NEGOCIO or 'https://www.google.com/maps/search/?api=1&query=' + quote(NOME + ' hipnoterapeuta ' + RUA + ' ' + BAIRRO)
    jsonld = {
        '@context': 'https://schema.org', '@type': 'ProfessionalService',
        'name': NOME + ' | ' + PROFISSAO, 'description': DESCRICAO,
        'url': DOMINIO + '/', 'image': DOMINIO + '/og-image.jpg', 'telephone': '+' + WHATSAPP,
        'address': {'@type': 'PostalAddress', 'streetAddress': RUA, 'addressLocality': CIDADE_NOME,
                    'addressRegion': UF, 'postalCode': CEP, 'addressCountry': 'BR'},
        'areaServed': ['Rio de Janeiro', 'Online'], 'sameAs': [INSTAGRAM] + ([GOOGLE_NEGOCIO] if GOOGLE_NEGOCIO else []),
    }
    dados = {
        'NOME': NOME, 'PRIMEIRO_NOME': PRIMEIRO_NOME, 'PROFISSAO': PROFISSAO, 'LINHA_CAB': LINHA_CAB,
        'DESCRICAO': DESCRICAO, 'DOMINIO': DOMINIO, 'OGV': str(OG_VERSAO), 'CIDADE': CIDADE,
        'WHATS': WHATSAPP, 'GOOGLE_LABEL': 'Perfil no Google' if GOOGLE_NEGOCIO else 'Ver no Google Maps', 'INSTAGRAM': INSTAGRAM, 'GOOGLE': google, 'MAPA': mapa, 'ENDERECO': ENDERECO,
        'WA_AGENDAR': wa(f'Olá, {PRIMEIRO_NOME}! Vim pelo site e gostaria de agendar uma consulta de avaliação.'),
        'WA_DUVIDA': wa(f'Olá, {PRIMEIRO_NOME}! Vim pelo site e tenho uma dúvida sobre a hipnoterapia.'),
        'JSONLD': json.dumps(jsonld, ensure_ascii=False),
        'IC_WA': IC_WA, 'IC_IG': IC_IG,
        'IMG_HERO': b64('hero.jpg'), 'IMG_SOBRE': b64('sobre.jpg'),
        'IMG_CONS': b64('consultorio.jpg'), 'IMG_FACH': b64('fachada.jpg'),
    }
    html = open(os.path.join(AQUI, 'template.html'), encoding='utf-8').read()
    for k, v in dados.items():
        html = html.replace('%%' + k + '%%', v)
    if '%%' in html:
        sys.exit('Ficou algum campo sem preencher: ' + html[html.index('%%'):html.index('%%') + 40])
    os.makedirs(SAIDA, exist_ok=True)
    with open(os.path.join(SAIDA, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    subprocess.run([sys.executable, os.path.join(AQUI, 'gerar_imagens.py'), SAIDA], check=True)
    print('index.html:', os.path.getsize(os.path.join(SAIDA, 'index.html')) // 1024, 'KB')


def preparar_fotos():
    """Redimensiona as fotos de fotos/ para img/ (máx. 1000px de largura, comprimidas)."""
    from PIL import Image, ImageFilter
    os.makedirs(os.path.join(AQUI, 'img'), exist_ok=True)
    for src, dst, w in [('hero.jpg', 'hero.jpg', 860), ('quem-sou-eu.jpg', 'sobre.jpg', 760),
                        ('consultorio.jpg', 'consultorio.jpg', 720), ('fachada.jpg', 'fachada.jpg', 560)]:
        im = Image.open(os.path.join(AQUI, 'fotos', src)).convert('RGB')
        pequena = im.width < w
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        if pequena:
            im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=2))
        im.save(os.path.join(AQUI, 'img', dst), 'JPEG', quality=80 if pequena else 74, optimize=True, progressive=True)


if __name__ == '__main__':
    if '--fotos' in sys.argv:
        preparar_fotos()
    main()
