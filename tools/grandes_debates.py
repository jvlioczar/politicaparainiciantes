"""Principais debates políticos. Campos: s, n, resumo, visão geral, lado A (rótulo, argumentos), lado B, por que é complexo, peso (forte, parcial, aberto; texto), subtópicos, links internos, fontes."""
E, SV, G, DR, AN, TI, IN = 'Economia e Estado', 'Serviços públicos', 'Segurança e crime', 'Direitos e costumes', 'Ambiente e animais', 'Tecnologia e informação', 'Instituições'
TEMAS_D = [E, SV, G, DR, AN, TI, IN]
ROT_PESO = {'forte': 'A lógica e os dados pesam mais para um lado', 'parcial': 'Os dados ajudam, mas os valores seguem em disputa', 'aberto': 'Debate aberto: depende muito de valores e de contexto'}
W = 'https://pt.wikipedia.org/wiki/'
def D(t, s, n, r, v, a, b, c, p, sub=(), f=()): return dict(t=t, s=s, n=n, r=r, v=v, a=a, b=b, c=c, p=p, sub=sub, f=f)
DEBATES_P = [
D(E,'tamanho-do-estado','Tamanho do Estado e papel na economia','Livre mercado ou regulação e presença estatal?','Até onde o Estado deve ir: garantir contratos e segurança, ou também regular, produzir e redistribuir?',
 ('Menos Estado, mais mercado',['A concorrência cria eficiência e inovação','Impostos e burocracia travam quem produz','Estado grande favorece corrupção e privilégios']),
 ('Mais regulação e presença estatal',['Mercados falham em monopólios, poluição e crises','Saúde, educação e renda mínima exigem ação pública','Sem regra, os mais fortes dominam os demais']),
 ['Depende do setor: a telefonia não funciona como a segurança pública','Tamanho e qualidade são coisas diferentes: há Estados grandes e eficientes, e pequenos e ruins','Liberdade e igualdade pesam de forma diferente para cada pessoa'],
 ('parcial','Os extremos têm histórico ruim: economias planificadas fracassaram, e mercados sem regra produziram crises e tragédias. Países com melhores indicadores tendem a combinar mercado forte e Estado capaz. Quanto de cada um é um debate real.'),
 [('Livre mercado','Preços e concorrência coordenam a economia, sem planejamento central.'),('Regulação','Regras para corrigir falhas, com o risco de serem capturadas por quem é regulado.'),('Desenvolvimentismo','Estado indutor da indústria, com bons e maus resultados na história.')],
 [('Estado demais, privatização demais','../estado-e-mercado.html')]),
D(E,'privatizacao','Privatização de estatais','Vender estatais melhora o serviço, ou entrega patrimônio público?','O debate volta a cada venda de empresa de energia, água, correios ou petróleo.',
 ('A favor',['Menos interferência política e menos cabide de empregos','Empresas privadas tendem a investir e inovar mais','O dinheiro pode reduzir dívida ou financiar prioridades']),
 ('Contra',['Monopólio privado pode cobrar caro e atender mal','Áreas pobres, que não dão lucro, podem ser abandonadas','Setores estratégicos e lucrativos não deveriam ser vendidos']),
 ['O resultado depende do setor, da concorrência e da regulação','Venda mal feita pode trocar um problema por outro','Há vários modelos: concessão, parceria e venda parcial'],
 ('parcial','A pergunta “privatizar ou não” é ampla demais. A evidência tende a favorecer a privatização onde há concorrência real, e exige regulação forte onde há monopólio natural, como redes de água e energia.'),
 [('Telefonia','Ampliou o acesso, e a queixa passou a ser preço e atendimento.'),('Saneamento','O marco de 2020 incentivou concessões, e seu efeito nas áreas pobres ainda é debatido.')],
 [('Estado e mercado','../estado-e-mercado.html')]),
D(E,'estatizacao','Estatização de empresas essenciais','O Estado deve assumir serviços essenciais em mãos privadas?','Volta à tona quando o serviço piora, ou depois de falências e apagões. Na Europa, cidades também reestatizaram serviços de água e energia.',
 ('A favor',['Serviços essenciais não deveriam visar só ao lucro','Permite atender quem não dá retorno','Dá controle público sobre setores estratégicos']),
 ('Contra',['Risco de ingerência política e ineficiência','O custo sai do orçamento de todos','Regular bem costuma sair mais barato do que comprar a empresa']),
 ['Comprar uma empresa custa caro e tira dinheiro de outras áreas','Um contrato ruim pode ser refeito, sem precisar estatizar','Estatal com governança boa e estatal capturada são coisas diferentes'],
 ('aberto','Não há resposta geral. Compare com a alternativa real: qual arranjo, com qual fiscalização, entrega mais a esse preço?')),
D(E,'reforma-agraria','Reforma agrária e redistribuição de terras','Justiça no campo ou ameaça à propriedade e à produção?','O Brasil tem terra muito concentrada, herança das sesmarias e da escravidão: no Censo Agropecuário de 2017, cerca de 1% dos estabelecimentos ocupava perto de 47% da área. A Constituição permite desapropriar, com indenização, imóveis rurais que não cumpram sua função social.',
 ('Contra ou cética',['Propriedade é direito básico, e sem segurança ninguém investe','O agronegócio é muito produtivo e sustenta as exportações','Assentamentos sem apoio podem fracassar, e invasões geram violência']),
 ('A favor',['Tanta terra em poucas mãos vem de uma história injusta, e dá poder político','A terra deve cumprir função social','Famílias assentadas ganham renda, moradia e produzem alimentos']),
 ['Dar terra sem crédito, estrada e assistência técnica pode não bastar','Eficiência em exportar e acesso à terra são objetivos diferentes','Há terras griladas, públicas e improdutivas, que não são iguais a uma fazenda produtiva','Conflitos no campo têm vítimas de vários lados, com muitos camponeses e indígenas mortos','Desmatamento e assentamentos em áreas de floresta também entram na conta'],
 ('parcial','A concentração é um fato, e sua origem histórica é difícil de defender por trás do véu da ignorância. Retomar terras griladas e públicas tem justificativa forte, assim como exigir a função social prevista na Constituição. Também pesa que a reforma só funciona com apoio à produção, e que a violência e a insegurança jurídica têm custos para todos. O tamanho e o modelo da reforma seguem em disputa.'),
 [('Função social da terra','A Constituição exige uso produtivo, respeito ao ambiente e às leis trabalhistas, mas os critérios de produtividade são antigos.'),('Ocupações e MST','Para uns, pressão legítima por um direito previsto em lei. Para outros, invasão de propriedade. Veja a lição sobre desobediência civil.'),('Grilagem','A apropriação ilegal de terras públicas é crime, e está ligada ao desmatamento e à violência.'),('Agricultura familiar e agronegócio','Têm papéis diferentes, e a comparação de quem “alimenta o Brasil” costuma ser usada de forma exagerada pelos dois lados.'),('Títulos ou uso coletivo','Dar título individual facilita o crédito, e também pode levar à revenda. Assentamentos coletivos têm outros desafios.')],
 [('Regras cegas e desobediência civil','../regras-e-desobediencia.html'),('Terras indígenas e marco temporal','terras-indigenas.html'),('Mercado, mídia e crime no governo','../poder-paralelo.html')]),
D(E,'impostos','Carga tributária e impostos','Reduzir impostos, ou cobrar de forma mais progressiva?','O Brasil tem carga alta para sua renda, e tributa muito o consumo.',
 ('Reduzir',['O dinheiro rende mais nas mãos de quem o ganhou','Imposto alto desestimula investimento e emprego','O problema seria o gasto, e não a arrecadação']),
 ('Progressividade',['Quem tem mais pode contribuir mais','O consumo pesa mais sobre os pobres','Serviços públicos precisam de financiamento']),
 ['Dá para cobrar menos no total e de forma mais justa, ou mais e de forma injusta','Corte sem ajuste de gastos pode virar dívida','Quem paga não é sempre quem recebe a cobrança'],
 ('forte','Há bastante consenso técnico em que o sistema brasileiro é regressivo no consumo e complexo. Quanto o Estado deve arrecadar é uma questão de valores, mas a distribuição atual é difícil de defender por trás do véu da ignorância.'),
 [('Reforma tributária','A reforma de 2023 mudou os impostos sobre consumo, com transição até 2033.'),('Imposto é roubo?','Veja a lição específica.')],
 [('Imposto é roubo?','../imposto-e-roubo.html')]),
D(E,'grandes-fortunas','Taxação de grandes fortunas','Tributar patrimônio muito alto reduz a desigualdade, ou espanta o capital?','A Constituição de 1988 prevê o imposto, mas ele nunca foi regulamentado.',
 ('A favor',['A riqueza é muito concentrada, e os mais ricos podem pagar proporcionalmente menos','Pode financiar serviços','Fortunas também dependem de instituições públicas']),
 ('Contra',['Capital pode sair do país','Avaliar patrimônio é difícil e caro','Vários países desistiram ou reduziram esse imposto']),
 ['Desenho importa: alíquota, piso, exceções e cooperação internacional','França trocou o imposto amplo por um sobre imóveis, e a Noruega mantém o seu','Outros caminhos, como tributar dividendos e heranças, podem render mais'],
 ('parcial','O objetivo de cobrar mais de quem tem muito tem boa justificativa moral. Mas a forma importa: o imposto sobre patrimônio arrecadou pouco em vários lugares, e tributar renda alta, dividendos e heranças pode ser mais eficiente.')),
D(E,'subsidios','Subsídios','Dinheiro público para quem produz: estímulo ou privilégio?','Inclui isenções, crédito barato e preço controlado, para setores como agropecuária, indústria, combustíveis e energia.',
 ('A favor',['Protege empregos e setores estratégicos','Pode baratear alimentos e energia','Ajuda novas indústrias a nascer']),
 ('Contra',['Costuma beneficiar quem tem mais lobby','O custo fica escondido no orçamento','Pode manter empresas ineficientes e atividades que causam dano']),
 ['O benefício é visível, e o custo é espalhado','Quase ninguém quer perder o seu','Alguns corrigem problemas reais, como a transição energética'],
 ('forte','Subsídio sem meta, prazo e avaliação é difícil de defender, qualquer que seja o lado. É preciso publicar o custo, medir o resultado e encerrar o que não funciona. Vale também perguntar a quem o subsídio causa dano, inclusive animais e o clima.')),
D(E,'desemprego','Desemprego','Menos encargos ou mais proteção e investimento?','Toda eleição promete emprego, mas governos controlam só parte da questão.',
 ('Liberal',['Reduzir custo de contratar','Simplificar impostos e burocracia','Deixar o mercado se ajustar']),
 ('Desenvolvimentista',['Investimento público cria demanda','Formação e política industrial','Proteção para quem perde o emprego']),
 ['Juros, câmbio, escolaridade e tecnologia influem muito','A informalidade esconde parte do problema','Empregos ruins e bons contam igual na taxa'],
 ('aberto','A economia não dá receita única. Desconfie de quem atribui toda queda ou alta a uma só medida, e veja também a qualidade do trabalho e a informalidade.')),
D(E,'programas-sociais','Programas sociais e assistencialismo','Redistribuição de renda tira da pobreza ou cria dependência?','Inclui Bolsa Família, renda básica e benefícios a idosos e pessoas com deficiência.',
 ('Crítica ao assistencialismo',['Pode reduzir o incentivo ao trabalho','Risco de uso eleitoral','Melhor gerar emprego do que dar dinheiro']),
 ('Defesa da redistribuição',['Ninguém escolhe onde nasce','Combate a fome e melhora saúde e escola','O dinheiro gira na economia local']),
 ['Desenho importa: valor, condições e porta de saída','Fraudes existem e pedem fiscalização, sem que se acabe com o programa','Programas custam muito menos do que outras despesas, mas o orçamento tem limite'],
 ('forte','A acusação de que “cria vagabundo” não se sustenta como regra geral: avaliações do Bolsa Família associam o programa a menos pobreza e melhores indicadores infantis, e não apontam uma fuga geral do trabalho. O debate honesto está no desenho, no valor e no que vem junto.'),
 [('Renda básica','Pagamento a todos, sem condição. Simples, porém caro, com experimentos em vários países.'),('Mérito','O esforço conta, mas parte do ponto de partida vem da loteria da vida.')],
 [('A loteria da vida','../perigo-de-culpar-o-estrangeiro.html')]),
D(E,'supersalarios','Supersalários no setor público','Pagamentos acima do teto são direito ou privilégio?','A Constituição fixa um teto, mas verbas chamadas de indenizatórias permitem ultrapassá-lo, sobretudo no Judiciário e no Ministério Público. Em 2026, o STF limitou essas verbas e, em junho, abriu exceções a parte dos limites.',
 ('Quem os defende',['Carreiras exigem muita qualificação','Salários altos atraem bons profissionais e protegem contra corrupção','Muitas verbas têm base legal']),
 ('Quem os critica',['A Constituição fixa um teto','Pago por todos, em um país muito desigual','Autoridades aprovam benefícios para si']),
 ['Nem todo servidor ganha muito: a maioria recebe bem menos','Separar indenização real de salário disfarçado','Quem decide é muitas vezes o próprio beneficiado'],
 ('forte','Aqui a lógica pesa bastante: um teto que se contorna com outros nomes não é teto. Um estudo estimou cerca de R$ 20 bilhões pagos acima do teto em 12 meses, concentrados no Judiciário. Remunerar bem é uma coisa, driblar a regra é outra.')),
D(E,'reforma-trabalhista','Reforma trabalhista','Flexibilizar leis ou fortalecer direitos e sindicatos?','A reforma de 2017 mudou regras da CLT, e o tema voltou com os aplicativos e com a emenda que acabou com a escala 6x1 em 2026.',
 ('Flexibilizar',['Encargos e processos desestimulam a contratação','Patrões e empregados podem negociar','Economia digital pede regras novas']),
 ('Fortalecer',['Trabalhador é a parte mais fraca da relação','Direitos conquistados previnem abusos','Informalidade também vem da falta de fiscalização']),
 ['O efeito sobre o emprego depende do ciclo econômico','Quem ganha com a flexibilidade pode não ser quem perde','Aplicativos não cabem bem nas categorias antigas'],
 ('parcial','Promessas de milhões de empregos pela reforma não se confirmaram como anunciado, e proteção excessiva também pode empurrar pessoas para a informalidade. O que importa é medir cada regra.'),
 [('Aplicativos','São autônomos ou empregados? Falta proteção, e muitos valorizam a flexibilidade.'),('Escala 6x1','Saúde e tempo livre contra custos das empresas. A Emenda 141, de 2026, garantiu dois dias de descanso por semana.')]),
D(E,'previdencia','Reforma da Previdência','Sustentabilidade das contas ou proteção a quem trabalhou?','A população envelhece, e a Previdência é uma das maiores despesas públicas.',
 ('Mais ajuste',['Há menos jovens para cada aposentado','A conta tira espaço de outras áreas','Regras antigas favorecem certas categorias']),
 ('Mais proteção',['Quem começou cedo em trabalho pesado sofre mais','Idade alta pesa mais sobre os pobres','Há outras formas de financiar']),
 ['Envelhecer é um fato, mas a solução é uma escolha','Expectativa de vida varia muito por renda e região','Militares, servidores e trabalhadores têm regras diferentes'],
 ('parcial','A demografia é difícil de negar, e alguma adaptação é necessária. O debate real é quem paga, e se categorias com regras melhores também entram na conta.')),
D(SV,'educacao','Educação gratuita e vouchers','Sistema público universal ou escolha com vouchers e escolas privadas?','Inclui escola pública, universidade gratuita e propostas de vale-educação.',
 ('Vouchers e escolha',['Competição pode melhorar a qualidade','Famílias podem escolher a escola','Universidade gratuita pode beneficiar quem tem mais']),
 ('Sistema público',['Educação é direito e base da igualdade','Vouchers podem selecionar alunos e aumentar segregação','Escola pública atende a todos, em qualquer lugar']),
 ['Os resultados dos vouchers variam muito entre países','Dinheiro importa, mas gestão também','Quem entra na universidade depende muito do que ocorreu antes'],
 ('parcial','Investir na primeira infância e na alfabetização tem forte apoio em evidências, inclusive em experiências brasileiras como as do Ceará. A disputa sobre vouchers não tem resultado único.'),
 [('Universidade gratuita','Boa parte do debate é sobre quem paga, com cotas e bolsas mudando o perfil dos alunos.'),('Educação domiciliar','Liberdade das famílias contra a socialização e proteção à criança.')]),
D(SV,'saude','Saúde pública gratuita','SUS universal, planos privados, ou mistura?','O SUS atende a todos, e cerca de um quarto da população também tem plano.',
 ('Mais mercado',['Concorrência reduz filas e custos','Parcerias aceleram atendimentos','Quem pode pagar alivia o sistema']),
 ('Sistema universal',['Saúde não deveria depender de renda','Prevenção e vacinas funcionam melhor em rede','Saúde privada também depende do SUS, como nos casos graves']),
 ['Modelos diferentes podem cobrir todos, como no Reino Unido e na Alemanha','O SUS tem sucessos mundiais e também filas','Subfinanciamento e má gestão se misturam'],
 ('forte','A ideia de cobertura universal tem forte defesa moral e bons resultados nos países ricos. O ponto aberto é o desenho: público, seguros regulados e parcerias podem funcionar, e a qualidade varia com o financiamento e a gestão.'),
 [('Atenção básica','Postos de saúde e equipes de saúde da família resolvem a maior parte dos problemas e evitam internações.'),('Filas','Exames e cirurgias eletivas são o gargalo mais visível do SUS.'),('Saúde animal','Algumas cidades já oferecem hospitais veterinários públicos para tutores de baixa renda, e há quem defenda um “SUS dos animais”. Veja o debate sobre animais de rua.')],
 [('Animais de rua','animais-de-rua.html')]),
D(SV,'transporte-gratuito','Transporte público gratuito','Tarifa zero é direito à cidade ou conta que não fecha?','Mais de cem municípios brasileiros têm tarifa zero, a maioria pequenos. Oito cidades desistiram no último ano, em um levantamento recente.',
 ('A favor',['Dá acesso a trabalho, escola e saúde','Devolve renda aos mais pobres','Reduz carros, trânsito e poluição']),
 ('Contra',['Alguém paga: o custo nacional é estimado em dezenas de bilhões por ano','Lotação pode piorar','Melhor primeiro aumentar frota e qualidade']),
 ['Funciona melhor em cidades pequenas, e o desafio é escalar','Gratuito para todos ou só para quem precisa?','Quem financia: impostos, empresas ou carros?'],
 ('parcial','Há bons resultados de aumento de passageiros e renda em cidades que adotaram a medida. Mas a tarifa zero sem fonte estável de dinheiro pode piorar o serviço, e por isso algumas cidades desistiram.')),
D(G,'armas','Armamento da população','Arma defende o cidadão ou aumenta as mortes?','Um dos debates mais divididos. Cerca de 72% dos homicídios no Brasil foram cometidos com armas de fogo em 2022.',
 ('Mais armas',['Direito de se defender','O Estado não chega a tempo','Criminoso já tem arma, e o cidadão não']),
 ('Menos armas',['Mais armas em circulação significam mais mortes','Brigas e acidentes viram tragédias','Armas legais podem ser desviadas ao crime']),
 ['Pesquisas variam entre países e métodos','Controle não elimina armas ilegais','Áreas rurais e urbanas têm realidades diferentes'],
 ('forte','A maior parte das pesquisas pesa contra a ampliação: no Brasil, estudos associam cada 1% a mais de armas a cerca de 1% a 2% a mais de homicídios, e o Estatuto do Desarmamento é associado a uma redução. Isso não elimina o argumento de autodefesa, mas mostra que seu custo coletivo é alto.'),
 [('Armas e violência doméstica','Uma arma em casa pode agravar o risco para mulheres.'),('Colecionadores e caçadores','O crescimento recente levantou o problema do desvio para o crime.')],
 [('Dossiê armas, violência e crimes: o que nos dizem 61 pesquisas recentes','https://thomasvconti.com.br/2017/dossie-armas-violencia-e-crimes-o-que-nos-dizem-61-pesquisas-recentes')]),
D(G,'seguranca-publica','Segurança pública','Penas duras ou prevenção e ressocialização?','O medo do crime é real, e costuma dominar as eleições. Em dezembro de 2026, a PEC da Segurança virou a Emenda Constitucional nº 142. Ela pôs na Constituição o Sistema Único de Segurança Pública (SUSP), permitiu polícias municipais civis sob condições e controle externo do Ministério Público, e mandou repassar a estados e ao Distrito Federal metade dos dois fundos nacionais da área.',
 ('Rigor',['Punição dissuade e protege vítimas','Impunidade estimula o crime','Direitos das vítimas vêm primeiro']),
 ('Prevenção',['Certeza da punição pesa mais do que o tamanho da pena','Presídios lotados fortalecem facções','Direitos humanos protegem também os inocentes']),
 ['Crimes têm causas diferentes','Polícia boa e direitos não se excluem','O efeito de uma política demora a aparecer'],
 ('parcial','Há evidências de que aumentar a certeza da punição funciona melhor do que aumentar a pena, e de que encarceramento em massa tem custos altos. Policiamento focado e investigação melhor costumam dar resultado, e nem toda política “dura” ou “branda” funciona.'),
 [('Ressocialização','Reduzir a reincidência protege a todos, inclusive as futuras vítimas.'),('Letalidade policial','Letalidade alta não garantiu menos crime, e inocentes morrem.')]),
D(G,'maioridade-penal','Maioridade penal','Reduzir a idade penal diminui o crime?','Hoje é de 18 anos. Quem é mais jovem responde pelo Estatuto da Criança e do Adolescente.',
 ('Reduzir',['Jovens sabem o que fazem','Sensação de impunidade','Vítimas merecem justiça']),
 ('Manter',['Prisão pode formar criminosos','Cérebro adolescente ainda está em formação','O problema começa na falta de escola e oportunidade']),
 ['Crimes graves geram comoção, embora adolescentes respondam por parte menor dos crimes','Dá para rever o sistema socioeducativo sem mudar a idade','Há países com idades diferentes, e resultados variados'],
 ('forte','Há pouca evidência de que reduzir a idade penal diminua o crime, e as prisões lotadas sugerem risco de piora. Isso não apaga a dor das vítimas, mas outras medidas, como escola, investigação e sistema socioeducativo melhor, têm mais apoio.')),
D(G,'desmilitarizacao','Desmilitarização da polícia','Polícia civil unificada ou manter o modelo militar?','O Brasil tem polícias militares estaduais, ligadas historicamente ao Exército, separadas da polícia civil.',
 ('Desmilitarizar',['Disciplina de guerra favorece violência contra civis','Hierarquia rígida pune o próprio policial','Polícia de ciclo completo investiga melhor']),
 ('Manter',['Hierarquia e disciplina garantem controle','O crime armado exige força','Mudar não resolve salários e formação']),
 ['“Desmilitarizar” pode significar coisas diferentes','Há polícias não militares muito violentas','Reforma exige mudar a Constituição, e tem resistência'],
 ('aberto','A pauta tem argumentos fortes, mas a evidência direta é limitada. Câmeras corporais, controle externo, formação e investigação têm mais evidência hoje. Vale avaliar cada mudança.')),
D(G,'narcoterrorismo','Combate ao narcoterrorismo','Tratar facções como terroristas funciona?','O termo cresceu com ações militares dos EUA na América Latina. Em 2026, o governo americano classificou o PCC e o CV como organizações terroristas, e o Brasil aprovou uma Lei Antifacção sem usar esse rótulo.',
 ('Tratar como guerra',['Facções controlam territórios e aterrorizam','Exige força e poderes especiais','Criminosos têm armas de guerra']),
 ('Tratar como crime organizado',['Terrorismo tem definição própria','Poderes amplos podem atingir inocentes','Seguir o dinheiro enfraquece mais do que operações']),
 ['Populações sob domínio de facções sofrem de verdade','A classificação pode abrir portas para intervenção estrangeira','A guerra às drogas tem resultado questionável há décadas'],
 ('parcial','As facções são uma ameaça grave. Mas operações letais costumam trazer pouco resultado duradouro. Inteligência, investigação financeira e presença do Estado têm apoio mais forte do que o rótulo.'),f=[('Poder paralelo','../poder-paralelo.html')]),
D(G,'drogas','Liberação das drogas','Proibir, descriminalizar ou legalizar?','Em 2024, o STF decidiu que portar até 40 g de maconha para uso pessoal não é crime, seguindo como infração administrativa.',
 ('Manter a proibição',['Drogas destroem vidas e famílias','Liberar pode aumentar o uso','Passa a mensagem errada a jovens']),
 ('Mudar o modelo',['A guerra às drogas prende muitos e mata muitos, sobretudo negros e pobres','Tratar como saúde e não como crime','Tira dinheiro das facções']),
 ['Descriminalizar e legalizar são coisas diferentes','Drogas diferentes têm riscos diferentes','Regular a venda traz novos riscos, como o lobby comercial'],
 ('parcial','Há evidências de que a descriminalização, como em Portugal desde 2001, não trouxe grande alta no uso, e reduziu danos e prisões. Já a legalização comercial tem resultados mais mistos. Que a proibição total tenha sido um sucesso é difícil de sustentar.')),
D(G,'pena-de-morte','Pena de morte','Justiça para crimes graves ou erro irreversível?','A Constituição proíbe, salvo em guerra declarada. Pesquisas mostram apoio significativo em certos momentos.',
 ('A favor',['Crimes bárbaros merecem punição máxima','Justiça para as vítimas','Impede a reincidência']),
 ('Contra',['Erros judiciais não podem ser desfeitos','Atinge mais os pobres','Não há prova sólida de dissuasão maior']),
 ['Emoção diante de casos concretos é legítima','Em países com polícia letal, o Estado já mata sem julgamento'],
 ('forte','A falta de prova de efeito dissuasivo e o risco de executar inocentes pesam muito contra, e a maioria dos países já aboliu na lei ou na prática. O argumento de retribuição é moral, e não se resolve só com dados.')),
D(DR,'aborto','Legalização do aborto','Direito da mulher ou proteção da vida em formação?','Um dos debates mais difíceis. No Brasil, é permitido em caso de estupro, risco de vida e anencefalia. Estima-se que uma em cada sete mulheres tenha feito um aborto até os 40 anos.',
 ('Contra a legalização',['A vida em formação tem valor desde cedo','O Estado deve protegê-la','Há alternativas, como adoção e apoio à gestante']),
 ('A favor da legalização',['Autonomia da mulher sobre o próprio corpo','Criminalizar não impede, e mata mulheres pobres','Uma gestação forçada também é um dano grave']),
 ['Quando começa o valor moral? Na concepção, na senciência ou no nascimento?','Dois bens sérios entram em conflito','Prazos e casos variam muito entre países'],
 ('parcial','A dimensão moral é difícil e segue aberta. A parte factual pesa: países que proíbem têm taxas de aborto semelhantes às dos que permitem, com muito mais risco à mulher. Quem quer reduzir abortos tem melhores ferramentas em educação sexual, contracepção e apoio às mães.'),
 [('Prazos','Muitos países permitem até cerca de 12 semanas, antes de a senciência fetal ser considerada provável.'),('Punir a mulher','Mesmo quem é contra pode discordar de prender a mulher.')]),
D(DR,'eutanasia','Eutanásia e suicídio assistido','Direito a morrer com dignidade ou risco para os vulneráveis?','Proibidos no Brasil, onde a ortotanásia, deixar de prolongar artificialmente a vida, é aceita. Permitidos em países como Holanda, Bélgica e Canadá.',
 ('A favor',['Autonomia diante de um sofrimento incurável','Evita agonia prolongada','Já ocorre às escondidas']),
 ('Contra',['Vida tem valor intrínseco','Idosos e pessoas com deficiência podem se sentir pressionados','Investir primeiro em cuidados paliativos']),
 ['Doença mental e idade avançada complicam a decisão','Regras começam restritas, e alguns países ampliaram','Religião e médicos têm posições diversas'],
 ('parcial','O argumento de reduzir sofrimento extremo em pessoa capaz de decidir é forte, com salvaguardas sólidas. O risco de pressão sobre vulneráveis é real e pede cuidados paliativos para todos. Veja a posição do site sobre sofrimento em Sobre.')),
D(DR,'identidade-lgbt','Políticas de identidade, gênero e direitos LGBTQIA+','Direitos iguais, família tradicional e os limites das pautas identitárias.','No Brasil, o STF reconheceu a união homoafetiva em 2011 e equiparou a homotransfobia ao racismo em 2019. O debate segue sobre escolas, esportes e linguagem.',
 ('Conservador',['Valoriza a família tradicional','Pais devem decidir sobre a educação moral','Preocupação com crianças e esportes femininos']),
 ('Progressista',['Pessoas LGBT têm os mesmos direitos','Sofrem violência e discriminação','Reconhecimento é questão de dignidade']),
 ['Direitos básicos e casos específicos, como os esportes, não têm o mesmo peso','Críticos dizem que a política de identidade pode dividir; defensores dizem que grupos sofrem de fato','Ambos os lados têm radicalismos'],
 ('forte','Em direitos básicos, a imparcialidade pesa claramente: ninguém escolheu a orientação sexual, e não há razão relevante para negar casamento, emprego e segurança. Pontos específicos, como políticas para menores e esportes, pedem mais cuidado e evidência.'),
 [('Linguagem neutra','Debate cultural, com pouco efeito sobre leis.'),('Atletas trans','Debate sobre justiça competitiva e inclusão, com regras por modalidade.')]),
D(DR,'igualdade-salarial','Igualdade salarial','Lei resolve, ou as diferenças vêm de escolhas?','A Lei 14.611/2023 exige salário igual para a mesma função. Dados do IBGE indicam mulheres ganhando cerca de 22% menos em média.',
 ('Mais lei',['Discriminação existe','Transparência expõe diferenças','Maternidade penaliza a carreira']),
 ('Menos lei',['Parte da diferença vem de área e horas','Custos para empresas','Já é ilegal discriminar']),
 ['A diferença média não é igual à diferença na mesma função','“Escolhas” também são influenciadas pelo cuidado com os filhos','A licença-parental pode pesar mais do que a multa'],
 ('parcial','Parte da diferença se explica por função e jornada, e parte persiste depois disso. Salário igual para trabalho igual é princípio de fácil defesa. O debate está nas medidas: creche e licença compartilhada podem pesar tanto quanto a fiscalização.')),
D(DR,'cotas','Cotas sociais e cotas raciais','Reservar vagas por renda, por escola pública ou por raça?','A Lei de Cotas de 2012 mudou o perfil das universidades federais. Ela combina critérios de escola pública, renda e raça, e foi revista em 2023.',
 ('Contra, ou só cotas sociais',['Mérito deveria decidir','Renda e escola pública já atingem muitos negros pobres','Raça é difícil de definir no Brasil']),
 ('A favor, inclusive das raciais',['Escravidão e racismo deixaram desigualdades','Pesquisas mostram desigualdade racial mesmo com a mesma renda','Negros de classe média também sofrem racismo','Mérito é influenciado pelo ponto de partida']),
 ['Cotas sociais e raciais podem se combinar','Fraudes nas autodeclarações levaram a bancas de verificação, que também geram polêmica','Por quanto tempo devem durar?','Cotas no serviço público e nas empresas seguem em debate'],
 ('parcial','Avaliações costumam mostrar que cotistas têm desempenho próximo ao de não cotistas, e que o acesso aumentou. A previsão de queda na qualidade não se confirmou como temido. Combinar critérios sociais e raciais tem boa justificativa, porque a desigualdade racial persiste mesmo entre pessoas com renda parecida. A duração e o desenho seguem em debate.'),
 [('Cotas sociais','Usam renda e escola pública. Atingem pobres de todas as cores.'),('Cotas raciais','Usam a autodeclaração de pretos, pardos e indígenas, com verificação em alguns casos.'),('A revisão de 2023','Manteve o sistema, reduziu o limite de renda e incluiu quilombolas.')]),
D(DR,'liberdade-expressao-debate','Liberdade de expressão irrestrita e discurso de ódio','Falar tudo, ou leis contra o ódio para proteger minorias?','O debate entre desregulamentação e defesa de minorias é um dos mais vivos das redes.',
 ('Liberdade ampla',['Calar opiniões impede correção de erros','Quem decide o que é ódio pode abusar','Mais fala é melhor do que censura']),
 ('Limites legais',['Ódio pode preparar violência','Ataques silenciam minorias','Racismo é crime']),
 ['Definir ódio de forma precisa é difícil','Modelos dos EUA e da Europa diferem','Decisões judiciais podem exagerar'],
 ('parcial','Quase ninguém defende liberdade sem nenhum limite, e quase todos aceitam punir ameaça e calúnia. Veja o paradoxo da tolerância. O critério mais defensável é o dano concreto, com processo e recurso.'),f=[('A lição completa','../liberdade-de-expressao.html'),('Paradoxo da tolerância','../respeitar-crencas.html')]),
D(DR,'religiao-estado','Religião e Estado laico','Até onde vai a fé na política?','O Brasil é laico, mas tem forte presença religiosa no debate público.',
 ('Mais presença religiosa',['Fé orienta valores de milhões','Laicidade não é hostilidade','Religiosos podem defender suas ideias']),
 ('Mais separação',['Lei vale para todos os credos e descrentes','Minorias religiosas são as mais vulneráveis','Religião não deveria ser moeda eleitoral']),
 ['Ninguém deixa seus valores em casa ao votar','Isenções e símbolos dividem opiniões'],
 ('forte','A laicidade protege também quem crê. Quem aceitaria regras de outra religião sobre si dificilmente pode impor as suas. Religiosos podem participar, mas leis para todos pedem razões que todos possam avaliar.'),f=[('Religião e Estado','../religiao-e-estado.html')]),
D(DR,'imigracao','Imigração, fronteiras e globalização','Fronteiras rígidas e soberania, ou acolhimento humanitário?','Um tema central na Europa e nos EUA, e presente em Roraima no caso venezuelano.',
 ('Fronteiras rígidas',['Países podem decidir quem entra','Pressão sobre serviços','Preocupação com cultura e segurança']),
 ('Acolhimento',['Ninguém escolhe onde nasce','Refugiados fogem de risco','Imigrantes contribuem']),
 ['Efeitos variam por local e ritmo de chegada','Direito de asilo é diferente de migração econômica, embora a fronteira seja menos clara do que parece: quem foge de seca ou fome corre riscos parecidos aos de quem foge de perseguição, mas não é coberto pela definição de refugiado da ONU de 1951, como apontou o filósofo Peter Singer em Ética Prática','Globalismo costuma virar teoria conspiratória, e soberania também é uma preocupação legítima'],
 ('forte','Culpar imigrantes por crimes e desemprego não se sustenta como regra, e a ideia de um povo superior não passa em nenhum teste de imparcialidade. Quantas pessoas receber e como integrá-las segue sendo uma discussão legítima.'),f=[('O perigo de culpar o estrangeiro','../perigo-de-culpar-o-estrangeiro.html'),('Globalização','../globalizacao.html')]),
D(DR,'apostas','Vício em apostas','Liberdade de apostar ou problema de saúde pública?','As bets foram regulamentadas e cresceram muito. Dados do Banco Central indicaram bilhões gastos via Pix por beneficiários do Bolsa Família em um único mês de 2024.',
 ('Liberar e regular',['Adultos são livres','Regular é melhor do que deixar ilegal','Arrecada impostos']),
 ('Restringir',['Vício destrói famílias e endivida','Publicidade agressiva alcança jovens','Os mais pobres perdem mais']),
 ['Proibir pode empurrar para sites ilegais','Propaganda e design viciante são parte do problema','Patrocínios ligam as bets ao esporte e a influenciadores'],
 ('forte','Mesmo quem defende liberdade pode aceitar limites onde há vício e assimetria: a casa sempre leva vantagem, e as plataformas são desenhadas para reter. Restringir a publicidade, proteger os vulneráveis e tratar como saúde têm forte justificativa.')),
D(AN,'clima','Políticas ambientais e mudanças climáticas','Desenvolvimento econômico ou preservação e transição?','O aquecimento causado por humanos é consenso científico. O debate político é sobre o que fazer, e a que custo.',
 ('Prioridade ao desenvolvimento',['Países pobres precisam crescer','Regras demais travam agro e indústria','Quem poluiu mais historicamente deve pagar']),
 ('Prioridade à transição',['O custo de não agir é maior','Secas e enchentes já atingem os mais pobres','A floresta vale mais em pé']),
 ['Países e setores têm responsabilidades diferentes','Empregos locais precisam de transição','Tecnologia e preço de carbono têm desenhos variados'],
 ('forte','Negar o aquecimento causado por humanos não se sustenta. O debate legítimo é sobre ritmo, custo e quem paga. Pensar o ambiente deve incluir também os animais afetados.'),
 [('Amazônia','Soberania e cooperação internacional, com o desmatamento como questão central.'),('Pecuária','Uma grande fonte de emissões no Brasil, além do impacto sobre animais.')]),
D(AN,'direitos-animais','Direitos dos animais','Animais merecem direitos, ou só bom trato?','Bilhões de animais sencientes são criados e mortos por ano. A posição do site está declarada em Sobre.',
 ('Uso com bem-estar',['Humanos têm prioridade','Cultura e economia dependem desses usos','Melhorar o trato basta']),
 ('Direitos e inclusão',['Senciência é o que importa, e não a espécie','Interesses semelhantes pedem consideração semelhante','Alternativas existem para boa parte dos usos']),
 ['Até onde vai o círculo: insetos, animais selvagens?','Transição econômica exige cuidado com trabalhadores','Cultura e religião têm peso real'],
 ('forte','A imparcialidade pesa aqui: a espécie, assim como a cor, não muda o fato de que dor é dor. Que práticas evitáveis causem enorme sofrimento é difícil de justificar por trás do véu. Como fazer a transição, e até onde vai a proteção, segue em aberto.'),f=[('Inclusão moral e sencientismo','../sencientismo.html')]),
D(AN,'animais-de-rua','Animais de rua','Castrar, abrigar, sacrificar ou culpar os donos?','Milhões de cães e gatos vivem nas ruas no Brasil, e o tema passa muito por prefeituras.',
 ('Foco em controle',['Risco de doenças e acidentes','Recolher e reduzir a população','Orçamento tem outras prioridades']),
 ('Foco em bem-estar',['Animais sofrem nas ruas','Castração em massa e adoção','Punição para abandono e maus-tratos']),
 ['Protetoras independentes carregam boa parte do trabalho','Abrigos enchem rápido e custam caro','Fauna silvestre também sofre com animais soltos'],
 ('forte','A castração em larga escala, a vacinação, a identificação e a adoção são mais éticas e tendem a ser mais eficazes no longo prazo do que recolher e matar, prática que foi sendo abandonada no Brasil.'),
 [('O que diz a lei','A Lei 14.228/2021 proibiu os centros de controle de zoonoses de matar cães e gatos saudáveis, e a Lei 14.064/2020 aumentou a pena para maus-tratos a cães e gatos para 2 a 5 anos de reclusão.'),('Castração e adoção','Programas públicos de castração gratuita, microchip e feiras de adoção atacam a causa: o nascimento de novos animais sem dono.'),('Hospitais veterinários públicos','São Paulo mantém hospitais veterinários públicos desde 2012, e outras cidades criaram serviços parecidos para tutores de baixa renda. Há propostas de um “SUS dos animais” no Congresso; o debate é quanto custa e quem paga.'),('Abandono','Muitos animais de rua já tiveram dono. Abandonar é crime, mas a fiscalização é rara.')],
 [('Política baseada na senciência','../politica-baseada-na-senciencia.html'),('Direitos animais','direitos-animais.html'),('Pragas urbanas e espécies invasoras','pragas-e-especies-invasoras.html')]),
D(AN,'terras-indigenas','Terras indígenas e marco temporal','Direito originário ou segurança jurídica para produtores?','O STF rejeitou a tese do marco temporal em 2023, e o Congresso aprovou uma lei em sentido contrário. Em dezembro de 2025, o STF derrubou o marco também nessa lei, e o Senado aprovou uma proposta para colocá-lo na Constituição, que foi para a Câmara.',
 ('A favor do marco',['Dá segurança a quem produz','Evita conflitos sobre terras antigas','Teme perdas para o agro']),
 ('Contra o marco',['Povos foram expulsos à força antes de 1988','Direito é anterior ao Estado','Terras indígenas protegem a floresta']),
 ['Produtores de boa-fé também têm direitos','Indenizações mudam o conflito','Garimpo e grilagem complicam o quadro'],
 ('parcial','Exigir presença em 1988 de quem foi expulso antes é difícil de defender por imparcialidade. Compensar ocupantes de boa-fé é um caminho que reconhece os dois lados.')),
D(TI,'regulamentacao-redes','Regulamentação das redes','Responsabilizar plataformas ou proteger a liberdade?','Em 2025, o STF ampliou a responsabilidade das plataformas por certos conteúdos.',
 ('Regular',['Algoritmos amplificam ódio e mentira','Crianças estão expostas','Empresas lucram com o dano']),
 ('Limitar a regulação',['Risco de censura','Governos podem abusar','Remoção em excesso prejudica debate']),
 ['Direito de falar é diferente de direito de ser amplificado','Transparência é mais fácil de defender do que remoção','Decisão por juízes ou por agência?'],
 ('parcial','Exigir transparência de algoritmos, proteção a crianças e canais de recurso tem amplo apoio. Dar a qualquer governo o poder de decidir o que é verdade é o maior risco. Bons desenhos fogem dos dois extremos.')),
D(TI,'bigtechs','Bigtechs','Inovação ou poder demais?','Poucas empresas concentram busca, redes, publicidade e nuvem.',
 ('Deixar competir',['Serviços gratuitos e úteis','Regular demais atrasa a inovação','Empresas caem quando surge algo melhor']),
 ('Limitar o poder',['Monopólio prejudica concorrentes e imprensa','Dados pessoais viram poder','Influência sobre eleições e governos','São empresas privadas que buscam lucro e têm mais poder que muitos países: a receita da Amazon passou de US$ 600 bilhões em 2024, mais que o PIB da maioria das nações, e poucas delas controlam a informação que bilhões de pessoas recebem','Usam dinheiro e plataforma para ajudar políticos que defendem seus interesses: estão entre os maiores gastos com lobby nos EUA e na União Europeia, Meta e Amazon doaram US$ 1 milhão cada à posse de Trump em 2025, e no Brasil Google e Telegram fizeram campanha aos usuários contra o PL das Fake News em 2023']),
 ['Serviço grátis se paga com dados','Empresas ficam acima de países','Comparar receita com PIB é aproximado: um mede vendas, o outro a riqueza produzida; o poder real está no controle de dados, informação e infraestrutura','Sedes fora complicam impostos e fiscalização'],
 ('parcial','Há boas razões para aplicar leis de concorrência, proteger dados e cobrar impostos. Veja o caso Cambridge Analytica. O risco oposto é sufocar empresas menores com regras que só as gigantes conseguem cumprir.'),f=[('Cambridge Analytica','../cambridge-analytica.html')]),
D(TI,'inteligencia-artificial','Regulamentação da inteligência artificial','Inovar primeiro ou prevenir danos?','O PL 2338 passou no Senado em 2024 e foi para a Câmara, que aprovou a urgência em dezembro de 2026, mas ainda não votou o texto. A União Europeia já aprovou uma lei própria.',
 ('Regular pouco',['Pode atrasar pesquisa e empresas nacionais','A tecnologia muda rápido','Leis já existentes cobrem muitos casos']),
 ('Regular mais',['Viés, fraudes e deepfakes já causam dano','Empregos e direitos autorais em risco','Riscos graves pedem prevenção']),
 ['Regra para um chatbot é diferente de regra para saúde ou armas','Empresas pedem regras e também resistem a elas','Coordenação global é difícil'],
 ('aberto','Regular por nível de risco tem bom apoio. O ponto difícil é saber o que será possível em poucos anos. Vale desconfiar tanto de “vai resolver tudo” quanto de “vai acabar com tudo”.')),
D(TI,'fake-news','Fake news','Punir a mentira, ou educar contra ela?','Mentiras circulam em grupos, redes e até em campanhas.',
 ('Punir mais',['Mentiras causam dano real','Eleições ficam em risco','Quem lucra deve pagar']),
 ('Educar e cuidar da liberdade',['Definir falso pode virar censura','Checagem e educação midiática são melhores','O governo pode ser parte do problema']),
 ['Erro, opinião e mentira deliberada são coisas diferentes','Correção muitas vezes chega tarde','Tecnologia torna a falsificação mais fácil'],
 ('parcial','A mentira deliberada que causa dano já pode responder na Justiça. Educação midiática, transparência e seguir o dinheiro têm mais apoio do que dar a alguém o poder de ser o juiz da verdade.'),f=[('Checagem de fatos','../checagem-de-fatos.html'),('Ranking da mentira','../ranking-da-mentira.html')]),
D(TI,'pseudociencias','Pseudociências na saúde pública','O SUS deve pagar por práticas sem evidência?','O Brasil oferece práticas integrativas no SUS, como homeopatia, e a pandemia trouxe o debate sobre o “tratamento precoce”.',
 ('Liberdade de escolha',['Pacientes relatam alívio','Desconfiança da indústria farmacêutica','Medicina também erra']),
 ('Evidência primeiro',['Dinheiro público deve ir para o que funciona','Falsa cura atrasa tratamento e mata','Efeito placebo não é efeito da terapia']),
 ['Médicos também podem ser pouco atenciosos, e parte da busca vem disso','A liberdade de usar é diferente de pagar com dinheiro público','Nem tudo foi bem pesquisado ainda'],
 ('forte','Aqui a balança pesa com clareza: dinheiro público e recomendação oficial devem seguir a evidência, sobretudo em casos graves. Tratamentos ineficazes contra a covid-19 mostraram esse custo. Adultos ainda podem fazer suas escolhas privadas.')),
D(TI,'evidencias-debate','Evidências ou valores: como decidir?','Decidir por dados ou por valores?','Quase todo mundo diz usar evidências, até escolher quais.',
 ('Evidência em primeiro lugar',['Evita gastar em ideias que não funcionam','Permite corrigir erros','Reduz a influência de ideologia']),
 ('Limites da evidência',['Valores não saem de planilhas','Estudos têm vieses e contextos','Tecnocracia pode calar o debate']),
 ['Nem tudo dá para testar','Quem financia a pesquisa influencia a pergunta'],
 ('forte','Testar e medir é melhor do que não testar, e isso é difícil de contestar. Mas dados informam, e não decidem sozinhos. É preciso separar a pergunta de valor da pergunta de fato.'),f=[('A lição completa','../politicas-baseadas-em-evidencias.html')]),
D(IN,'voto-obrigatorio','Voto obrigatório','Dever cívico ou liberdade de não votar?','O Brasil é um dos poucos países grandes com voto obrigatório.',
 ('Manter',['Inclui os mais pobres no eleitorado','Fortalece a legitimidade','Educa para a cidadania']),
 ('Tornar facultativo',['Votar é um direito, e não uma obrigação','Quem vota sem se informar pesa igual','Campanhas teriam que convencer']),
 ['A obrigação tem sanções pequenas','O voto facultativo tende a reduzir a participação dos mais pobres'],
 ('aberto','É uma escolha de valores. Vale saber que o fim da obrigação tende a mudar quem vota, e isso muda os incentivos dos políticos.')),
D(IN,'poder-do-stf','Poder do STF','Guardião da Constituição ou ativismo judicial?','O Supremo tomou decisões sobre urnas, redes e costumes, e virou centro de disputas.',
 ('Mais limites',['Ministros não são eleitos','Decisões individuais pesam demais','Mandatos fixos dariam mais equilíbrio']),
 ('Defesa da atuação',['Protege minorias e eleições','Foi decisivo contra o golpismo','Omissão do Congresso abre espaço']),
 ['Dá para defender o tribunal e também criticar decisões','“Fechar o STF” é diferente de reformar','Quem hoje aplaude pode reclamar amanhã'],
 ('parcial','Reformas, como limitar decisões monocráticas ou criar mandatos, podem ser debatidas dentro das regras. Pedir o fechamento do tribunal é outra coisa, e tem histórico autoritário.'),f=[('O perigo de questionar a democracia','../perigo-de-questionar-a-democracia.html')]),
]
next(d for d in DEBATES_P if d['s'] == 'aborto').update(extra='''<h2>Duas formas diferentes de defender o aborto legal</h2>
<p>Quem defende a legalização nem sempre usa o mesmo argumento. Vale separar duas ideias principais, porque uma pode ser aceita sem a outra. Elas respondem a perguntas diferentes: <strong>o feto já pode sentir?</strong> e <strong>mesmo que ele tenha interesses, quem decide sobre o corpo da mulher?</strong></p>
<h3>1. A defesa pela senciência: até quando ainda não há quem sinta</h3>
<p>Senciência é a capacidade de sentir, como ter dor, medo ou prazer. Para muita gente, é ela que faz alguém ter interesses próprios: uma pedra não pode ser prejudicada, e um cachorro pode, porque há alguém ali para quem as coisas importam.</p>
<p>Em uma gestação, essa capacidade não surge de uma vez. No início, há um grupo de células, depois um embrião e depois um feto, ainda sem as estruturas cerebrais ligadas à experiência consciente. Sociedades médicas, como o colégio britânico de obstetras em um relatório de 2010, situam a possibilidade de dor por volta de 24 semanas, quando as conexões com o córtex se formam.</p>
<table><thead><tr><th>Fase</th><th>O que dizem as pesquisas, em geral</th></tr></thead><tbody>
<tr><td>Primeiras semanas</td><td>Não há sistema nervoso capaz de sentir</td></tr>
<tr><td>Até cerca de 12 semanas</td><td>Sistema nervoso em formação, e senciência considerada muito improvável</td></tr>
<tr><td>De 12 a 24 semanas</td><td>Zona de debate: a visão mais aceita diz que ainda não, e alguns pesquisadores admitem que pode haver alguma forma de dor antes de 24 semanas</td></tr>
<tr><td>Depois de 24 semanas</td><td>A senciência torna-se plausível, e a preocupação moral aumenta muito</td></tr>
</tbody></table>
<p><strong>A conclusão desta defesa:</strong> interromper uma gestação antes do início da senciência não faz ninguém sofrer, porque ainda não há quem sofra. Isso sustenta limites de tempo: quanto mais avançada a gestação, mais forte o motivo para proteger o feto. É o mesmo critério usado para incluir animais na moral.</p>
<p><strong>O que dizem os críticos:</strong> o embrião tem o potencial de se tornar uma pessoa e teria um futuro a perder. A resposta comum é que potencial não é o mesmo que interesse atual, mas essa é uma questão filosófica séria. Como o momento exato é incerto, também é prudente deixar uma margem de segurança.</p>
<h3>2. A defesa pela autonomia: o direito da mulher sobre o próprio corpo</h3>
<p>Esta defesa funciona mesmo para quem acha que o feto já tem algum valor. Ela parte de outra pergunta: alguém pode ser obrigado por lei a usar o próprio corpo para manter outra pessoa viva?</p>
<p>A filósofa Judith Thomson propôs um exemplo famoso. Imagine acordar ligada a um violinista famoso, doente, que precisa do seu corpo por nove meses para sobreviver. Seria generoso aceitar. Mas o Estado poderia obrigar você? Pela mesma lógica, ninguém é obrigado por lei a doar um rim ou sangue, nem para salvar o próprio filho.</p>
<p>Gestar não é pouca coisa. Envolve meses de mudanças no corpo, riscos à saúde e à vida, parto, e efeitos sobre estudo, trabalho e futuro. Quem defende esse argumento pesa os interesses dos dois lados: de um lado, uma pessoa adulta, consciente, com projetos, medos, relações e a própria saúde em jogo; de outro, um feto que, nas fases iniciais, ainda não tem experiências nem desejos. Por isso, conclui que o interesse da mulher é maior, sobretudo no início da gestação.</p>
<p><strong>O que dizem os críticos:</strong> o exemplo do violinista se aplica mal quando a gravidez veio de sexo consentido, porque haveria responsabilidade pelo resultado. A resposta é que aceitar um risco não obriga a aceitar todas as suas consequências, como quem dirige não perde o direito a ser operado depois de um acidente. Críticos também dizem que a autonomia tem limites quando há outra vida, e esse peso cresce com o avanço da gestação.</p>
<h3>Como as duas se combinam</h3>
<table><thead><tr><th>Momento</th><th>Senciência</th><th>Autonomia</th></tr></thead><tbody>
<tr><td>Início da gestação</td><td>Não há quem sofra</td><td>O interesse da mulher pesa muito mais</td></tr>
<tr><td>Fim da gestação</td><td>Já pode haver quem sofra</td><td>O conflito entre os dois fica muito mais difícil</td></tr>
</tbody></table>
<p>É por isso que muitos países permitem o aborto por decisão da mulher nas primeiras semanas, e limitam depois, salvo em casos graves. Quem é contra costuma rejeitar as duas premissas, por entender que a vida humana tem valor desde a concepção, muitas vezes por razões religiosas ou filosóficas. Essa posição merece ser ouvida, mas uma lei para todos pede razões que todos possam avaliar.</p>
''', fx=[('Reconsidering fetal pain (2020)', 'https://jme.bmj.com/content/46/1/3'), ('A Defense of Abortion', 'https://en.wikipedia.org/wiki/A_Defense_of_Abortion'), ('Beginning of human personhood (Wikipédia)', 'https://en.wikipedia.org/wiki/Beginning_of_human_personhood'), ('Fetal pain (Wikipédia)', 'https://en.wikipedia.org/wiki/Fetal_pain')])
# nome, url, descrição, grupo, âmbito
NAC, INT = 'Nacionais', 'Internacionais'
GRUPOS_S = ['Dados e evidências', 'Checagem de fatos', 'Avaliação de viés midiático', 'Jornalismo investigativo', 'Transparência governamental', 'Observatório de políticos', 'Observatório do terceiro setor']
SITES_U = [
('Agência Lupa','https://www.agencialupa.org/','Agência de checagem e educação midiática.','Checagem de fatos',NAC),
('Aos Fatos','https://www.aosfatos.org','Checagem e monitoramento de desinformação.','Checagem de fatos',NAC),
('Projeto Comprova','https://projetocomprova.com.br','Coalizão de veículos que investiga boatos.','Checagem de fatos',NAC),
('Fato ou Fake','https://g1.globo.com/fato-ou-fake','Serviço de checagem do Grupo Globo.','Checagem de fatos',NAC),
('Estadão Verifica','https://www.estadao.com.br/estadao-verifica','Checagem do jornal O Estado de S. Paulo.','Checagem de fatos',NAC),
('Boatos.org','https://www.boatos.org','Site dedicado a desmentir boatos.','Checagem de fatos',NAC),
('Snopes','https://www.snopes.com','Um dos mais antigos sites de checagem.','Checagem de fatos',INT),
('PolitiFact','https://www.politifact.com','Avalia afirmações de políticos dos EUA.','Checagem de fatos',INT),
('FactCheck.org','https://www.factcheck.org','Projeto do Annenberg Public Policy Center.','Checagem de fatos',INT),
('Full Fact','https://fullfact.org','Checagem independente no Reino Unido.','Checagem de fatos',INT),
('AFP Factuel','https://factcheck.afp.com','Checagem da agência francesa AFP.','Checagem de fatos',INT),
('IFCN','https://www.poynter.org/ifcn','Rede internacional que define padrões de checagem.','Checagem de fatos',INT),
('Manchetômetro','https://www.manchetometro.com.br','Acompanha a cobertura da política na grande mídia brasileira.','Avaliação de viés midiático',NAC),
('AllSides','https://www.allsides.com','Mostra como veículos à esquerda, ao centro e à direita tratam o mesmo tema.','Avaliação de viés midiático',INT),
('Ad Fontes Media','https://adfontesmedia.com','Criadora de um mapa de viés e confiabilidade de veículos.','Avaliação de viés midiático',INT),
('Media Bias/Fact Check','https://mediabiasfactcheck.com','Grande base que classifica o viés de fontes.','Avaliação de viés midiático',INT),
('Ground News','https://ground.news','Compara como diferentes veículos enquadram as notícias.','Avaliação de viés midiático',INT),
('NewsGuard','https://www.newsguardtech.com','Notas de confiabilidade de sites, com critérios públicos.','Avaliação de viés midiático',INT),
('Abraji','https://www.abraji.org.br','Associação Brasileira de Jornalismo Investigativo.','Jornalismo investigativo',NAC),
('Revista piauí','https://piaui.uol.com.br','Revista mensal de reportagens longas.','Jornalismo investigativo',NAC),
('Agência Pública','https://apublica.org','Jornalismo investigativo sem fins lucrativos.','Jornalismo investigativo',NAC),
('Spotniks','https://www.youtube.com/spotniks','Canal de vídeos e reportagens sobre política e economia, com linha liberal declarada.','Jornalismo investigativo',NAC),
('Repórter Brasil','https://reporterbrasil.org.br','Investiga trabalho escravo e violações de direitos.','Jornalismo investigativo',NAC),
('ProPublica','https://www.propublica.org','Redação independente e sem fins lucrativos dos EUA.','Jornalismo investigativo',INT),
('The Intercept','https://theintercept.com','Jornalismo adversarial sobre o poder.','Jornalismo investigativo',INT),
('ICIJ','https://www.icij.org','Consórcio global, responsável por investigações como os Panama Papers.','Jornalismo investigativo',INT),
('Repórteres Sem Fronteiras','https://rsf.org','Defesa da liberdade de imprensa e ranking mundial.','Jornalismo investigativo',INT),
('Freedom of the Press Foundation','https://freedom.press','Defende a liberdade de imprensa e protege fontes.','Jornalismo investigativo',INT),
('WikiLeaks','https://wikileaks.org','Publica documentos vazados. Trata-se de material bruto, e o projeto é controverso.','Jornalismo investigativo',INT),
('Distributed Denial of Secrets','https://ddosecrets.org','Arquivo de dados vazados e hackeados. Material bruto, a ser usado com cuidado.','Jornalismo investigativo',INT),
('Transparência Brasil','https://www.transparencia.org.br','Organização que aponta falhas no sistema público que favorecem a corrupção.','Transparência governamental',NAC),
('Portal da Transparência','https://portaldatransparencia.gov.br','Gastos do governo federal.','Transparência governamental',NAC),
('Transparência Internacional Brasil','https://transparenciainternacional.org.br','Capítulo brasileiro da organização anticorrupção.','Transparência governamental',NAC),
('Querido Diário','https://queridodiario.org.br','Busca nos diários oficiais de municípios.','Transparência governamental',NAC),
('OpenSecrets','https://www.opensecrets.org','Rastreia o dinheiro na política dos EUA.','Transparência governamental',INT),
('Ranking dos Políticos','https://ranking.org.br','Avalia deputados e senadores. Tem critérios próprios, com visão liberal: confira o método.','Observatório de políticos',NAC),
('Perfil Político','https://perfilpolitico.serenata.ai','Compara histórico e características de candidatos.','Observatório de políticos',NAC),
('De Olho em Você','https://deolhoemvoce.com.br','Painel com gastos da cota parlamentar, emendas e votações de deputados e senadores, a partir de dados da Câmara, do Senado e do Portal da Transparência.','Observatório de políticos',NAC),
('GPS Partidário 2026 (Folha)','https://www1.folha.uol.com.br/poder/2026/09/folha-lanca-gps-partidario-2026-analise-de-dados-que-mostra-posicao-politica-na-pratica.shtml','Posiciona os partidos no espectro pelo que fazem: votos, migrações, frentes, coligações e doações.','Observatório de políticos',NAC),
('GPS Partidário: dados e método','https://github.com/deltafolha/gps-partidario-2026','Código e dados abertos do GPS Partidário.','Observatório de políticos',NAC),
('Observatório do Legislativo Brasileiro','https://olb.org.br','Pesquisas e dados sobre o Congresso.','Observatório de políticos',NAC),
('Publique-se','https://www.publique-se.org.br','Consulta a processos ligados a políticos.','Observatório de políticos',NAC),
('Observatório do Terceiro Setor','https://observatorio3setor.org.br','Portal de notícias sobre causas e projetos sociais.','Observatório do terceiro setor',NAC),
('Nonprofit Explorer','https://projects.propublica.org/nonprofits','Dados fiscais de entidades sem fins lucrativos dos EUA.','Observatório do terceiro setor',INT),
('Animal Charity Evaluators','https://animalcharityevaluators.org','Avalia as formas mais eficazes de ajudar animais.','Observatório do terceiro setor',INT),
('ACE: entidades avaliadas','https://animalcharityevaluators.org/evaluated-charities','Lista de organizações avaliadas pela ACE.','Observatório do terceiro setor',INT),
('ACE: base de pesquisas','https://animalcharityevaluators.org/blog/introducing-research-database','Milhares de estudos sobre a defesa dos animais.','Observatório do terceiro setor',INT),
('Coefficient Giving','https://coefficientgiving.org','Grande financiadora de doações orientadas a impacto.','Observatório do terceiro setor',INT),
('Animal Welfare Observatory','https://animalwelfareobservatory.org','Questiona regras da indústria de alimentos em favor dos animais.','Observatório do terceiro setor',INT),
('The Life You Can Save','https://www.thelifeyoucansave.org.au','Recomenda entidades eficazes contra a pobreza extrema.','Observatório do terceiro setor',INT),
('Evidence Action','https://www.evidenceaction.org','Entidade de saúde global baseada em evidências.','Observatório do terceiro setor',INT),
('Rethink Priorities','https://rethinkpriorities.org','Pesquisa para melhorar vidas humanas e de animais.','Observatório do terceiro setor',INT),
]

from lote_debates_livros import DEBATES_NOVOS
DEBATES_P += DEBATES_NOVOS
from debates_2026 import DEBATES_REV, PREVIDENCIA
DEBATES_P[:] = [PREVIDENCIA if d['s'] == 'previdencia' else d for d in DEBATES_P] + DEBATES_REV
from economia_trabalho import DEBATE_MERCADO_INTERNO
DEBATES_P.append(DEBATE_MERCADO_INTERNO)
from debates_liberdade import DEBATE_LIBERAIS
DEBATES_P.append(DEBATE_LIBERAIS)
from direito import DEBATES_DIREITO, MD as _MD
DEBATES_P += DEBATES_DIREITO
if _MD not in TEMAS_D: TEMAS_D.append(_MD)
from debates_tecnologia import DEBATES_TEC
DEBATES_P += DEBATES_TEC
from debates_animais import DEBATES_ANIMAIS
DEBATES_P += DEBATES_ANIMAIS
assert len({d['s'] for d in DEBATES_P}) == len(DEBATES_P)
SITES_U.append(('Our World in Data','https://ourworldindata.org','Dados e gráficos sobre o mundo todo.','Dados e evidências',INT))
SITES_U.append(('Sentient Media','https://sentientmedia.org','Jornalismo sobre pecuária e animais.','Notícias e reportagem',INT))
# antigos sites de "Onde acompanhar", mesclados aqui
from brasil import SITES as _SA
next(d for d in DEBATES_P if d['s'] == 'seguranca-publica')['fx'] = [('Emenda Constitucional nº 142 (Planalto)', 'https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc142.htm')]
_MAP = {'Investigação e bastidores': 'Jornalismo investigativo', 'Checar fatos': 'Checagem de fatos', 'Medir viés': 'Avaliação de viés midiático'}
_dom = lambda u: u.split('//')[-1].removeprefix('www.').rstrip('/')  # endereço completo: o G1 e o Fato ou Fake dividem o domínio
_tem = {_dom(x[1]) for x in SITES_U}
_nome = lambda n: n.lower().removeprefix('revista ').strip()  # evita o mesmo site com dois endereços
_nomes = {_nome(x[0]) for x in SITES_U}
_INT_NOMES = {'AP', 'Reuters'}  # agências estrangeiras da lista antiga
for _g, _its in _SA.items():
    _gr = _MAP.get(_g, _g)
    if _gr not in GRUPOS_S: GRUPOS_S.append(_gr)
    for _n, _u, _d in _its:
        if _dom(_u) in _tem or _nome(_n) in _nomes: continue
        _tem.add(_dom(_u)); _nomes.add(_nome(_n)); SITES_U.append((_n, _u, _d.rstrip('.') + '.', _gr, INT if _n in _INT_NOMES else NAC))
_ORD = ['Aprender política', 'Notícias e reportagem', 'Checagem de fatos', 'Avaliação de viés midiático', 'Jornalismo investigativo', 'Transparência governamental', 'Fontes oficiais', 'Dados e evidências', 'Observatório de políticos', 'Observatório do terceiro setor']
GRUPOS_S.sort(key=lambda x: _ORD.index(x) if x in _ORD else 99)
