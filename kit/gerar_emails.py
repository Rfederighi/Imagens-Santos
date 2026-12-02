# Gera os 8 e-mails HTML (Santos + 7 bairros) do SmartPlan KW Mar. Uso: python3 gerar_emails.py
import html, os, re
D=os.path.dirname(os.path.abspath(__file__))
U=lambda s: re.sub(r'\?utm_.*$','',s)
RAW="https://raw.githubusercontent.com/rfederighi/imagens-santos/main/fotos/padrao/"
REPO="https://raw.githubusercontent.com/rfederighi/imagens-santos/main/"
IMG={
"Jardim da Praia de Santos.jpg":RAW+"santos-capa.jpg",
"Encontro canal, praia e por do sol.jpg":RAW+"santos-2.jpg",
"Ilha Urubuqueçaba.jpg":RAW+"jose-menino-capa.jpg",
"Orquidário Municipal de Santos (36566252891).jpg":RAW+"jose-menino-2.jpg",
"Posto 2.jpg":RAW+"pompeia-capa.jpg",
"Canal de Santos 2.jpg":RAW+"pompeia-2.jpg",
"Foto da Praia de Gonzaga, Santos.jpg":RAW+"gonzaga-capa.jpg",
"Praça da Independência e o Monumento dos Andradas - panoramio.jpg":RAW+"gonzaga-2.jpg",
"FP Benedicto Calixto 01.jpg":RAW+"boqueirao-capa.jpg",
"Canal 4 - panoramio.jpg":RAW+"boqueirao-2.jpg",
"Igreja de Santo Antonio do Embaré - panoramio.jpg":RAW+"embare-capa.jpg",
"Praia do Embaré (2762171693).jpg":RAW+"embare-2.jpg",
"Praia da Aparecida - Santos (3049727373).jpg":RAW+"aparecida-capa.jpg",
"Canal 5 adentrando na praia de Santos.jpg":RAW+"aparecida-2.jpg",
"Santos - Ponta da Praia.jpg":RAW+"ponta-da-praia-capa.jpg",
"Museu de Pesca de Santos - Santos - 20250328154732.JPG":RAW+"ponta-da-praia-2.jpg",
}
# Campos a trocar antes de subir no Command
F=dict(NOME='{{primeiro_nome}}', LINK_CONTATO='https://marimoveis.kw.com/pt-br/', SITE='https://marimoveis.kw.com/pt-br/', SITE_TXT='marimoveis.kw.com',
       INSTAGRAM='https://www.instagram.com/kwmarimoveis/', WHATSAPP='https://wa.me/5513981131010', LOGO='https://raw.githubusercontent.com/rfederighi/imagens-santos/main/logos/kw-mar-horizontal-fundo-escuro.png', SITE_LABEL='Site', DESCADASTRO='{{link_descadastro}}')
E=[
 dict(arq='00-santos', canal=None, nome='Santos', apelo='A vida fica mais feliz na praia!',
  cores=('#2E7D4F','#0B4F8A','#F2C14E','#F1E4C8'),
  assunto='5.335 metros de jardim de frente para o mar', pre='O recorde que liga os 7 bairros de praia de Santos.',
  ctx=['Em 2002, o Guinness reconheceu o jardim da orla de Santos como o maior jardim frontal de praia do mundo. São 5.335 metros de canteiros, palmeiras e amendoeiras, do José Menino à Ponta da Praia.',
       'Por trás da paisagem há engenharia. No começo do século XX, os canais de Saturnino de Brito drenaram a planície e até hoje organizam a cidade: cada canal marca a passagem de um bairro para o outro. Nos próximos meses, vamos apresentar os sete bairros da orla, um de cada vez, na ordem dos canais.'],
  fazer=[('Orla de bicicleta','A ciclovia acompanha a praia inteira. Dá para sair do José Menino e chegar à Ponta da Praia sem perder o mar de vista.'),
         ('Bonde no Centro Histórico','O bonde turístico passa entre os casarões da época em que Santos era a capital do café.'),
         ('Museu do Café','Funciona na antiga Bolsa Oficial do Café, inaugurada em 1922.'),
         ('Pôr do sol no canal','Ver o fim de tarde onde um canal encontra o mar é um dos programas mais santistas que existem.')],
  fotos=['Jardim da Praia de Santos.jpg','Encontro canal, praia e por do sol.jpg'],
  cred='Fotos: VicTrindade (CC BY-SA 4.0) e EduardoMoraes1970 (CC BY-SA 4.0), Wikimedia Commons'),
 dict(arq='01-jose-menino', canal=1, nome='José Menino', apelo='Natureza, surfe e qualidade de vida',
  cores=('#138C96','#2F6B3A','#F08A5D','#E8F4F2'),
  assunto='Ilha, orquídeas e onda no mesmo bairro', pre='José Menino, o primeiro bairro da orla de Santos.',
  ctx=['O nome vem de José Honório Bueno, lavrador dono de terras na região e conhecido pelo jeito brincalhão, "de menino". O apelido pegou e batizou o primeiro bairro da orla, na divisa com São Vicente, de frente para a Ilha Urubuqueçaba.',
       'Foi em Santos que o surfe começou a se desenvolver no Brasil, ainda nos anos 1930, e o José Menino guarda esse jeito de viver: gente na água cedo, bicicleta na orla e muito verde por perto.'],
  fazer=[('Orquidário','São 22.240 m² de Mata Atlântica no meio da cidade, com orquídeas e animais. Programa certo para ir com as crianças.'),
         ('Primeira aula de surfe','As ondas calmas de Santos são boas para quem está começando a surfar.'),
         ('Caminhada até o Emissário','Na ponta do Emissário Submarino fica o monumento de Tomie Ohtake, com vista para a Ilha Urubuqueçaba.'),
         ('Um pedaço da Inglaterra','O Santos Athletic Club, o "Clube dos Ingleses", é de 1889. A All Saints Church, de 1918, tem estilo neogótico inglês.')],
  fotos=['Ilha Urubuqueçaba.jpg','Orquidário Municipal de Santos (36566252891).jpg'],
  cred='Fotos: Fpa1981 (CC BY-SA 4.0) e Sasha India (CC BY 2.0), Wikimedia Commons'),
 dict(arq='02-pompeia', canal=2, nome='Pompéia', apelo='Charme e tranquilidade',
  cores=('#5F80A3','#4A4E57','#E7BFB2','#F6F1EA'),
  assunto='O bairro que os moradores pediram para existir', pre='Pompéia: praia sem agito, entre o Canal 1 e o Canal 2.',
  ctx=['Durante décadas, os moradores chamaram de Pompéia a faixa entre o Canal 1 e o Canal 2, mesmo que no papel ela ainda fosse José Menino. Em 1998, o Plano Diretor de Santos atendeu ao pedido e criou o bairro.',
       'O nome vem da Igreja de Nossa Senhora do Rosário de Pompéia, bem no centro do bairro. A Pompéia é residencial, com padaria, restaurante e mercado a pé, e uma praia com menos movimento que a dos vizinhos.'],
  fazer=[('Caminhada no fim da tarde','Nesse trecho, o jardim da orla é mais calmo. Bom para andar sem pressa depois do trabalho.'),
         ('Igreja do Rosário de Pompéia','A igreja que deu nome ao bairro é o ponto de referência de quem mora ali.'),
         ('Café de vizinhança','Padarias e cafés a uma ou duas quadras da areia, onde o atendente já sabe o seu pedido.'),
         ('Praia em dia de semana','Para quem trabalha de casa, a praia vira extensão da rotina: pausa do almoço com o pé na areia.')],
  fotos=['Posto 2.jpg','Canal de Santos 2.jpg'],
  cred='Fotos: Santista1982 (domínio público) e Raphaela Duarte (CC BY-SA 4.0), Wikimedia Commons'),
 dict(arq='03-gonzaga', canal=3, nome='Gonzaga', apelo='Gastronomia, comércio e conveniência',
  cores=('#E0A526','#1F2A44','#3E7C59','#F4EFE6'), ink='#1F2A44',
  assunto='Um bar deu nome ao bairro mais movimentado de Santos', pre='Gonzaga: três shoppings, cinema e praia, tudo a pé.',
  ctx=['Em 1889, o Bar do Gonzaga, de Luís Antônio Gonzaga, era parada dos bondes que levavam o Centro até a praia. O bar virou referência para os passageiros, e o nome ficou com o bairro.',
       'No começo do século XX, o Parque Balneário reunia festas e cassino. Em 1977, no mesmo terreno, abriu o Shopping Parque Balneário, o primeiro da cidade. Hoje o Gonzaga tem três shoppings, cinemas, hotéis e restaurantes a poucas quadras uns dos outros.'],
  fazer=[('Praça da Independência','O Monumento aos Andradas e o espelho d\'água marcam o ponto de encontro e de comemoração da cidade.'),
         ('Jantar e cinema sem carro','Restaurante, sessão e sorvete na volta, tudo no mesmo quarteirão.'),
         ('Três shoppings a pé','Parque Balneário, Miramar e Pátio Iporanga ficam no mesmo bairro, a poucas quadras da areia.'),
         ('Calçadão no fim da tarde','O trecho mais movimentado da orla, para ver a cidade passar.')],
  fotos=['Foto da Praia de Gonzaga, Santos.jpg','Praça da Independência e o Monumento dos Andradas - panoramio.jpg'],
  cred='Fotos: VictorAyabe (CC0) e Emilio Pechini (CC BY 3.0), Wikimedia Commons'),
 dict(arq='04-boqueirao', canal=4, nome='Boqueirão', apelo='Cultura e tradição',
  cores=('#7A2E3A','#3F6E8C','#C08A3E','#F5EEDF'),
  assunto='A primeira praia de Santos a receber turistas', pre='Boqueirão: o caminho que vai para o mar.',
  ctx=['Boqueirão quer dizer "caminho que vai para o mar". Era por ali, pelo antigo Caminho Velho da Barra, que se chegava à praia, e foi a primeira praia de Santos a receber visitantes para o banho de mar.',
       'Em 1963, o bairro ganhou o Super Centro Comercial do Boqueirão, com 205 lojas, apontado como o primeiro grande centro comercial da América Latina e aberto até hoje. O Boqueirão mistura ruas arborizadas, famílias tradicionais e quem chega de São Paulo para morar perto do mar.'],
  fazer=[('Pinacoteca Benedicto Calixto','Um casarão histórico na orla dedicado ao pintor que mais retratou Santos e o litoral.'),
         ('Jardim do casarão','Depois da exposição, vale sentar no jardim da Pinacoteca, de frente para a praia.'),
         ('Super Centro do Boqueirão','O centro comercial que abriu em 1963 segue funcionando, com comércio de rua e serviços.'),
         ('Ruas arborizadas','Bom bairro para caminhar: sombra, casas bem cuidadas e tudo perto.')],
  fotos=['FP Benedicto Calixto 01.jpg','Canal 4 - panoramio.jpg'],
  cred='Fotos: Sturm (CC BY-SA 4.0) e Emilio Pechini (CC BY 3.0), Wikimedia Commons'),
 dict(arq='05-embare', canal=5, nome='Embaré', apelo='Vida em família e identidade santista',
  cores=('#C9577F','#2D4E86','#5C8A4A','#FAF6F2'),
  assunto='Antes, toda a praia de Santos se chamava Embaré', pre='Embaré: a paineira, a basílica e a vida em família.',
  ctx=['Embaré vem do tupi e quer dizer paineira, a árvore de tronco "barrigudo". No passado, a praia inteira, da Ponta da Praia ao José Menino, tinha esse nome. O bairro foi fundado em 16 de setembro de 1875.',
       'No coração do Embaré fica a Basílica de Santo Antônio, ligada ao Barão de Embaré. Em volta dela cresceu um bairro de famílias, onde escola, feira e praia cabem no mesmo trajeto.'],
  fazer=[('Basílica de Santo Antônio do Embaré','A igreja é o cartão-postal do bairro. À noite, iluminada, fica ainda mais bonita.'),
         ('Domingo de praia em família','Faixa de areia larga e jardim da orla para as crianças correrem.'),
         ('Feira e comércio de bairro','O dia a dia resolvido a pé, com a cara de cidade em que todo mundo se conhece.'),
         ('Bicicleta pela orla','A ciclovia passa na frente do bairro e liga o Embaré aos vizinhos.')],
  fotos=['Igreja de Santo Antonio do Embaré - panoramio.jpg','Praia do Embaré (2762171693).jpg'],
  cred='Fotos: Emilio Pechini (CC BY 3.0 e CC BY 2.0), Wikimedia Commons'),
 dict(arq='06-aparecida', canal=6, nome='Aparecida', apelo='Lazer e infraestrutura',
  cores=('#1F4E9A','#2A8C82','#F2B400','#EEF3FA'),
  assunto='Onde Santos já teve um hipódromo', pre='Aparecida: SESC, shopping e praia, tudo por perto.',
  ctx=['A Aparecida é o segundo bairro mais populoso de Santos, com cerca de 36 mil moradores entre os canais 5 e 6. O nome vem da Igreja de Nossa Senhora Aparecida, na praça junto à Avenida Affonso Penna.',
       'Nos anos 1920, havia ali um hipódromo. Hoje o bairro reúne o SESC Santos, shopping, cinemas, escolas e feiras. Para quem quer praia sem abrir mão de serviços, é um dos endereços mais completos da orla.'],
  fazer=[('SESC Santos','Teatro com acústica elogiada por atores, piscina e programação para todas as idades.'),
         ('Cinema e shopping','Compras, cinema e serviços sem sair do bairro.'),
         ('Praia e quiosques','O trecho da orla perto da Ponta da Praia, com quiosques e espaço de sobra na areia.'),
         ('Feira livre','Frutas, peixe e pastel na feira de rua, a poucas quadras de casa.')],
  fotos=['Praia da Aparecida - Santos (3049727373).jpg','Canal 5 adentrando na praia de Santos.jpg'],
  cred='Fotos: Emilio Pechini (CC BY 2.0) e VicTrindade (CC BY-SA 4.0), Wikimedia Commons'),
 dict(arq='07-ponta-da-praia', canal=7, nome='Ponta da Praia', apelo='Paisagens, modernidade e estilo de vida',
  cores=('#0E2A47','#F26B1D','#8B99A6','#EAF0F4'),
  assunto='Daqui você vê os navios entrando no porto', pre='Ponta da Praia: aquário, museu de pesca e balsa para o Guarujá.',
  ctx=['A Ponta da Praia é o último bairro da orla, entre os canais 6 e 7. De um lado fica o mar aberto. Do outro, o estuário, por onde entram os navios do maior porto da América Latina.',
       'A Avenida Rei Pelé concentra clubes náuticos tradicionais, como Internacional, Saldanha da Gama, Regatas Santista e Vasco da Gama. É o bairro de quem gosta de mar em todas as versões: praia, barco, pesca e vista.'],
  fazer=[('Deck do Pescador','Ponto para ver os navios passando bem de perto, principalmente na temporada de cruzeiros.'),
         ('Aquário Municipal','Um dos passeios mais tradicionais de Santos. Está fechado para reforma: confira a reabertura no link.'),
         ('Museu de Pesca e Museu do Mar','Dois acervos sobre o mar no mesmo bairro. O Museu de Pesca está em reforma; o Museu do Mar segue aberto, de quarta a segunda.'),
         ('Mercado de Peixes e balsa','Peixe fresco na Praça Almirante Gago Coutinho e, ao lado, a balsa para o Guarujá, que roda dia e noite.')],
  fotos=['Santos - Ponta da Praia.jpg','Museu de Pesca de Santos - Santos - 20250328154732.JPG'],
  cred='Fotos: Vandinha Moura (CC BY-SA 4.0) e Monimach (CC BY-SA 4.0), Wikimedia Commons'),
]

# Links de cada atividade: (busca no Maps/Waze, link de ingresso ou informações, rótulo)
TS="https://www.turismosantos.com.br/pt-br/content/"
L={
 '00-santos':[('Praia do José Menino, Santos - SP',None,None),('Estação do Valongo, Santos - SP','https://www.turismosantos.com.br/pt-br/basic-page/bonde-turistico','Horários e ingresso'),('Museu do Café, Rua Quinze de Novembro 95, Santos - SP','https://museudocafe.org.br/visite/','Horários e ingresso'),('Canal 4, Santos - SP',None,None)],
 '01-jose-menino':[('Orquidário Municipal de Santos',TS+'orquidario','Horários e ingresso'),('Praia do José Menino, Santos - SP',None,None),('Emissário Submarino, Santos - SP',None,None),('Santos Athletic Club, Santos - SP',None,None)],
 '02-pompeia':[('Praia da Pompéia, Santos - SP',None,None),('Igreja Nossa Senhora do Rosário de Pompéia, Santos - SP',None,None),('Padaria, Pompéia, Santos - SP',None,None),('Praia da Pompéia, Santos - SP',None,None)],
 '03-gonzaga':[('Praça da Independência, Santos - SP',None,None),('Cinema, Gonzaga, Santos - SP',None,None),('Shopping Parque Balneário, Santos - SP',None,None),('Praia do Gonzaga, Santos - SP',None,None)],
 '04-boqueirao':[('Pinacoteca Benedicto Calixto, Santos - SP','https://www.pinacotecadesantos.org.br/','Programação'),('Pinacoteca Benedicto Calixto, Santos - SP',None,None),('Super Centro Comercial Boqueirão, Santos - SP',None,None),('Boqueirão, Santos - SP',None,None)],
 '05-embare':[('Basílica de Santo Antônio do Embaré, Santos - SP',None,None),('Praia do Embaré, Santos - SP',None,None),('Feira livre, Embaré, Santos - SP',None,None),('Praia do Embaré, Santos - SP',None,None)],
 '06-aparecida':[('Sesc Santos, Santos - SP','https://www.sescsp.org.br/unidades/santos/','Programação e ingressos'),('Praiamar Shopping, Santos - SP',None,None),('Praia da Aparecida, Santos - SP',None,None),('Feira livre, Aparecida, Santos - SP',None,None)],
 '07-ponta-da-praia':[('Deck do Pescador, Santos - SP',None,None),('Aquário Municipal de Santos',TS+'aquario','Horários e reabertura'),('Museu do Mar, Rua República do Equador 81, Santos - SP',TS+'museu-do-mar-e-mar%C3%ADtimo','Horários e ingresso'),('Balsa Santos Guarujá, Ponta da Praia, Santos - SP','https://www.acquavias.com.br','Horários da balsa')],
}
from urllib.parse import quote_plus
def gmaps(q): return 'https://www.google.com/maps/search/?api=1&query='+quote_plus(q)
def waze(q): return 'https://waze.com/ul?q='+quote_plus(q)+'&navigate=yes'
e=html.escape
FONT="Arial,Helvetica,sans-serif"
def chip(href,icon,txt):
    return f'<td style="padding:0 6px 6px 0;"><a href="{href}" target="_blank" style="display:inline-block;border:1px solid #dcdde0;border-radius:16px;padding:5px 11px 5px 8px;font:bold 12px {FONT};color:#33363b;text-decoration:none;white-space:nowrap;"><img src="{REPO}icones/{icon}.png" width="16" height="16" alt="" style="vertical-align:middle;border:0;margin-right:5px;">{txt}</a></td>'
def appbtn(href,icon,txt):
    return f'<td align="center" style="padding:0 7px;"><a href="{href}" target="_blank" style="text-decoration:none;"><img src="{REPO}icones/{icon}.png" width="40" height="40" alt="{txt}" style="display:block;border:0;margin:0 auto;"><span style="display:block;padding-top:6px;font:11px {FONT};color:#c9cacd;">{txt}</span></a></td>'
KWM=dict(preto='#141416',verm='#E8412A',lar='#F39200',ama='#F5B800')
def kwf():
    return ''.join(f'<td width="33%" height="4" style="background:{c};font-size:0;line-height:0;">&nbsp;</td>' for c in (KWM['verm'],KWM['lar'],KWM['ama']))
def convite():
    kwfaixa=kwf()
    return f"""<!-- CONVITE KW MAR -->
<tr><td class="p" style="padding:32px 32px 44px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{KWM['preto']};border-radius:10px;overflow:hidden;">
<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{kwfaixa}</tr></table></td></tr>
<tr><td style="padding:28px 28px 30px;">
<div style="font:bold 12px {FONT};letter-spacing:2px;color:{KWM['ama']};padding-bottom:10px;">KW MAR IMÓVEIS</div>
<div style="font:bold 21px/1.3 {FONT};color:#ffffff;padding-bottom:10px;">Pensando em morar, investir ou vender perto da praia?</div>
<div style="font:15px/1.6 {FONT};color:#d9dadc;">A gente acompanha a orla quadra a quadra e pode ajudar no que você precisar.</div>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin-top:22px;"><tr><td style="background:{KWM['verm']};border-radius:6px;"><a href="{F['LINK_CONTATO']}" target="_blank" style="display:inline-block;padding:14px 28px;font:bold 15px {FONT};color:#ffffff;text-decoration:none;">Quero conversar com a KW Mar</a></td></tr></table>
</td></tr></table></td></tr>
"""
def rodape(cred):
    return f"""<!-- RODAPÉ KW MAR -->
<tr><td style="background:#1c1d21;padding:34px 36px 6px;" class="p" align="center"><img src="{F['LOGO']}" width="140" height="48" alt="KW Mar Imóveis" style="display:block;border:0;margin:0 auto;color:#ffffff;font:bold 16px {FONT};"></td></tr>
<tr><td style="background:#1c1d21;padding:22px 36px 8px;" align="center"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>{appbtn(F['INSTAGRAM'],'instagram','Instagram')}{appbtn(F['SITE'],'site','Site')}{appbtn(F['WHATSAPP'],'whatsapp','WhatsApp')}</tr></table></td></tr>
<tr><td style="background:#1c1d21;padding:22px 44px 26px;font:14px/1.6 {FONT};color:#d9dadc;" class="p" align="center">Conhece alguém que está pensando em morar perto do mar? Responda este e-mail com o contato. A gente cuida com o mesmo carinho.</td></tr>
<tr><td style="background:#1c1d21;padding:0 36px;" class="p"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td height="2" style="background:#CE011F;font-size:0;line-height:0;">&nbsp;</td></tr></table></td></tr>
<tr><td style="background:#1c1d21;padding:30px 36px 30px;font:10px/1.6 {FONT};color:#85878c;" class="p" align="center">KW Mar Imóveis · Keller Williams. Cada escritório Keller Williams tem administração própria e independente.<br>
Você recebe este e-mail porque tem relacionamento com a KW Mar. <a href="{F['DESCADASTRO']}" style="color:#85878c;">Não quero mais receber</a>.<br>{e(cred)}.</td></tr>
</table></td></tr></table></body></html>"""
def email(x):
    c1,c2,c3,c4=x['cores']; ink=x.get('ink','#ffffff'); lab=c1 if ink=='#ffffff' else c2
    selo=f"CANAL {x['canal']}" if x['canal'] else "A CIDADE"
    serie=f"Bairros de Santos · {x['canal']} de 7" if x['canal'] else "Bairros de Santos · a cidade"
    hero,sec=[IMG[f] for f in x['fotos']]
    faixa=''.join(f'<td width="25%" height="6" style="background:{c};font-size:0;line-height:0;">&nbsp;</td>' for c in (c1,c2,c3,c1))
    kwfaixa=''.join(f'<td width="33%" height="4" style="background:{c};font-size:0;line-height:0;">&nbsp;</td>' for c in (KWM['verm'],KWM['lar'],KWM['ama']))
    itens=''
    for i,((t,d),(q,url,rot)) in enumerate(zip(x['fazer'],L[x['arq']])):
        chips=chip(gmaps(q),'maps','Google Maps')+chip(waze(q),'waze','Waze')+(chip(url,'ingresso',rot) if url else '')
        last=i==len(x['fazer'])-1
        itens+=f"""<tr><td valign="top" width="48" style="padding:0 0 {0 if last else 22}px 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td width="32" height="32" align="center" valign="middle" style="background:{c1};border-radius:16px;color:{ink};font:bold 14px {FONT};">{i+1}</td></tr></table></td>
<td valign="top" style="padding:0 0 {0 if last else 22}px 0;{'' if last else 'border-bottom:1px solid #eeeff1;'}"><div style="font:bold 16px/1.35 {FONT};color:{c2 if x['canal']!=7 else c1};padding:5px 0 4px;">{e(t)}</div><div style="font:15px/1.55 {FONT};color:#33363b;padding-bottom:12px;">{e(d)}</div><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>{chips}</tr></table>{'' if last else '<div style="height:16px;line-height:16px;font-size:0;">&nbsp;</div>'}</td></tr>"""
    loc=('NO ' if x['nome'] in ('José Menino','Gonzaga','Boqueirão','Embaré') else 'NA ' if x['nome'] in ('Pompéia','Aparecida','Ponta da Praia') else 'EM ')+x['nome'].upper()
    return f"""<!doctype html>
<html lang="pt-BR" xmlns="http://www.w3.org/1999/xhtml"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="x-apple-disable-message-reformatting">
<title>{e(x['assunto'])}</title>
<style>@media (max-width:620px){{.w{{width:100%!important}}.p{{padding-left:22px!important;padding-right:22px!important}}.h1{{font-size:34px!important}}}}</style></head>
<body style="margin:0;padding:0;background:{c4};">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">{e(x['pre'])}&#8199;&#65279;&#847;&#8199;&#65279;&#847;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{c4};"><tr><td align="center" style="padding:28px 10px;">
<table role="presentation" class="w" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;">
<!-- CAPA -->
<tr><td style="padding:16px 36px;background:#ffffff;font:bold 11px {FONT};letter-spacing:2px;color:{lab};" class="p">{serie.upper()}</td></tr>
<tr><td><img src="{hero}" width="600" height="338" alt="{e(x['nome'])}, Santos" style="display:block;width:100%;max-width:600px;height:auto;border:0;"></td></tr>
<tr><td style="background:{c1};padding:30px 36px 32px;" class="p">
<div style="font:bold 12px {FONT};letter-spacing:3px;color:{ink};opacity:.85;">{selo}</div>
<div class="h1" style="font:900 44px/1.05 {FONT};color:{ink};margin:8px 0 10px;">{e(x['nome'])}</div>
<div style="font:18px/1.4 {FONT};color:{ink};">{e(x['apelo'])}</div></td></tr>
<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{faixa}</tr></table></td></tr>
<!-- CONTEXTO -->
<tr><td class="p" style="padding:40px 36px 12px;font:16px/1.65 {FONT};color:#33363b;">
<p style="margin:0 0 18px;">Olá, {F['NOME']},</p>
<p style="margin:0 0 18px;">{e(x['ctx'][0])}</p>
<p style="margin:0;">{e(x['ctx'][1])}</p></td></tr>
<tr><td class="p" style="padding:24px 32px 12px;"><img src="{sec}" width="536" height="302" alt="" style="display:block;width:100%;max-width:536px;height:auto;border:0;border-radius:8px;"></td></tr>
<!-- O QUE FAZER -->
<tr><td class="p" style="padding:36px 36px 8px;font:bold 13px {FONT};letter-spacing:2px;color:{lab};">O QUE FAZER {loc}</td></tr>
<tr><td class="p" style="padding:14px 36px 12px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{itens}</table></td></tr>
{convite()}
{rodape(x['cred'])}"""
for x in E:
    open(os.path.join(D,x['arq']+'.html'),'w',encoding='utf-8').write(email(x))

# ---------- E-mails institucionais do SmartPlan de 12 meses (abertura, proposta de valor, fechamento) ----------
from urllib.parse import quote
def wa(txt): return F['WHATSAPP']+'?text='+quote(txt)
INST=[
 dict(arq='abertura-kw-mar', selo='KW MAR IMÓVEIS', serie='Bairros de Santos · abertura', nome='Prazer, KW Mar', apelo='Do José Menino à Ponta da Praia, um bairro por mês',
  assunto='Um e-mail por mês sobre a orla de Santos', pre='O que você vai receber da KW Mar nos próximos meses.',
  foto='jose-menino-capa.jpg', alt='Ilha Urubuqueçaba, José Menino',
  ctx=['A KW Mar Imóveis é uma equipe da Keller Williams em Santos. A Keller Williams nasceu em 1983, em Austin, no Texas. Aqui, a gente trabalha a orla da cidade quadra a quadra: quem mora, quem quer morar e quem pensa em vender.',
       'Nos próximos meses, você vai receber um e-mail por mês. Cada um apresenta um bairro da orla, na ordem dos canais, com a história do nome, o que fazer por lá e o link para chegar. Sem lista de imóveis no meio.'],
  lista_tit='O QUE VEM POR AÍ', lista=True, cta=True,
  cred='Foto: Fpa1981 (CC BY-SA 4.0), Wikimedia Commons'),
 dict(arq='proposta-de-valor', selo='KW MAR IMÓVEIS', serie='Comprar ou vender na orla', nome='Comprar ou vender na orla', apelo='O que a KW Mar faz por você, por escrito',
  assunto='O que a gente faz quando você decide vender', pre='E quando você decide comprar. Os compromissos da KW Mar.',
  foto='aparecida-capa.jpg', alt='Praia da Aparecida',
  ctx=['Comprar ou vender um imóvel é uma das maiores decisões financeiras da vida. Antes de falar de preço, a pergunta que importa é outra: dá para confiar em quem vai cuidar disso?',
       'Por isso a gente deixa por escrito o que faz em cada caso. Escolha o seu lado e fale direto com a equipe pelo WhatsApp.'],
  lados=[('SE VOCÊ VAI VENDER','Sou vendedor','Olá, KW Mar! Quero vender meu imóvel e gostaria de conversar.',[
            ('Preço com base no seu bairro','A gente analisa os imóveis à venda e os vendidos perto do seu, para que o preço atraia as melhores propostas.'),
            ('Divulgação para o comprador certo','Fotos profissionais e anúncios segmentados, para que o maior número de compradores certos veja o seu imóvel.'),
            ('Negociação feita por nós','Cada proposta passa pela nossa mão, para que você feche com o melhor preço e as melhores condições.'),
            ('Retorno toda semana','No mesmo dia da semana, você recebe o que aconteceu, para não precisar perguntar.')]),
         ('SE VOCÊ VAI COMPRAR','Sou comprador','Olá, KW Mar! Estou procurando um imóvel em Santos e gostaria de conversar.',[
            ('Primeiro a sua rotina','Trabalho, escola, praia, carro ou bicicleta: a gente entende o seu dia antes de marcar visita, para que você só veja o que faz sentido.'),
            ('O bairro além do apartamento','Quadra, comércio, distância da praia e do canal, para que você escolha o lugar, e não só a planta.'),
            ('Negociação a seu favor','A gente negocia por você, para que você pague o preço justo.'),
            ('Do contrato à chave','Acompanhamos a documentação até a entrega, para que o contrato não traga surpresas.')])],
  cta=False, cred='Foto: Emilio Pechini (CC BY 2.0), Wikimedia Commons'),
 dict(arq='fechamento', selo='KW MAR IMÓVEIS', serie='Bairros de Santos · fechamento', nome='Do Canal 1 ao Canal 7', apelo='Um ano inteiro de orla',
  assunto='Qual bairro da orla foi o seu favorito?', pre='O último e-mail da série dos bairros de Santos.',
  foto='santos-2.jpg', alt='Encontro do canal com a praia, Santos',
  ctx=['Em um ano, a gente percorreu a orla inteira: os 5.335 metros de jardim, os sete bairros e os canais que separam um do outro. Do Orquidário do José Menino aos navios que entram no porto pela Ponta da Praia.',
       'A série termina aqui, mas a KW Mar continua por perto. E fica uma pergunta: qual bairro foi o seu favorito? Responda este e-mail. A gente lê todas as respostas.'],
  lista_tit='RELEMBRE A SÉRIE', lista=True, cta=True,
  cred='Foto: EduardoMoraes1970 (CC BY-SA 4.0), Wikimedia Commons'),
]
def lista_bairros():
    r=''
    for x in E:
        c1=x['cores'][0]; ink=x.get('ink','#ffffff'); n=str(x['canal']) if x['canal'] else 'S'
        r+=f'''<tr><td valign="middle" width="48" style="padding:0 0 14px 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td width="32" height="32" align="center" valign="middle" style="background:{c1};border-radius:16px;color:{ink};font:bold 14px {FONT};">{n}</td></tr></table></td>
<td valign="middle" style="padding:0 0 14px 0;font:15px/1.4 {FONT};color:#33363b;"><strong style="color:#141416;">{e(x['nome'])}</strong> &nbsp;<span style="color:#6b6e75;">{e(x['apelo'])}</span></td></tr>'''
    return r
def lado(tit,btn,txt,itens,cor,tinta):
    r=''
    for i,(t,d) in enumerate(itens):
        r+=f'''<tr><td valign="top" width="48" style="padding:0 0 18px 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td width="32" height="32" align="center" valign="middle" style="background:{cor};border-radius:16px;color:{tinta};font:bold 14px {FONT};">{i+1}</td></tr></table></td>
<td valign="top" style="padding:0 0 18px 0;"><div style="font:bold 16px/1.35 {FONT};color:#141416;padding:5px 0 4px;">{e(t)}</div><div style="font:15px/1.55 {FONT};color:#33363b;">{e(d)}</div></td></tr>'''
    return f'''<tr><td class="p" style="padding:36px 36px 8px;font:bold 13px {FONT};letter-spacing:2px;color:{KWM['verm']};">{tit}</td></tr>
<tr><td class="p" style="padding:14px 36px 4px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{r}</table></td></tr>
<tr><td class="p" style="padding:4px 36px 8px 84px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td style="background:{cor};border-radius:6px;"><a href="{wa(txt)}" target="_blank" style="display:inline-block;padding:13px 26px;font:bold 15px {FONT};color:{tinta};text-decoration:none;"><img src="{REPO}icones/whatsapp.png" width="18" height="18" alt="" style="vertical-align:middle;border:0;margin-right:8px;">{btn}</a></td></tr></table></td></tr>'''
def email_inst(y):
    kwfaixa=kwf()
    meio=''
    if y.get('lista'):
        meio+=f'''<tr><td class="p" style="padding:36px 36px 8px;font:bold 13px {FONT};letter-spacing:2px;color:{KWM['verm']};">{y['lista_tit']}</td></tr>
<tr><td class="p" style="padding:14px 36px 8px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{lista_bairros()}</table></td></tr>'''
    if y.get('lados'):
        (t1,b1,w1,i1),(t2,b2,w2,i2)=y['lados']
        meio+=lado(t1,b1,w1,i1,KWM['verm'],'#ffffff')
        meio+=f'<tr><td class="p" style="padding:24px 36px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td height="1" style="background:#eeeff1;font-size:0;line-height:0;">&nbsp;</td></tr></table></td></tr>'
        meio+=lado(t2,b2,w2,i2,KWM['lar'],'#141416')
        meio+='<tr><td style="padding:0 0 36px;font-size:0;line-height:0;">&nbsp;</td></tr>'
    return f"""<!doctype html>
<html lang="pt-BR" xmlns="http://www.w3.org/1999/xhtml"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="x-apple-disable-message-reformatting">
<title>{e(y['assunto'])}</title>
<style>@media (max-width:620px){{.w{{width:100%!important}}.p{{padding-left:22px!important;padding-right:22px!important}}.h1{{font-size:34px!important}}}}</style></head>
<body style="margin:0;padding:0;background:#F3EFE8;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">{e(y['pre'])}&#8199;&#65279;&#847;&#8199;&#65279;&#847;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F3EFE8;"><tr><td align="center" style="padding:28px 10px;">
<table role="presentation" class="w" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;">
<tr><td style="padding:16px 36px;background:#ffffff;font:bold 11px {FONT};letter-spacing:2px;color:{KWM['verm']};" class="p">{y['serie'].upper()}</td></tr>
<tr><td><img src="{RAW}{y['foto']}" width="600" height="338" alt="{e(y['alt'])}" style="display:block;width:100%;max-width:600px;height:auto;border:0;"></td></tr>
<tr><td style="background:{KWM['preto']};padding:30px 36px 32px;" class="p">
<div style="font:bold 12px {FONT};letter-spacing:3px;color:{KWM['ama']};">{y['selo']}</div>
<div class="h1" style="font:900 40px/1.08 {FONT};color:#ffffff;margin:8px 0 10px;">{e(y['nome'])}</div>
<div style="font:18px/1.4 {FONT};color:#e6e6e8;">{e(y['apelo'])}</div></td></tr>
<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{kwfaixa}</tr></table></td></tr>
<tr><td class="p" style="padding:40px 36px 4px;font:16px/1.65 {FONT};color:#33363b;">
<p style="margin:0 0 18px;">Olá, {F['NOME']},</p>
<p style="margin:0 0 18px;">{e(y['ctx'][0])}</p>
<p style="margin:0;">{e(y['ctx'][1])}</p></td></tr>
{meio}
{convite() if y.get('cta') else ''}
{rodape(y['cred'])}"""
for y in INST:
    open(os.path.join(D,y['arq']+'.html'),'w',encoding='utf-8').write(email_inst(y))

# Calendário do SmartPlan de 12 meses (36 Toques, Tag 7): 1 e-mail por mês
CAL=['abertura-kw-mar','00-santos','01-jose-menino','02-pompeia','proposta-de-valor','03-gonzaga','04-boqueirao','05-embare','proposta-de-valor','06-aparecida','07-ponta-da-praia','fechamento']
todos={x['arq']:x for x in E+INST}
idx=''.join(f'<tr><td>Mês {i+1}</td><td>{k}.html</td><td>{e(todos[k]["assunto"])}</td><td>{e(todos[k]["pre"])}</td></tr>' for i,k in enumerate(CAL))
open(os.path.join(D,'assuntos.html'),'w',encoding='utf-8').write(f'<meta charset="utf-8"><h3 style="font:bold 16px Arial">SmartPlan KW Mar: 12 meses, 1 e-mail por mês</h3><table border="1" cellpadding="6" style="border-collapse:collapse;font:14px Arial"><tr><th>Mês</th><th>Arquivo</th><th>Assunto</th><th>Pré-cabeçalho</th></tr>{idx}</table><p style="font:13px Arial"><b>Proposta de valor em espera</b> (01/12): a KW Mar tem proposta própria; o texto será refeito depois do feedback do Alex. A proposta de valor entra 2 vezes (meses 5 e 9). Na 2ª vez, trocar o assunto para: "Vender ou comprar perto da praia: como a gente faz".</p>')
print('ok',len(E)+len(INST))
