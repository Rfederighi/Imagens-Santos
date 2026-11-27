# Imagens Santos

Fotos usadas nos e-mails do SmartPlan "Bairros de Santos" da KW Mar Imóveis (Santos e os 7 bairros de praia, do Canal 1 ao Canal 7).

- As fotos ficam em `fotos/` e são servidas direto daqui nos HTMLs, pelo endereço `https://raw.githubusercontent.com/rfederighi/imagens-santos/main/fotos/<arquivo>`.
- A lista de fotos está em `scripts/fotos.json`. Ao mudar a lista, a automação em `.github/workflows/baixar-fotos.yml` baixa as fotos do Wikimedia Commons, redimensiona para e-mail (capa com 1200 px, foto de apoio com 1072 px) e grava aqui.
- Autor e licença de cada foto ficam em `fotos/CREDITOS.md`. As licenças CC exigem manter o crédito.
- Para trocar uma foto do Commons por uma foto própria (ex.: Drone Fabiano), basta gravar o arquivo em `fotos/` com o mesmo nome e tirá-lo de `fotos.json`.
