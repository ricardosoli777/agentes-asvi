(function(){const M=(window.MEDIA||{}).dores||{imgs:[],vids:[],banner:''};
window.AGENT={id:'dores',nome:'Minerador de Dores do YouTube',data:'16/11/2026',
titulo:'O agente lê os comentários do YouTube e acha <em>o produto que o nicho pede</em>',
sub:'Escolha o nicho e, se quiser, uma oferta de referência. O agente busca os vídeos com mais comentários sobre as dores do nicho, separa desejos, dores e objeções e te devolve 3 ofertas feitas pra esse público.',
nichoLabel:'1. Escolha o nicho',nichos:['Cachorro (comportamento)','Emagrecimento','Finanças pessoais','Maternidade','Concursos'],
refLabel:'Oferta de referência (opcional)',refPh:'cole o link de uma página de vendas',refValue:'',cta:'⛏️ Ler os comentários',ctaNote:'O agente busca no YouTube do Brasil.',
log:[['> buscando no YouTube (BR): “cachorro ansioso destruindo tudo”','',600],['> buscando: “cachorro latindo muito o que fazer adestramento”','',600],['✓ 20 vídeos encontrados, ordenados por visualização','ok',400],['> filtrando os que mais geraram conversa…','',600],['  Como Ensinar o Cachorro a Não Destruir As Coisas · 336 comentários','y',300],['  NÃO INTERAJA COM O SEU CÃO! · 1.756 comentários','y',300],['  Como Fazer o Cachorro Parar de Destruir Tudo · 192 comentários','y',300],['  Sem ansiedade de separação · 162 comentários','y',300],['> lendo os comentários e as respostas…','',1000],['> classificando: desejo · dor · objeção…','',900],['✓ 3 pilares montados','ok',400],['> desenhando 3 ofertas pra esse público…','',700],['✓ pronto','ok',300]],
kpis:[['vídeos analisados',4],['comentários nesses vídeos',2446],['pilares (desejo, dor, objeção)',3],['ofertas sugeridas',3]],
resultsTitle:'2. O que o público disse nos comentários',resWait:4200,
results:{type:'pillars',intro:'Comentários reais dos vídeos acima. Embaixo de cada um, o que ele revela sobre o cliente.',items:[
{icon:'🎯',titulo:'Desejos',insight:'Sair de casa sem culpa e voltar com a casa inteira.',quotes:[
{t:'Hoje em dia saímos sem problemas… a gente chega em casa e ele está dormindo.',a:'comentário · Sem ansiedade de separação',read:'O sonho é o “depois”: sair e voltar com ele dormindo.'},
{t:'…estou sem conseguir ir trabalhar tranquilo.',a:'comentário · Sem ansiedade de separação',read:'Quem compra trabalha fora. A promessa é paz pra trabalhar.'},
{t:'O que mais quero é que ele não destrua a casa nem faça as necessidades dentro de casa.',a:'comentário · Como Ensinar o Cachorro a Não Destruir',read:'Resultado concreto e visível: casa intacta.'}]},
{icon:'💥',titulo:'Dores',insight:'A destruição e o barulho começam quando o dono sai.',quotes:[
{t:'Quando estou em casa ele não bagunça nada, basta eu sair por um minuto, ele destrói tudo.',a:'comentário · Como Ensinar o Cachorro a Não Destruir',read:'Não é birra, é ansiedade de separação. Esse é o mecanismo.'},
{t:'Os vizinhos estão reclamando todos os dias que o cachorro fica arranhando a porta.',a:'comentário · Sem ansiedade de separação',read:'Pressão social: vizinho, condomínio. Dor urgente.'},
{t:'Minha shihtzu tem 8 meses e já se foram 3 camas.',a:'comentário · Como Ensinar o Cachorro a Não Destruir',read:'Prejuízo em dinheiro. Dá pra comparar com o preço do produto.'}]},
{icon:'🧱',titulo:'Objeções',insight:'“Não tenho tempo” e “já tentei de tudo”.',quotes:[
{t:'CLT não tem como ser aos pouquinhos… a jornada de trabalho é de 8 horas!',a:'comentário · Sem ansiedade de separação',read:'O método tem que caber em quem trabalha o dia todo.'},
{t:'Tem 1000000 de brinquedos… todas essas “soluções” eu uso e já usei.',a:'comentário · Como Fazer o Cachorro Parar de Destruir',read:'Brinquedo sozinho não resolve. Precisa de um protocolo.'},
{t:'A única coisa que deu certo foi adestramento, foi caro, mas resolveu.',a:'comentário · Como Fazer o Cachorro Parar de Destruir',read:'Ancoragem de preço: adestrador é caro. O low ticket entra por baixo.'}]}]},
fontes:[{t:'Vídeo 1',u:'https://www.youtube.com/watch?v=K4Wx3Lki-9w'},{t:'Vídeo 2',u:'https://www.youtube.com/watch?v=SS3lsmnt5GQ'},{t:'Vídeo 3',u:'https://www.youtube.com/watch?v=iF12Z7JnxBg'},{t:'Vídeo 4',u:'https://www.youtube.com/watch?v=aS4rWvirVpE'}],
ideasTitle:'3. 3 ofertas pra esse público',ideasLayout:'grid3',
ideas:[
{titulo:'Protocolo Sozinho e Tranquilo · 14 dias',formato:'Desafio com login · R$ 37',desc:'10 minutos por dia, feito pra quem trabalha fora. Ataca a dor nº 1 (destrói quando fica sozinho) e a objeção “não tenho tempo”.',score:[['Dor','urgente'],['Preço vs adestrador','muito abaixo']],built:true},
{titulo:'Kit Anti-Destruição: 30 brincadeiras com o que tem em casa',formato:'Guia digital · R$ 27',desc:'Enriquecimento ambiental sem comprar brinquedo. Responde quem “já comprou de tudo”.',score:[['Dor','alta'],['Concorrência','média']]},
{titulo:'Vizinho Sem Reclamar: fim dos latidos quando você sai',formato:'Mini-curso · R$ 47',desc:'Focado em quem mora em prédio e já levou advertência.',score:[['Dor','urgente'],['Público','menor']]}],
build:['Escrevendo a página de vendas','Montando o entregável: 14 dias com login por e-mail','Gerando 5 imagens de anúncio no Hubgen','Gerando 5 vídeos de anúncio no Hubgen','Gerando o banner do checkout'],
entrega:{nome:'Protocolo Sozinho e Tranquilo',resumo:'Desafio de 14 dias, R$ 37, construído em cima do que os donos de cachorro escreveram nos comentários.',paginaNota:'Página em português com as dores e objeções reais.',membrosNota:'Login por e-mail + 14 dias de protocolo com progresso.',imgs:M.imgs,vids:M.vids,banner:M.banner}};
window.PAGE={lang:'pt-BR',nome:'Protocolo Sozinho e Tranquilo',cor:'#2f9e6b',btnTxt:'#fff',bg:'#f6fbf7',topo:'Acesso imediato · 10 minutos por dia · garantia de 7 dias',
headline:'Seu cachorro destrói tudo quando você sai? <span>Em 14 dias ele aprende a ficar sozinho.</span>',sub:'Um protocolo de 10 minutos por dia, feito pra quem trabalha fora o dia todo, pra você sair de casa sem culpa e voltar com a casa inteira.',
banner:M.banner,cta:'Quero o protocolo →',dorTitulo:'Você se identifica?',dores:['🛋️ Já perdeu sofá, cama, chinelo e controle remoto','🚪 Ele arranha a porta e chora quando você sai','🏢 O vizinho ou o condomínio já reclamou','🧸 Comprou um monte de brinquedo e nada mudou','⏰ Trabalha 8 horas e não dá pra treinar “aos pouquinhos”','😔 Já pensou em doar, mas ama demais'],
modTitulo:'Os 14 dias',modulos:[['Dias 1 a 3 · O cantinho seguro','Montar o espaço onde ele fica calmo quando você sai.'],['Dias 4 a 6 · Saída sem drama','O ritual de saída e de chegada que corta a ansiedade.'],['Dias 7 a 9 · Ausências curtas','Treino de 2, 5 e 15 minutos, encaixado na sua rotina.'],['Dias 10 a 12 · Cérebro cansado','Brincadeiras com o que você tem em casa pra gastar energia mental.'],['Dias 13 e 14 · O dia inteiro','Como montar o dia de trabalho com ele tranquilo.']],
galTitulo:'Por dentro do protocolo',imgs:M.imgs,ofTitulo:'Comece hoje',de:'R$ 97',por:'R$ 37',ofNota:'Pagamento único · acesso pelo celular',
demoCheckout:'Checkout de demonstração: conecte o seu gateway pra vender.',garTitulo:'Garantia de 7 dias',garTexto:'Faça os primeiros dias. Se não gostar, devolvemos 100% do valor.',
faqTitulo:'Dúvidas',faq:[['Funciona com cachorro adulto?','Sim. O protocolo serve pra filhote e pra adulto.'],['Preciso comprar brinquedo?','Não. As brincadeiras usam o que você já tem em casa.'],['E se for um caso grave?','Se ele se machuca ou entra em pânico, procure um veterinário ou adestrador. O protocolo não substitui atendimento profissional.']],rodape:'Protocolo Sozinho e Tranquilo · página gerada pelo agente Asvi'};
window.MEMB={id:'dores',nome:'Protocolo Sozinho e Tranquilo',icon:'🐶',cor:'#2f9e6b',btnTxt:'#fff',
t:{area:'Área de membros',loginSub:'Entre com o e-mail da compra.',email:'seu@email.com',entrar:'Entrar',loginNota:'Demonstração: qualquer e-mail entra.',sair:'sair',prog:'Seu progresso',unid:'DIA',concluir:'Concluir dia ✓',feito:'Feito ✓ (fechar)'},
dias:[
{t:'Montando o cantinho seguro',s:['Escolha um espaço pequeno e sem objetos que ele possa destruir.','Coloque a caminha, água e uma peça de roupa com o seu cheiro.','Fique 10 minutos com ele ali, calmo, sem brincadeira agitada.'],tip:'Espaço menor passa mais segurança do que a casa inteira.'},
{t:'O cantinho vira lugar bom',s:['Dê a comida dele dentro do cantinho.','Jogue petiscos lá dentro 5 vezes ao longo do dia.','Não use o cantinho como castigo.']},
{t:'Porta fechada com você em casa',s:['Feche o portãozinho ou a porta por 2 minutos enquanto você está em casa.','Abra só quando ele estiver quieto.','Repita 5 vezes no dia.']},
{t:'O ritual de saída',s:['Nada de despedida: pegue a chave e saia em silêncio.','Antes de sair, deixe um brinquedo recheado com petisco.','Repita o mesmo ritual todos os dias.'],tip:'Despedida longa avisa que algo grave vai acontecer.'},
{t:'O ritual de chegada',s:['Ao chegar, ignore por 2 minutos.','Quando ele acalmar, cumprimente com calma.','Nada de festa na porta.']},
{t:'Pegar a chave sem sair',s:['Pegue a chave, ponha o sapato e sente no sofá.','Repita 10 vezes ao longo do dia.','O objetivo é a chave deixar de ser alarme.']},
{t:'Ausência de 2 minutos',s:['Saia pela porta e volte em 2 minutos.','Volte só se ele estiver quieto.','Repita 5 vezes.']},
{t:'Ausência de 5 minutos',s:['Repita o ritual de saída.','Fique 5 minutos fora.','Se ele chorar, volte para 2 minutos amanhã.']},
{t:'Ausência de 15 minutos',s:['Saia para algo real: padaria, mercado.','Deixe o brinquedo recheado.','Anote como ele estava quando você voltou.']},
{t:'Cérebro cansado (1)',s:['Esconda a ração em 5 pontos da casa e deixe ele procurar.','Faça um “tapete de farejar” com um pano e petiscos.','10 minutos antes de sair.']},
{t:'Cérebro cansado (2)',s:['Garrafa pet com furos e ração dentro (sem tampa e sem rótulo).','Caixa de papelão com papel amassado e petiscos.','Sempre sob supervisão nas primeiras vezes.']},
{t:'Passeio antes do trabalho',s:['Passeio de 15 a 20 minutos deixando ele cheirar tudo.','Cheirar cansa mais que correr.','Volte e só então faça o ritual de saída.']},
{t:'Montando o dia de trabalho',s:['Manhã: passeio + brincadeira de farejar + ritual de saída.','Deixe 2 brinquedos recheados.','Se possível, alguém ou uma creche num dia da semana.']},
{t:'O dia inteiro',s:['Faça o dia completo de trabalho com tudo que você aprendeu.','Volte e repita o ritual de chegada.','Anote o resultado e continue a rotina.'],tip:'Se ele se machuca, não come ou entra em pânico, procure um veterinário ou adestrador.'}]};
})();
// v3 audios
window.MEMB.audios = {"titulo": "🎧 Playlist Calma pra Cães", "sub": "Deixe tocando baixinho quando sair de casa. O som constante ajuda a abafar campainha, passos e barulho da rua.", "faixas": [{"t": "Notas calmas", "d": "Notas lentas e suaves", "ic": "🎹", "src": "../../audio/dores/notas-calmas.mp3"}, {"t": "Chuva leve", "d": "Chuva constante e baixinha", "ic": "🌧️", "src": "../../audio/dores/chuva-leve.mp3"}, {"t": "Ruído marrom", "d": "Abafa campainha e passos", "ic": "🟤", "src": "../../audio/dores/ruido-marrom.mp3"}], "timer": [0, 30, 60, 120], "tl": {"timer": "Desligar em:", "off": "Nunca", "min": "min", "ate": "desliga em"}};
