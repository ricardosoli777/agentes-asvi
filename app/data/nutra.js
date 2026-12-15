(function(){const M=(window.MEDIA||{}).nutra||{imgs:[],vids:[],banner:''};
window.AGENT={id:'nutra',nome:'Transformador de Nutra',data:'17/11/2026',
titulo:'O agente pega um <em>nutra escalado</em> e transforma num infoproduto com quiz, página e entregável',
sub:'Quem não pode ou não quer vender suplemento usa a demanda que o nutra já provou. O agente lê as ofertas de nutra com mais anúncios, acha a que vira conteúdo e monta tudo: quiz interativo, página de vendas e área de membros.',
nichoLabel:'1. Escolha o nicho do nutra',nichos:['Rejuvenescimento','Emagrecimento','Saúde respiratória','Sono','Cabelo e unhas'],
cta:'🧪 Transformar em infoproduto',ctaNote:'Fonte: Swipe da Minera ROI + Biblioteca da Meta',
log:[['> conectando no MCP da Minera ROI…','',600],['✓ swipe carregado: 411 ofertas de nutra','ok',400],['> ordenando por número de anúncios…','',700],['  Pure Lung · 50.000 anúncios','y',280],['  Gelagen · Gelatina Rosa Coreana · 35.000 anúncios','y',280],['  MaxHeart · 21.000 anúncios','y',280],['  Gumitide · 14.000 anúncios','y',280],['> filtrando o que pode virar conteúdo sem promessa médica…','',900],['> abrindo a VSL e a biblioteca da Gelagen…','',800],['> tráfego da página: 2,6 mil → 12,8 mil','y',400],['> extraindo mecanismo e promessa…','',700],['✓ vira info como: receita da gelatina + rotina de 21 dias','ok',500]],
kpis:[['ofertas de nutra lidas',411],['anúncios da escolhida',35000],['crescimento do tráfego (%)',382],['etapas do quiz',7]],
resultsTitle:'2. Nutras com mais anúncios no Swipe da Minera ROI (17/11)',
results:{type:'list',items:[
{rank:'1º',h:'Pure Lung · 50.000 anúncios',p:'<b>Mecanismo:</b> “truque do Vick”. <b>Nicho:</b> saúde respiratória.<br><b>Pra virar info:</b> difícil, a promessa é médica.',tags:[['r','Promessa médica'],['','VSL']]},
{rank:'2º',h:'Gelagen · Gelatina Rosa Coreana · 35.000 anúncios',p:'<b>Mecanismo:</b> gelatina rosa coreana. <b>Nicho:</b> rejuvenescimento. Tráfego da página subiu de 2,6 mil pra 12,8 mil.<br><b>Pra virar info:</b> fácil. A receita e a rotina viram o produto.',tags:[['g','Escolhida'],['b','Tráfego subindo']]},
{rank:'3º',h:'MaxHeart · 21.000 anúncios',p:'<b>Nicho:</b> pressão arterial. Promessa médica, fica de fora.',tags:[['r','Promessa médica']]},
{rank:'4º',h:'Gumitide · 14.000 anúncios',p:'<b>Mecanismo:</b> receita da gelatina. <b>Nicho:</b> emagrecimento. Mesmo mecanismo da 2ª: a gelatina tá em alta.',tags:[['g','Confirma o tema']]},
{rank:'5º',h:'Alka Lean · 9.100 anúncios',p:'<b>Mecanismo:</b> shot de bicarbonato. <b>Nicho:</b> emagrecimento.',tags:[['','Escalando']]}]},
fontes:[{t:'Swipe da Minera ROI · nutra por anúncios',u:'https://mineraroi.com.br/'}],
ideasTitle:'3. Infoprodutos que nascem dessa demanda',ideasLayout:'grid3',
ideas:[
{titulo:'O Ritual da Gelatina Rosa · 21 dias',formato:'Quiz + receitas + rotina com login · R$ 27',desc:'Pega o mecanismo que tá escalando (gelatina rosa) e entrega como receita caseira e rotina, sem vender suplemento.',score:[['Demanda','muito alta'],['Risco de política','baixo']],built:true},
{titulo:'Colágeno na Cozinha',formato:'E-book de 40 receitas · R$ 19',desc:'Receitas doces e salgadas com colágeno e gelatina. Compra por impulso.',score:[['Demanda','alta'],['Ticket','baixo']]},
{titulo:'Pele de Vidro em 21 dias',formato:'Desafio de rotina · R$ 37',desc:'Rotina de cuidados de manhã e de noite inspirada no skincare coreano.',score:[['Demanda','alta'],['Concorrência','média']]}],
build:['Montando o quiz interativo de 7 perguntas','Escrevendo a página de vendas','Montando o entregável: 21 dias com login por e-mail','Gerando 5 imagens de anúncio no Hubgen','Gerando 5 vídeos de anúncio no Hubgen','Gerando o banner do checkout'],
entrega:{nome:'O Ritual da Gelatina Rosa',resumo:'R$ 27, pagamento único. Quiz na frente, página de vendas e 21 dias de receitas e rotina com login. A demanda vem de um nutra com 35 mil anúncios.',quizNota:'7 perguntas, análise do perfil e o plano no final.',paginaNota:'Página em português, com o resultado do quiz no topo.',membrosNota:'Login por e-mail + 21 dias com receita e rotina.',imgs:M.imgs,vids:M.vids,banner:M.banner}};

window.QUIZ={nome:'O Ritual da Gelatina Rosa',cor:'#ff5fa2',bg:'#fff5f9',titulo:'Descubra o seu Ritual da Gelatina Rosa',sub:'Responda 7 perguntas rápidas e receba um plano de 21 dias feito pro seu perfil.',comecar:'Começar o quiz →',
perguntas:[
['Qual a sua faixa de idade?',['25 a 34','35 a 44','45 a 54','55 ou mais']],
['O que mais te incomoda quando você se olha no espelho?',['Pele sem viço','Linhas finas','Flacidez','Manchas']],
['Como é a sua pele no dia a dia?',['Seca','Oleosa','Mista','Sensível']],
['Você já toma ou já tomou colágeno?',['Tomo todo dia','Já tomei e parei','Nunca tomei']],
['Quanto tempo você tem por dia pra se cuidar?',['5 minutos','10 a 15 minutos','30 minutos ou mais']],
['Você gosta de preparar receitas em casa?',['Amo','Se for rápido, sim','Prefiro o mais simples possível']],
['O que você mais quer sentir em 21 dias?',['Pele mais firme','Mais disposição','Autoestima de volta','Uma rotina que eu consiga manter']]],
analise:['Lendo as suas respostas…','Montando a sua rotina de 21 dias…','Escolhendo as receitas pro seu tempo…'],
resultado:{t:'Seu perfil: Ritual Rosa Essencial',p:'Pelo que você respondeu, o seu plano tem receitas de até 10 minutos e uma rotina simples de manhã e de noite, pensada pra você conseguir manter os 21 dias.',itens:['21 receitas de gelatina rosa e colágeno','Rotina de pele de manhã e de noite','Lista de compras de cada semana','Checklist diário com progresso'],cta:'Ver o meu plano completo →',link:'../pagina/'},
rodape:'Conteúdo de receitas e rotina de cuidados. Não substitui orientação médica.'};

window.PAGE={lang:'pt-BR',nome:'O Ritual da Gelatina Rosa',cor:'#ff5fa2',btnTxt:'#fff',bg:'#fff5f9',topo:'Resultado do seu quiz: Ritual Rosa Essencial · acesso imediato',
headline:'A gelatina rosa coreana que virou mania, <span>em 21 receitas que você faz em casa.</span>',sub:'Receitas de até 10 minutos com gelatina e colágeno e uma rotina simples de pele, de manhã e de noite. Tudo num plano de 21 dias, no seu celular.',
banner:M.banner,cta:'Quero o meu ritual →',dorTitulo:'Se você se identifica…',dores:['🪞 Se olha no espelho e sente a pele sem viço','💸 Já gastou com cremes caros que ficaram na gaveta','⏰ Não tem tempo pra rotina de 10 passos','🍮 Viu a gelatina rosa em todo lugar e não sabe por onde começar','📦 Não quer depender de suplemento importado','😮‍💨 Começa a se cuidar e para na primeira semana'],
modTitulo:'O que tem dentro',modulos:[['Semana 1 · O começo','A receita base da gelatina rosa, a lista de compras e a rotina de 5 minutos.'],['Semana 2 · Variações','Versões com frutas vermelhas, chá e iogurte, pra não enjoar.'],['Semana 3 · O hábito','Receitas salgadas com colágeno e a rotina completa de manhã e de noite.'],['Bônus · Checklist diário','Marque cada dia e acompanhe o seu progresso.'],['Bônus · Lista de compras','Tudo o que você precisa, separado por semana.']],
galTitulo:'Por dentro do ritual',imgs:M.imgs,ofTitulo:'Pagamento único. Acesso pra sempre.',de:'R$ 97',por:'R$ 27',ofNota:'Pagamento único · acesso imediato no e-mail',
demoCheckout:'Checkout de demonstração: conecte o seu gateway pra vender.',garTitulo:'Garantia de 7 dias',garTexto:'Se não gostar, um e-mail e você recebe tudo de volta.',
faqTitulo:'Dúvidas',faq:[['É suplemento?','Não. São receitas caseiras e uma rotina de cuidados.'],['Quanto tempo por dia?','De 5 a 15 minutos.'],['Preciso de ingredientes difíceis?','Não. Tem lista de compras de mercado.']],rodape:'O Ritual da Gelatina Rosa · conteúdo de receitas e rotina, não substitui orientação médica · página gerada pelo agente Asvi'};

const L=[
['A receita base da gelatina rosa','Dissolva 1 envelope de gelatina sem sabor em 100 ml de água morna.','Junte 400 ml de chá de hibisco frio e mexa.','Leve à geladeira por 3 horas e corte em cubos.'],
['Lista de compras da semana 1','Gelatina sem sabor, hibisco, frutas vermelhas, iogurte natural.','Separe 5 potinhos com tampa.','Deixe a semana pronta em 20 minutos.'],
['Rotina de 5 minutos de manhã','Lave o rosto com água fria.','Hidratante leve.','Protetor solar, todo dia.'],
['Gelatina rosa com morango','Siga a receita base.','Antes de gelar, coloque morangos picados.','Sirva no café da manhã.'],
['Rotina da noite','Tire a maquiagem com calma.','Hidratante mais denso.','Uma porção da gelatina antes de dormir.'],
['Gelatina com iogurte','Metade gelatina rosa, metade iogurte natural.','Monte em camadas no copo.','Gele por 2 horas.'],
['Revisão da semana 1','Marque os dias que você fez.','Tire uma foto do rosto com a mesma luz do dia 1.','Anote como você se sente.'],
['Lista de compras da semana 2','Chá de hibisco, chá verde, limão, frutas vermelhas.','Reponha a gelatina.','Separe os potes.'],
['Gelatina de chá verde e limão','Troque o hibisco por chá verde.','Raspas de limão por cima.','Versão refrescante da tarde.'],
['Água rosa','Hibisco gelado com rodelas de limão.','Leve na garrafa.','Ajuda a lembrar de beber água.'],
['Mousse de gelatina rosa','Bata a gelatina já firme com iogurte grego.','Gele por mais 1 hora.','Sobremesa leve.'],
['Gelatina de frutas vermelhas','Amasse frutas vermelhas.','Misture na receita base.','Gele em forminhas.'],
['Rotina completa de manhã','Água fria, sérum, hidratante, protetor.','5 minutos no total.','Marque no checklist.'],
['Revisão da semana 2','Compare a foto com a do dia 7.','Escolha suas 3 receitas favoritas.','Elas entram na semana 3.'],
['Lista de compras da semana 3','Caldo de ossos, ovos, legumes.','Gelatina e colágeno.','As receitas salgadas começam.'],
['Caldo de ossos rápido','Ferva o caldo com legumes por 20 minutos.','Uma xícara no almoço.','Congele porções.'],
['Omelete com colágeno','2 ovos batidos com 1 colher de colágeno sem sabor.','Legumes a gosto.','Café da manhã salgado.'],
['Sopa rosa de beterraba','Beterraba, cenoura e caldo.','Bata no liquidificador.','Jantar leve.'],
['A sua receita favorita','Repita a receita que você mais gostou.','Ajuste o doce.','Ela vira a sua base.'],
['Rotina completa da noite','Limpeza, hidratante, gelatina antes de dormir.','Celular longe 30 minutos antes.','Marque no checklist.'],
['Dia 21: o seu ritual','Tire a foto final com a mesma luz.','Compare com o dia 1.','Escolha a rotina que você vai manter daqui pra frente.']];
window.MEMB={id:'nutra',nome:'O Ritual da Gelatina Rosa',icon:'🍮',cor:'#ff5fa2',btnTxt:'#fff',
t:{area:'Área de membros',loginSub:'Entre com o e-mail da compra.',email:'seu@email.com',entrar:'Entrar',loginNota:'Demonstração: qualquer e-mail entra.',sair:'sair',prog:'Seu progresso',unid:'DIA',concluir:'Concluir dia ✓',feito:'Feito ✓ (fechar)'},
dias:L.map(x=>({t:x[0],s:x.slice(1)}))};
})();
