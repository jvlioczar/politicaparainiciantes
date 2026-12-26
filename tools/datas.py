"""Dossiês cujo texto mudou em dezembro de 2026. O topo dos outros segue com a data da revisão de novembro.
Ao mudar o texto de um dossiê, acrescente aqui 'pasta/endereço'."""
DEZEMBRO = set('''
mundo/benjamin-netanyahu mundo/donald-trump mundo/evo-morales mundo/julian-assange mundo/nicolas-maduro mundo/vladimir-putin partidos/agir
partidos/avante partidos/mdb partidos/missao partidos/pco partidos/pdt partidos/pl partidos/pode partidos/pp partidos/prd partidos/prtb partidos/psb
partidos/psd partidos/psdb partidos/psol partidos/pt partidos/rede partidos/republicanos partidos/solidariedade partidos/uniao
politicos/abraham-weintraub politicos/adrilles-jorge politicos/alexandre-frota politicos/alfredo-kaefer politicos/allan-dos-santos
politicos/alvaro-dias politicos/amanda-vettorazzo politicos/ana-elisa politicos/anderson-torres politicos/andre-fernandes politicos/andre-janones
politicos/andre-roncaglia politicos/anthony-garotinho politicos/antonia-fontenelle politicos/antonio-palocci politicos/antonio-tabet
politicos/arthur-do-val politicos/augusto-heleno politicos/baleia-rossi politicos/barbara-destefani politicos/bento-albuquerque
politicos/bernardo-kuster politicos/bernardo-mello-franco politicos/bia-kicis politicos/braga-netto politicos/bruno-engler politicos/bruno-paes-manso
politicos/bruno-torturra politicos/carla-zambelli politicos/carlos-bolsonaro politicos/carlos-jordy politicos/carmelo-neto politicos/carolina-oms
politicos/carolline-sarda politicos/caue-araujo politicos/celso-rocha-de-barros politicos/ciro-nogueira politicos/daniel-silveira
politicos/debora-pill politicos/delegado-bruno-lima politicos/delegado-yasser politicos/deltan-dallagnol politicos/eduarda-campopiano
politicos/eduardo-bolsonaro politicos/eduardo-bueno politicos/eduardo-cunha politicos/eduardo-pazuello politicos/fabio-faria politicos/fabio-porchat
politicos/felipe-sestaro politicos/fernando-collor politicos/fernando-haddad politicos/fernando-henrique-cardoso politicos/filippe-poubel
politicos/flavio-bolsonaro politicos/gabriel-landi politicos/gilberto-dimenstein politicos/gilberto-kassab politicos/gilson-machado
politicos/gleisi-hoffmann politicos/glenda-varotto politicos/goncalves-dias politicos/guido-mantega politicos/gustavo-gaiofato politicos/gustavo-gayer
politicos/gustavo-machado politicos/guto-zacarias politicos/helder-barbalho politicos/heribaldo-maia politicos/humberto-matos politicos/ian-neves
politicos/isis-mustafa politicos/ivan-mizanzuk politicos/ivana-jinkings politicos/jair-bolsonaro politicos/jaques-wagner politicos/jesse-kuchla
politicos/joao-carvalho politicos/joao-paulo-pacifico politicos/joao-vicente-de-castro politicos/joaquim-leite politicos/jorge-paulo-lemann
politicos/jose-carlos-oliveira politicos/jose-dirceu politicos/jose-genoino politicos/jose-guimaraes politicos/jose-kobori politicos/jose-serra
politicos/julia-zanatta politicos/juscelino-filho politicos/laura-sabino politicos/leandro-konder politicos/levy-fidelix politicos/livian-weber-asmar
politicos/lola-aronovich politicos/lucas-pavanato politicos/luide-matos politicos/luiz-henrique-mandetta politicos/macae-evaristo
politicos/marcel-van-hattem politicos/marcelo-alvaro-antonio politicos/marcelo-crivella politicos/marcia-lopes politicos/marcio-franca
politicos/marcos-pereira politicos/maria-da-penha politicos/marielle-franco politicos/matheus-laiola politicos/michel-temer
politicos/michelle-bolsonaro politicos/milly-lacombe politicos/milton-ribeiro politicos/nana-queiroz politicos/nikolas-ferreira politicos/omar-aziz
politicos/onyx-lorenzoni politicos/otoni-de-paula politicos/otto-alencar politicos/pablo-capile politicos/patricia-lelis politicos/paulo-bilynskyj
politicos/paulo-figueiredo politicos/paulo-maluf politicos/paulo-teixeira politicos/pedro-marin politicos/pietra-bertolazzi politicos/plinio-teodoro
politicos/ratinho-junior politicos/raul-jungmann politicos/renan-filho politicos/renan-santos politicos/renata-abreu politicos/ricardo-salles
politicos/rick-azevedo politicos/roberto-jefferson politicos/rodrigo-ianhez politicos/rodrigo-maia politicos/rodrigo-manga politicos/rodrigo-valadares
politicos/romario politicos/rubinho-nunes politicos/rui-costa-pimenta politicos/samia-bomfim politicos/samuel-borges politicos/sara-winter
politicos/sergio-cabral-filho politicos/silas-malafaia politicos/silvia-waiapi politicos/silvio-almeida politicos/sonia-guajajara
politicos/tarso-genro politicos/thiago-asmar politicos/thiago-foltran politicos/thiago-scherer politicos/valdemar-costa-neto politicos/wilson-witzel
politicos/zamiliano-andrade politicos/ze-trovao
'''.split())

def mes_de(pagina):
    return 'dezembro de 2026' if pagina in DEZEMBRO else 'novembro de 2026'
