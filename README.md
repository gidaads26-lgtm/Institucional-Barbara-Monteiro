# Site de Bárbara Monteiro, Hipnoterapeuta Clínica

Site institucional de uma página. A pasta `site/` é o que vai para a hospedagem. A pasta `fonte/` é onde se edita.

## Estrutura

```
site/                     pronto para publicar (não editar à mão)
  index.html              página autocontida (CSS, JavaScript e fotos embutidas)
  og-image.jpg            imagem que aparece ao compartilhar o link (1200x630)
  apple-touch-icon.png    ícone do iPhone
  favicon-32.png          ícone da aba
fonte/
  template.html           layout, estilos, textos e efeitos
  build.py                dados da profissional e montagem do site
  gerar_imagens.py        gera og-image.jpg, as artes de compartilhamento e os ícones
  fotos/                  fotos originais
  img/                    fotos redimensionadas que entram no site
compartilhamento/         artes para Instagram (story e feed) e status do WhatsApp
vercel.json               publica a pasta site/ na Vercel, sem build
```

## Como atualizar

Precisa de Python 3 com Pillow (`pip install pillow`).

1. **Dados** (WhatsApp, Instagram, endereço, domínio, link do Google): edite as constantes no topo de `fonte/build.py`.
2. **Textos**: edite `fonte/template.html`. Os trechos com destaque amarelo ficam dentro de `<span class="mt">...</span>`.
3. **Fotos**: troque o arquivo em `fonte/fotos/` mantendo o nome (`hero.jpg`, `quem-sou-eu.jpg`, `consultorio.jpg`, `fachada.jpg`) e rode `python3 build.py --fotos`. A `hero.jpg` vai para o topo e a `quem-sou-eu.jpg` para a seção "Quem sou eu" e para a imagem de compartilhamento.

4. Rode `python3 build.py` dentro de `fonte/`. O site novo sai em `site/`.

## Publicar na Vercel

1. Suba esta pasta para um repositório no GitHub.
2. Na Vercel, importe o repositório. O `vercel.json` já aponta para `site/`, sem build.
3. Depois do primeiro deploy, copie o endereço final, coloque em `DOMINIO` no `build.py`, rode `python3 build.py` e publique de novo. Sem isso, a prévia do link no WhatsApp não aparece.
4. O WhatsApp guarda a prévia em cache. Ao trocar a `og-image.jpg`, aumente `OG_VERSAO` no `build.py`. Para testar, mande o link com `?v=2` (ou o número seguinte) no fim.

## Pendências

- Domínio final (hoje está `https://barbaramonteiro.vercel.app`, provisório).
- Link do perfil no Google Meu Negócio (`GOOGLE_NEGOCIO`). Sem ele, o ícone do rodapé abre o endereço no Google Maps.
- Depoimentos: a seção não aparece enquanto `DEPOIMENTOS` estiver vazio. Para exibir, é preciso acrescentar a seção ao `template.html`.
