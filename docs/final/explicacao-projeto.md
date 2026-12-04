# O projeto contado do começo ao fim

Grupo 11, CIN0144. Esta página conta a história do trabalho inteiro, com analogias no lugar do
vocabulário técnico, e marca em destaque a parte da Pessoa 2, que é o kNN e a MLP. Todo número
aqui é o mesmo do relatório final.

## Capítulo 1. A pergunta de alguém que precisa decidir hoje

Imagine uma sala em Brasília, em 2019. Sobre a mesa, projetos de filme pedindo fomento
público. Quem decide não tem bola de cristal: o filme vai estrear daqui a dois ou três anos, e
tudo que existe agora é um papel com gênero, diretor, produtora, distribuidora e orçamento
pedido.

A nossa pergunta é se um modelo, vendo só esse papel, consegue separar os filmes que vão
encontrar plateia dos que não vão.

> É adivinhar se um restaurante vai lotar olhando o cardápio, o bairro e quem é o dono. Nada de
> olhar a fila na porta, porque a fila só aparece depois.

A matéria-prima são 2.626 longas lançados em sala entre 1995 e 2024, de dados abertos da
ANCINE. Tirando os que não têm público informado e os de 1995, que não têm ano anterior para
servir de régua, sobram **2.590 filmes**.

## Capítulo 2. O que o modelo tem direito de ver

Dezoito informações por filme, todas disponíveis antes da estreia: gênero, se é documentário ou
ficção, quem distribui, quem produz, quem dirige, se teve fomento e quantos contratos, o ano, e
o histórico de cada um desses nomes, ou seja, quantos filmes a distribuidora já lançou e como
foram.

E uma lista do que ficou proibido: número de salas, bilheteria da primeira semana, crítica,
boca a boca. Tudo isso é consequência do sucesso, não causa. Usar seria colar.

> Dois filmes podem ser idênticos no papel e terminar em lugares opostos. Nenhum modelo acerta
> esses dois. Não é defeito do modelo, é o teto da pergunta.

## Capítulo 3. O que conta como sucesso

Aqui veio a primeira surpresa. Público não é uma variável comportada: **1% dos filmes leva 36%
do público, e 10% levam 91%**. A metade de baixo some.

Isso derruba a ideia de usar um número fixo de ingressos. E derruba também a mediana global,
porque o mercado encolheu: 85,6% dos filmes dos anos 1990 estariam acima dela, contra 26,3% dos
anos 2020. O modelo aprenderia o calendário, não o filme.

A régua que adotamos é outra: um filme é sucesso quando o público dele passa do **percentil 75
dos filmes brasileiros do ano anterior**.

> A banca que julga é a turma do ano passado. Um filme de 2004 e um de 2022 são medidos cada um
> contra os seus contemporâneos, e o limiar já está publicado no dia da estreia.

Com essa régua, **25,3% são sucesso**. Três em cada quatro não são.

## Capítulo 4. Como medir sem se enganar

Treinar e testar nos mesmos filmes é estudar com o gabarito na mão: o resultado sai ótimo e não
significa nada. Então:

1. Embaralhamos os 2.590 filmes e cortamos em dez pacotes do mesmo tamanho, cada um com a mesma
   proporção de sucessos.
2. Treinamos com nove e testamos no décimo.
3. Repetimos dez vezes, trocando qual pacote fica de fora.

Cada filme é julgado uma vez, por um modelo que nunca o viu.

Só que todo modelo tem botões para regular, e escolher a posição dos botões olhando o teste é
voltar ao gabarito. Então a escolha dos botões acontece **dentro** do pacote de treino, com uma
segunda validação cruzada de cinco pacotes. Isso se chama validação cruzada aninhada: uma por
fora para medir, outra por dentro para escolher.

> Uma banca interna escolhe o candidato e só depois o apresenta ao avaliador externo. O
> avaliador nunca participou da escolha.

A mesma disciplina vale para o preparo dos dados: média, desvio e codificação de categorias são
calculados só no treino. Senão o teste vaza para dentro do treino sem ninguém notar.

## Capítulo 5. Os oito candidatos

Cada integrante do grupo ficou com um conjunto de modelos. Apresentando todos em uma frase e
uma imagem:

**Regressão logística** (Pessoa 1). Dá um peso a cada informação, soma e vira probabilidade.

> É uma ficha de pontos: distribuidora grande vale tanto, documentário desconta tanto. Dá para
> ler a ficha e entender a decisão.

**Naive Bayes** (Pessoa 1). Pergunta, para cada informação isolada, quão comum ela é entre
sucessos e entre fracassos, e multiplica tudo fingindo que as informações não se relacionam.

> Finge que distribuidora e gênero são independentes, o que é falso. Ainda assim funciona, e é
> o mais rápido dos oito.

**Árvore de decisão** (Pessoa 3). Uma sequência de perguntas de sim ou não até a resposta.

> O fluxograma do posto de saúde. Fácil de desenhar, fácil de explicar, e frágil: muda um pouco
> a base e a árvore sai outra.

**Floresta, bagging e boosting** (Pessoa 3). Três maneiras de juntar muitas árvores em vez de
confiar numa só.

> Bagging e floresta são um júri: muitos jurados independentes, voto médio. Boosting é o aluno
> refazendo a prova, concentrado justamente nas questões que errou.

**kNN e MLP** (Pessoa 2). Os dois do capítulo seguinte.

## Capítulo 6. A parte da Pessoa 2: kNN e MLP

Esta seção é a parte da Ana Raquel, e é a que ela defende na apresentação.

### O kNN, o modelo que não aprende, só lembra

O kNN não constrói teoria nenhuma. Ele guarda a base inteira e, diante de um filme novo,
procura os filmes mais parecidos e olha quantos deles deram certo.

> É perguntar aos vizinhos. A opinião é dos 41 mais próximos, e o filme novo recebe a média
> deles.

O 41 não foi escolhido no chute: a busca interna testou 208 combinações de número de vizinhos,
tipo de distância e peso, e o que mais apareceu nas dez buscas foi **k = 41, distância
euclidiana, pesos uniformes**.

E aqui está a parte mais bonita do kNN, que é também a lição que ele dá ao projeto inteiro:

> Para o kNN, "parecido" quer dizer "perto". E perto depende da régua. Se uma coluna é o ano,
> que vai de 1995 a 2024, e outra é um indicador de zero ou um, a distância entre dois filmes é
> decidida quase só pelo ano. As outras dezessete informações somem.

Por isso **padronizar as colunas vale 0,053 de área sob a curva para o kNN**, o maior ganho por
mérito próprio de todos os oito modelos. Ele mede distância, então a escala é a vida dele.

Resultado: **AUC de 0,8714**, sexto colocado, dentro do grupo que o teste estatístico não
separa dos primeiros. E um perfil de custo invertido: o kNN é o mais barato de treinar e o
**mais caro de consultar**, porque a conta só acontece na hora da pergunta.

> Ele adia o trabalho. É o aluno que não estuda durante o semestre e lê tudo na hora da prova.

### A MLP, a rede que pode inventar combinações

A MLP é a única dos oito que pode criar, sozinha, combinações que ninguém programou, do tipo
"documentário com fomento e distribuidora grande". Ela tem uma camada escondida de unidades que
recombinam as informações, e os pesos vão sendo ajustados aos poucos até o erro parar de cair.

> Ninguém escreve a regra. A rede tateia, erra, corrige, e no fim tem uma regra que funciona e
> que ninguém consegue ler.

A busca testou 25 configurações sorteadas de um espaço de 1.120, e a que mais apareceu foi
pequena: **uma camada de 16 unidades, regularização 10, taxa 0,001**. Com 2.331 filmes de
treino por pacote, rede grande só decora.

Resultado: **AUC de 0,8760**, quinto colocado, à frente do kNN e atrás da logística por três
décimos de milésimo, o que na prática é empate.

E aqui veio a surpresa que a Pessoa 2 precisa saber defender:

> A teoria diz que rede neural sofre com escala, igual ao kNN. A medição diz que **a MLP ganhou
> só 0,0020 com padronização**, praticamente nada, ficando junto dos modelos que são indiferentes
> a escala.

A explicação é que a regularização da MLP foi reajustada dentro de cada combinação testada. Ou
seja, quando os dados chegavam em escala ruim, a busca interna compensava escolhendo outra
regularização. A rede não é imune à escala: ela foi socorrida pelo protocolo.

Isso tem uma consequência honesta que está escrita no relatório: o pré-processamento da MLP foi
herdado de uma grade que tinha sido medida com o kNN, e **a herança não se confirmou onde mais
se esperava dela**.

### O que a Pessoa 2 leva de lição

Os dois modelos dela estão nas pontas opostas do mesmo eixo. O kNN é todo geometria e nenhuma
teoria, e por isso depende inteiramente de como o espaço foi construído. A MLP é toda teoria
ajustável, e por isso consegue se adaptar quando o espaço está ruim.

> Um depende da régua. O outro refaz a si mesmo quando a régua está torta.

E os dois, apesar disso, terminam separados por 0,005 de área sob a curva. Que é o tema do
próximo capítulo.

## Capítulo 7. O resultado, e por que ele não tem pódio

A maior área sob a curva é da floresta: **0,883**. A distância do primeiro ao oitavo colocado é
de **0,030**.

E aqui está o achado central do trabalho: essa distância de 0,030 é **menor que a variação do
próprio oitavo colocado só por trocar a partição**, que é 0,031.

> Oito corredores chegam separados por meio segundo, e o cronômetro tem erro de um segundo.
> Dizer quem venceu é falar do cronômetro, não dos corredores.

O teste de Friedman confirma que existe diferença em algum lugar, e o pós-teste de Nemenyi diz
onde: de 28 pares possíveis, só **sete** são separáveis, e todos os sete envolvem a árvore
sozinha ou o Naive Bayes. Os seis primeiros não se distinguem entre si, e o kNN e a MLP estão
nesses seis.

A resposta honesta não é um vencedor, são três grupos: conjuntos de árvores na frente,
logística, MLP e kNN colados neles, árvore sozinha e Naive Bayes atrás.

## Capítulo 8. A reviravolta: o preparo pesa mais que o modelo

Testamos, para cada modelo, dezesseis combinações de quatro decisões de preparo: padronizar ou
não, codificar categorias de um jeito ou de outro, balancear ou não, reduzir dimensão ou não.

Entre a melhor e a pior combinação a área sob a curva varia de **0,135 a 0,260**, conforme o
modelo. Entre o melhor e o pior dos oito modelos, varia 0,030.

> Preparar os dados pesa de quatro a nove vezes mais do que escolher o algoritmo. É discutir a
> marca do forno e esquecer de pré-aquecer.

E o preparo estraga muito mais do que melhora: a melhor combinação rende entre 0,004 e 0,056, e
a pior custa entre 0,118 e 0,250. O arranjo que destrói tudo não é uma técnica isolada, é uma
combinação: projetar em componentes principais **sem ter padronizado antes**. Nessa hora a
coluna de maior número manda sozinha e o filme desaparece.

## Capítulo 9. E se o futuro não parecer com o passado?

Os dez pacotes misturam anos, então um filme de 2015 pode ser previsto por um modelo que já viu
2019. Isso é otimista, porque na vida real só existe o passado.

Refizemos em ordem cronológica: treino até 2017, teste de 2018 em diante. Todos pioram, de
**0,056 a 0,087**, e o pódio troca: o boosting passa à frente da floresta.

> A ordem dos primeiros é instável. O fundo não se mexe: árvore sozinha e Naive Bayes continuam
> em último nas duas formas de medir.

## Capítulo 10. O que fica

Dá para prever, mas em parte. Com 10% de falsos positivos os conjuntos de árvores encontram
**71% dos sucessos**: serve para montar uma lista de prioridades, não para decidir sozinho.

Os oito se apoiam nas mesmas três informações: **quem distribui, o gênero, e o histórico da
distribuidora**. Os atributos de fomento quase somem diante disso.

E os oito erram no mesmo lugar. Documentário tem 5,6% de sucesso pela régua adotada, e nenhum
dos oito encontra mais de 10% dos documentários de sucesso, contra 64% a 84% na ficção. Uma
régua só para gêneros que não disputam o mesmo público.

> A conclusão do trabalho não é "o melhor modelo é X". É que, com dezoito informações de antes
> da estreia, o teto está nos dados e não no algoritmo, e que quem prepara os dados com cuidado
> ganha mais do que quem troca de modelo.
