# Apresentação da Pessoa 2: kNN e MLP

Ana Raquel, Grupo 11, CIN0144. Apresentação de dez minutos para três pessoas, então o bloco
desta parte tem cerca de **3 minutos e 20 segundos**. Este arquivo tem cinco coisas: os slides
como estão montados, a fala pronta, a explicação de por que a fala é assim, os dois modelos por
dentro com os conceitos que a professora vai cobrar, e a fonte de cada número que a fala diz.

A parte dela são **seis slides**, nas páginas 9 a 14 do Canva. Nenhum slide das outras duas
pessoas foi mexido.

O projeto inteiro contado em linguagem comum está em
[`docs/final/html/explicacao-projeto.html`](html/explicacao-projeto.html). O capítulo 6 de lá é
a parte dela, e é o complemento natural deste arquivo.

## Parte 1. Os seis slides

Seis slides, pouco mais de trinta segundos cada. Títulos curtos, um número grande nos dois
slides de resultado, e nenhum parágrafo. O que está em "tela" é o que aparece projetado; o
resto é fala.

### Slide 1, página 9. Abertura

**Tela:**

- Título: `kNN e MLP`
- `Dois jeitos opostos de decidir o mesmo filme`
- `kNN: não aprende, lembra`
- `MLP: não lembra, aprende`

**Figura:** nenhuma. Este slide é a abertura e precisa respirar.

### Slide 2, página 10. O kNN pergunta aos vizinhos

**Tela:**

- Título: `kNN: a opinião dos 41 vizinhos`
- Número grande: `+0,053`
- `Padronizar as colunas vale de AUC só para o kNN`
- `k = 41, distância euclidiana, peso uniforme`
- `Escolhido entre 208 combinações, dentro do treino`
- `Maior ganho com padronização entre os oito modelos`

**Figura:** `reports/figuras/final/fig-al-sensibilidade.png`, já colocada.

### Slide 3, página 11. A régua

**Tela:**

- Título: `Parecido quer dizer perto`
- `E perto depende da régua`
- `O kNN decide por distância, então a escala é a vida dele`
- `O ano vai de 1995 a 2024`
- `Um indicador vai de 0 a 1`
- `Sem padronizar, as outras dezessete informações somem`

**Figura:** nenhuma. O slide é a explicação do número do slide anterior.

### Slide 4, página 12. A MLP surpreende

**Tela:**

- Título: `MLP: a rede que se salva sozinha`
- Número grande: `+0,0020`
- `Padronizar também vale para a MLP: era para doer como no kNN`
- `Uma camada de 16 unidades, regularização 10`
- `25 configurações sorteadas de 1.120`
- `A busca interna compensou a escala ruim trocando a regularização`

**Figura:** nenhuma. O contraste entre o 0,053 do slide 2 e o 0,0020 deste é a imagem.

### Slide 5, página 13. Por que a MLP não doeu

**Tela:**

- Título: `Por que a MLP não doeu`
- `Socorrida pelo protocolo`
- `A regularização era reajustada dentro de cada combinação testada`
- `Em escala ruim, a busca interna escolheu outra regularização`
- `Os quatro modelos de árvore dão zero até a quarta casa, como a teoria manda`
- `A MLP não é imune à escala, e isso está como limitação no relatório`

**Figura:** nenhuma.

### Slide 6, página 14. Onde os dois terminaram

**Tela:**

- Título: `Os dois caem dentro do empate`
- `MLP: AUC 0,8760, 5ª posição`
- `kNN: AUC 0,8714, 6ª posição`
- `Floresta, 1ª colocada: AUC 0,8833`
- `Os seis primeiros não se separam pelo teste de Nemenyi`

**Figura:** `reports/figuras/final/fig-al-modelos.png`, já colocada. Falta ainda a figura do
Nemenyi, para a qual há um retângulo vazio reservado na metade inferior direita.

## Parte 2. A fala

Medido: 679 palavras com tudo, 4 minutos e 40 no ritmo normal de apresentação. Os quatro
parágrafos marcados com **[corte se apertar]** somam 118 palavras e saem sem quebrar o fio; sem
eles são 561 palavras, 3 minutos e 50. A sua fatia de dez minutos divididos por três é 3 e 20,
então, se a professora for rígida com o relógio, corte também o parágrafo das 16 unidades no
slide 4 e fale só a frase do freio. As marcações de tempo são para ensaiar, não para ler.

O fio é este: dois personagens opostos, uma armadilha que aparece no primeiro, a mesma
armadilha que não aparece no segundo, e a explicação de por que não apareceu.

### Slide 1, até 0:35

"Os meus dois modelos resolvem o mesmo problema de maneiras opostas, e por isso eu apresento os
dois juntos.

O kNN não aprende nada. Ele guarda a base inteira e, diante de um filme novo, procura os mais
parecidos e olha quantos deram certo. É perguntar aos vizinhos.

A MLP faz o contrário. Não guarda filme nenhum: ajusta pesos até achar uma regra e joga os
dados fora. É a única dos oito que pode inventar uma combinação que ninguém programou.

Um lembra e não aprende. O outro aprende e não lembra."

### Slide 2, até 1:10

"Começo pelo kNN, o mais simples dos oito e o que mais me ensinou.

Ele pergunta a 41 vizinhos. Mede a distância até cada filme do treino, pega os 41 mais
próximos e devolve a proporção de sucessos entre eles. É literalmente isso.

**[corte se apertar]** O 41 não foi chute: a busca testou 208 combinações dentro do pacote de
treino, nunca olhando o teste.

E ele é o modelo que mais ganha com uma decisão de preparo: padronizar as colunas vale
cinquenta e três milésimos de AUC para o kNN, mais do que para qualquer outro dos oito."

### Slide 3, até 1:50

"E por que justo ele.

Para o kNN, parecido quer dizer perto, e perto depende da régua. Se uma coluna é o ano, a
diferença entre dois filmes chega a 29; se a coluna ao lado é zero ou um, ela chega a 1. A
distância eleva as duas ao quadrado: 841 contra 1. O ano decide quase sozinho quem é vizinho de
quem, e as outras dezessete informações somem.

Padronizar é pôr todas as colunas na mesma escala. Ele só sabe medir distância, então quem
escolhe a régua está escolhendo o resultado."

### Slide 4, até 2:35

"Da MLP eu esperava o mesmo, e não foi o que aconteceu.

A configuração que venceu é a mais contida que testamos: 16 unidades na camada escondida, e
regularização 10. As 16 unidades são dezesseis continhas, cada uma pesando os dezoito atributos
de um jeito diferente, e a resposta é a combinação delas. A regularização 10 é alta e pune peso
grande: é o freio.

**[corte se apertar]** Pequena e freada ganhou porque, com dois mil e trezentos filmes de
treino, rede grande e solta tem mais liberdade do que evidência: acerta os filmes que viu,
inclusive o que neles é acaso, e erra nos que não viu.

A teoria diz que rede neural sofre com escala, igual ao kNN. A nossa medição diz dois
milésimos. Cinquenta e três de um lado, dois do outro."

### Slide 5, até 3:25

"A resposta não é que a teoria está errada. É que a MLP pôde se defender e o kNN não.

Quando a gente desliga a padronização, a MLP não continua a mesma rede num mundo ruim: a busca
interna roda de novo e escolhe outra regularização, que serve para colunas de tamanhos
diferentes. O que eu medi não foi o estrago, foi o estrago já remendado.

O kNN não tem esse remendo. Os botões dele são o k, o peso e a métrica, e nenhum reequilibra
coluna. Ele fica com a régua torta, e o dano aparece inteiro.

**[corte se apertar]** E dá para confiar na medição: os quatro modelos de árvore dão exatamente
zero, que é o número que a teoria manda sair."

### Slide 6, até 3:55

"E onde os dois terminaram.

A MLP ficou em quinto, com 0,8760 de AUC, e o kNN em sexto, com 0,8714. A floresta, primeira
colocada, tem 0,8833.

Oito modelos dão 28 pares possíveis. O pós-teste de Nemenyi só consegue afirmar diferença em 7
desses 28, e todos os sete envolvem a árvore ou o Naive Bayes. Entre os seis primeiros ele não
afirma nada, e os meus dois estão nesse grupo.

**[corte se apertar]** O tamanho da coisa é esse: do primeiro ao oitavo vão 0,0299 de AUC, e o
oitavo varia 0,0306 só de trocar a partição.

Então a conclusão não é que os meus modelos perderam. É que, nesta base, a escolha entre eles e
as árvores não é decidida pelos dados. Quem decide é o pré-processamento, e é isso que vem a
seguir."

## Parte 3. Por que a fala é assim

A explicação de cada decisão, para ela poder improvisar se o tempo apertar ou se a professora
cortar.

**A abertura usa oposição, não definição.** "Um lembra e não aprende, o outro aprende e não
lembra" prende em dez segundos e já organiza o resto da fala. Começar por "kNN é um algoritmo
baseado em instância" faz a plateia desligar antes do primeiro número.

**O número vem antes da explicação, nos dois pares.** Os slides 2 e 3 são o kNN, e os slides 4
e 5 são a MLP, sempre no mesmo desenho: primeiro o número medido, depois o porquê. Quem só
olhar a tela leva os dois números; quem acompanhar a fala leva a razão de cada um.

**A régua do kNN é a parte que mais rende, e por isso ganhou slide próprio.** A frase "parecido
quer dizer perto, e perto depende da régua" explica em uma linha por que a padronização é o
fator dominante do trabalho inteiro. É a ponte da parte dela para a conclusão geral do grupo.

**O resultado da MLP é apresentado como surpresa, não como erro.** Dizer "eu esperava a mesma
coisa, e não foi o que aconteceu" e depois dar a explicação mostra que o grupo entendeu o
próprio resultado. Esconder isso seria pior: é exatamente o tipo de número que uma banca
pergunta. O slide 5 existe para que a explicação fique projetada, e não só falada.

**O fecho entrega a bola para a pessoa seguinte.** Terminar em "quem decide é o
pré-processamento, e é isso que vem a seguir" costura a apresentação e evita o silêncio
constrangido de troca de orador.

**Os números falados por extenso.** "Cinquenta e três milésimos" é mais fácil de ouvir que
"zero vírgula zero cinquenta e três". O número exato fica na tela.

## Parte 4. Os dois modelos por dentro

Esta parte não é para falar. É para ela saber do que está falando, e para responder se
perguntarem. O mesmo conteúdo, mais curto e dentro da história do projeto, está no capítulo 6
de [`explicacao-projeto.html`](html/explicacao-projeto.html). A versão com as fórmulas e as
tabelas está na Seção II do relatório, em
[`conceitos-knn-mlp-preprocessamento.html`](html/conceitos-knn-mlp-preprocessamento.html).

### O vocabulário que a professora usa

Seis palavras que aparecem em qualquer pergunta dela, e que convém usar com precisão.

**Parâmetro e hiperparâmetro.** Parâmetro é o que o algoritmo aprende sozinho, olhando os
dados: os pesos da MLP. Hiperparâmetro é o que a gente escolhe antes, e que o algoritmo não
aprende: o k do kNN, o número de unidades e a regularização da MLP. A busca interna é a
máquina que escolhe hiperparâmetro; o treino é a máquina que ajusta parâmetro.

**Viés e variância.** São os dois jeitos de errar. Viés é errar por rigidez: o modelo é simples
demais para o padrão que existe, e erra igual em qualquer amostra. Variância é errar por
inconstância: o modelo é flexível demais, se molda à amostra que viu, e muda de opinião quando
a amostra muda. Quase todo hiperparâmetro deste trabalho é um botão entre os dois. k pequeno é
variância alta, k grande é viés alto. Regularização baixa é variância alta, regularização alta
é viés alto. A busca interna está procurando o meio.

**Generalização.** Ir bem em dado que não foi usado para construir o modelo. É a única coisa
que a AUC dos dez pacotes tenta medir, e é por isso que o pacote de teste nunca pode participar
de nenhuma escolha.

**Aprendizado preguiçoso e aprendizado ansioso.** O kNN é preguiçoso: não faz nada até alguém
perguntar. A MLP é ansiosa: faz todo o trabalho antes, e depois responde rápido. Os dois nomes
existem na literatura e descrevem exatamente a oposição da abertura da fala.

**Fronteira de decisão.** A linha imaginária no espaço dos atributos que separa o que o modelo
chama de sucesso do que ele chama de fracasso. A logística só consegue desenhar uma reta. O
kNN desenha uma fronteira irregular, que acompanha o formato dos dados. A MLP desenha uma
fronteira curva, cuja curvatura depende de quantas unidades ela tem e de quanto freio foi posto.

### A régua de nota do trabalho: por que AUC e não acerto

Dos 2.590 filmes, 25,3% são sucesso. Um modelo que dissesse "fracasso" para todo filme
acertaria 74,7% e não serviria para nada. Por isso a nota não é acerto.

A nota é a **área sob a curva ROC**. A curva se constrói assim: o modelo devolve uma nota
contínua para cada filme, de 0 a 1. Escolhendo um corte, tudo acima vira sucesso previsto e
tudo abaixo vira fracasso previsto, e dessa escolha saem dois números, a fração de sucessos
reais que o modelo pegou e a fração de fracassos reais que ele chamou de sucesso por engano.
Varrendo o corte de 1 até 0, cada valor dá um par desses, e o conjunto dos pares é a curva. A
área debaixo dela é a AUC.

Em linguagem direta, e é assim que convém responder: sorteie um filme que deu certo e um que
não deu; a AUC é a chance de o modelo ter dado nota maior ao que deu certo. Meio é moeda jogada
para o alto, um é perfeito. Os nossos ficam perto de 0,88, ou seja, em quase nove de cada dez
pares o modelo põe o filme certo na frente.

> A AUC não pergunta "quantos você acertou". Pergunta "você sabe ordenar".

Duas consequências que valem ter na ponta da língua. A primeira: a AUC não depende do corte,
então ela não é afetada por o alvo ter 25,3% de positivos. A segunda, e é a que explica um
resultado incômodo do trabalho: um modelo pode ter AUC alta e ainda assim achar pouco sucesso
no corte de 0,5, porque ordenar bem não garante que o corte esteja no lugar certo. É
exatamente o que acontece com os meus dois modelos na validação temporal.

Isso importa para a parte dela porque ordenar é exatamente o que um kNN e uma MLP fazem bem: os
dois devolvem uma nota contínua, não um carimbo de sim ou não.

### O kNN por dentro

**O que ele faz.** Não constrói teoria nenhuma. Guarda os 2.331 filmes de treino de cada pacote
e, diante de um filme novo, mede a distância dele para todos, pega os 41 mais próximos e
devolve a proporção de sucessos entre esses 41. Se 12 dos 41 vizinhos deram certo, a nota é
12 dividido por 41, ou 0,29. Não há mais nada acontecendo.

> É mudar para uma rua e perguntar aos 41 vizinhos mais próximos como é morar ali. Você não
> estuda a cidade. Pergunta a quem já está lá.

**Distância euclidiana.** É a distância em linha reta, a mesma do teorema de Pitágoras, só que
em dezoito dimensões em vez de duas. Para cada atributo, a diferença entre os dois filmes é
elevada ao quadrado; soma tudo e tira a raiz. A grade testou também a distância de Manhattan,
que soma os módulos das diferenças em vez dos quadrados e por isso pesa menos as diferenças
grandes. A euclidiana venceu.

**Peso uniforme.** Os 41 vizinhos valem o mesmo. A alternativa testada era peso pela distância,
em que o vizinho mais próximo pesa mais. A busca escolheu uniforme, e há uma razão plausível:
com 41 vizinhos num espaço de dezoito dimensões, as distâncias dentro da vizinhança são
parecidas entre si, então pesar por elas muda pouco a média e acrescenta variância.

**Por que 41 e não 3.** É o botão de viés e variância do kNN. Com k igual a 1, a resposta é o
rótulo do filme mais parecido, e um único filme esquisito ao lado decide tudo: variância máxima.
Com k igual ao tamanho da base, a resposta é sempre a taxa média de sucesso do país inteiro:
viés máximo, e o modelo deixa de distinguir filme de filme. Entre os dois extremos existe um
ponto em que o bairro ainda é bairro mas já não é barulho, e aqui ele ficou em 41. Há uma regra
de bolso antiga que sugere k perto da raiz do número de exemplos; a raiz de 2.331 é cerca de
48, e o nosso 41 caiu perto disso sem que ninguém tenha usado a regra: quem escolheu foi a
busca interna, dez vezes.

**Por que o k só é ímpar.** Em problema de duas classes, k par pode dar empate, metade dos
vizinhos de cada lado, e aí o desempate vira regra arbitrária de implementação. Com k ímpar
isso não acontece.

**O custo dele é invertido.** Treinar um kNN é só guardar a tabela, e isso é instantâneo.
Responder é que é caro, porque a conta de distância acontece na hora da pergunta, contra a base
inteira. Cada pergunta custa, grosso modo, o número de filmes guardados vezes o número de
colunas.

> É o aluno que não estuda no semestre e lê tudo na hora da prova. Barato o ano todo, caro no
> dia.

Isso aparece no número: dos oito modelos, o kNN é o que tem a menor fração do tempo gasta
ajustando, 59%, e a maior fração gasta respondendo. A MLP é o oposto, com 97% no ajuste.

**A maldição da dimensionalidade.** É a objeção clássica contra o kNN e convém saber respondê-la.
Quanto mais colunas, mais o espaço se esvazia, e as distâncias entre pontos quaisquer vão
ficando todas parecidas; num espaço muito alto, "o mais próximo" deixa de significar alguma
coisa. Dezoito colunas é moderado, e a prova de que não quebrou é que o kNN ficou dentro do
grupo dos seis primeiros. Mas é parte do motivo de a projeção em componentes principais não ter
ajudado: ela reduz dimensão, que seria o remédio, e ao mesmo tempo joga fora sinal, que é o
custo. Aqui o custo foi maior.

**O que distância quer dizer numa coluna categórica.** Distribuidora e gênero não são números.
Eles entram por codificação por alvo: cada categoria vira a taxa de sucesso histórica dela,
calculada só com dado de treino e por validação cruzada interna, para a categoria não carregar
o próprio rótulo. Então, para o kNN, dois filmes de distribuidoras diferentes ficam perto se as
duas distribuidoras têm taxa de sucesso parecida. É uma propriedade elegante e também uma
limitação: distribuidoras muito diferentes entre si, com a mesma taxa, viram vizinhas.

**E a armadilha, que é a lição do trabalho inteiro.** O kNN só enxerga distância. Se o ano vai
de 1995 a 2024, a diferença entre dois filmes nessa coluna pode chegar a 29. Se "recebeu
fomento" é zero ou um, a diferença máxima é 1. Elevando ao quadrado, 29 ao quadrado é 841 e 1
ao quadrado é 1. O ano decide quase sozinho quem é vizinho de quem, e as outras dezessete
informações somem dentro da raiz.

Padronizar é pôr todas as colunas na mesma escala: de cada valor subtrai-se a média da coluna e
divide-se pelo desvio-padrão dela, de modo que toda coluna fica com média zero e desvio um e
nenhuma manda mais que a outra só por causa da unidade em que foi escrita. Isso vale 0,053
de AUC para o kNN, o maior ganho de padronização sozinha entre os oito modelos. Sem projeção
em componentes principais, a logística ganha 0,048 e os outros seis ficam perto de zero.

### A MLP por dentro

**O que é.** Perceptron de múltiplas camadas. Os dezoito atributos entram, passam por uma
camada escondida de 16 unidades, e saem como uma nota. Cada unidade da camada escondida faz uma
conta de duas etapas: primeiro multiplica cada atributo por um peso próprio, soma tudo e
acrescenta um deslocamento; depois passa esse resultado por uma função que dobra a reta,
tipicamente zerando o que for negativo e deixando passar o que for positivo. É essa dobra que
permite à rede representar o que uma reta não representa. Sem ela, dezesseis somas ponderadas
em sequência continuariam sendo uma soma ponderada só, e a rede inteira desabaria numa
regressão linear.

> Cada unidade escondida é uma pergunta que a rede inventou sozinha, do tipo "é documentário
> com fomento e distribuidora grande?". Ninguém escreveu essa pergunta. Ela apareceu porque
> ajudava a errar menos.

É isso que a torna a única dos oito capaz de criar combinações que ninguém programou. A
logística só soma os atributos com pesos e não combina nada; as árvores combinam, mas por
cortes sucessivos numa coluna de cada vez.

**Quantos pesos são, em números.** Com dezoito colunas entrando e 16 unidades escondidas, são
18 vezes 16, ou 288 pesos de entrada, mais 16 deslocamentos, mais 16 pesos da camada escondida
para a saída, mais o deslocamento da saída: 321 valores a ajustar. Contra 2.331 filmes de
treino, dá cerca de sete filmes por valor ajustado. Essa conta é aritmética da arquitetura, não
um número do relatório, mas é a maneira mais rápida de mostrar por que a rede escolhida é
pequena e por que uma rede grande aqui seria temerária.

**O teorema que está por trás.** Existe um resultado clássico dizendo que uma rede com uma
única camada escondida, se tiver unidades suficientes, consegue aproximar praticamente qualquer
função contínua. Ele é a razão de uma camada bastar. Mas ele fala sobre o que a rede *pode*
representar, não sobre o que ela *vai* aprender com 2.331 exemplos, e essa distinção é a
diferença entre capacidade e generalização.

**Como ela aprende.** Começa com pesos aleatórios e calcula a nota de cada filme de treino.
Compara com o rótulo verdadeiro através de uma função de erro, que aqui pune confiança errada
mais do que dúvida. Depois descobre, para cada peso, em que direção mexê-lo diminui o erro, e
empurra todos um pouco nessa direção. Repete até o erro parar de cair. O cálculo de todas essas
direções de uma vez, da saída para a entrada, é o que se chama retropropagação; o passo de
empurrar é a descida de gradiente. O tamanho desse empurrão é a taxa de aprendizado, que ficou
em 0,001: passo pequeno, caminhada mais lenta e menos saltitante.

> É afinar uma mesa de som com dezenas de botões, no escuro, mexendo um pouquinho em cada um e
> ouvindo se melhorou.

**Regularização, que é o freio.** O parâmetro de regularização penaliza peso grande: ao erro
que ela tenta diminuir soma-se um termo proporcional ao tamanho dos pesos, de modo que a rede
só aceita um peso grande se ele pagar por si em acerto. Peso grande é a rede se agarrando a um
detalhe de um filme específico, e é assim que ela decora em vez de aprender. O valor escolhido,
10, é alto: o freio está puxado. E há uma leitura geométrica que vale a pena saber: com pesos
pequenos, a entrada de cada unidade fica perto de zero, onde a dobra quase não dobra, e a rede
se comporta quase como um modelo linear. Isso explica outro resultado nosso, o de a importância
por permutação da MLP concordar 0,95 com os coeficientes da logística.

**Por que uma camada de 16 unidades e não uma rede grande.** Cada pacote de treino tem 2.331
filmes e 18 atributos. Rede grande tem mais pesos do que exemplos para ajustá-los, e o que ela
faz é guardar os exemplos: vai muito bem no treino e mal no que nunca viu. Pequena e com o
freio puxado foi o que a busca escolheu, dez vezes seguidas.

**Por que busca aleatória e não a grade inteira.** No kNN, cada ponto da grade custa quase
nada, então os 208 cabem. Na MLP, cada ponto é um treino iterativo, e os quatro eixos com as
duas opções de balanceamento dão 1.120 pontos. Rodar 1.120 treinos dentro de cada pacote de uma
validação aninhada não cabe no orçamento da entrega. Foram 25 sorteios.

E a justificativa não é só custo: quando poucos eixos decidem o resultado, sortear cobre melhor
a faixa de cada eixo do que uma grade do mesmo tamanho, porque a grade repete valores nos eixos
que não importam. Com 25 sorteios, a chance de nenhum deles cair entre os 5% melhores pontos do
espaço é pequena, e esse é o argumento padrão a favor do sorteio.

**A surpresa.** Pela teoria, rede neural sofre com escala pelo mesmo motivo que o kNN: atributo
com números grandes domina a soma de cada unidade, e o gradiente dele fica desproporcional, o
que faz a descida ziguezaguear. A medição deu 0,0020, praticamente nada.

A explicação é que a regularização era reajustada dentro de cada célula da ablação. Chegando os
dados em escala ruim, a busca interna escolhia outro valor e recolocava o resultado no lugar. A
rede não é imune à escala; ela foi socorrida pelo protocolo. Está no relatório como limitação.
E o kNN não tinha como ser socorrido assim: os hiperparâmetros dele são k, peso e métrica, e
nenhum dos três reequilibra coluna.

E dá para confiar na conta porque ela acerta onde é possível conferir: os quatro modelos
baseados em árvore dão exatamente zero até a quarta casa, que é o que a teoria manda sair, já
que um corte por limiar não muda quando a coluna muda de escala.

### As quatro técnicas de preparo, e o que cada uma faz

São os quatro eixos da ablação, e convém saber o que são antes de dizer quanto cada uma vale.

**Padronização.** Subtrai a média e divide pelo desvio, coluna a coluna. Não muda a forma da
distribuição, só a unidade. Importa para quem mede distância ou soma com pesos, e não importa
para quem corta por limiar.

**Codificação por alvo.** Troca cada categoria pela taxa de sucesso histórica dela. Resolve o
problema de distribuidora ter 455 categorias, das quais 278 aparecem em um filme só, número que
inviabiliza uma coluna por categoria. O risco é vazamento: se a taxa de uma categoria for
calculada incluindo o próprio filme, o rótulo entra disfarçado de atributo. Por isso ela é
calculada por validação cruzada dentro do treino.

**Balanceamento.** Reamostrar para igualar as classes, criando exemplos da classe menor ou
descartando da maior. Com 25,3% de positivos não havia desequilíbrio grave a corrigir, e a
medição confirma: efeitos entre menos 0,0174 e mais 0,0011, nenhum ganho.

**Projeção em componentes principais.** Troca as colunas originais por combinações delas,
escolhidas para concentrar o máximo de variação nas primeiras. Serve para reduzir dimensão. O
preço é que as colunas novas não têm significado, e aqui o preço foi alto: custa de 0,0584 a
0,1156 de AUC em todos os oito modelos. E há a interação que o trabalho faz questão de mostrar:
sobre matriz não padronizada o custo vai de 0,112 a 0,244, porque a componente principal
maximiza variância e, sem padronização, a variância é dominada pela coluna de maior escala
bruta, então a primeira componente vira quase essa coluna sozinha.

### Como a medição foi feita

**Validação cruzada aninhada.** A base é dividida em dez pacotes. Nove treinam, um testa, e isso
roda dez vezes, com um pacote diferente de teste a cada vez. Dentro dos nove de treino, outra
divisão em cinco, só para escolher o hiperparâmetro. O pacote de teste nunca participa da
escolha.

> É uma banca interna que escolhe o candidato sem nunca ver a prova da banca externa. Se o
> mesmo dado escolhesse e avaliasse, a nota seria a de um modelo que já viu a prova.

**Estratificada.** Cada um dos dez pacotes preserva a proporção de 25,3% de sucessos. Sem isso,
um pacote poderia sair com positivos demais ou de menos e a comparação entre modelos ficaria
contaminada pela sorte da divisão.

**O que a ablação fatorial é.** Quatro técnicas, cada uma ligada ou desligada, dá dezesseis
combinações. Rodamos as dezesseis para cada um dos oito modelos. O efeito principal de uma
técnica é a diferença entre a média das oito células em que ela está ligada e a média das oito
em que está desligada. A interação entre duas técnicas é quanto o efeito de uma muda conforme a
outra esteja ligada ou não. Foi medindo assim que apareceu a interação entre escala e projeção,
maior que qualquer efeito principal nos oito modelos.

**O teste de Friedman.** Em cada um dos dez pacotes, os oito modelos são ordenados do melhor
para o pior, e cada um ganha uma posição de 1 a 8. Friedman pergunta se as posições médias dos
oito são compatíveis com a hipótese de que todos têm o mesmo desempenho e as diferenças são
sorteio. Deu estatística 36,03 e p igual a 7,1 vezes 10 elevado a menos 6: não são.

**O pós-teste de Nemenyi.** Friedman diz que existe diferença em algum lugar, mas não diz entre
quem. Nemenyi compara os pares. Oito modelos formam 28 pares, e ele declara diferença no par
cuja distância entre posições médias passa de um valor chamado distância crítica, que depende
de quantos modelos e de quantos pacotes existem. Aqui ela vale 3,320 posições. Sete pares
passam, e os sete envolvem a árvore ou o Naive Bayes. Os seis primeiros não se separam entre
si: nenhuma dupla deles tem três posições e meia de distância média.

**Por que o p é otimista, e por que dizemos isso.** Friedman supõe que as dez medidas de cada
modelo são independentes. Não são: dois conjuntos de treino de uma validação de dez pacotes
compartilham cerca de 89% dos filmes. Medidas correlacionadas fazem o teste rejeitar mais do
que deveria, então o p verdadeiro é maior que o reportado. Isso reforça a nossa conclusão, que
é de empate, em vez de enfraquecê-la, e é por isso que está escrito no relatório em vez de
escondido.


### O que ela pode perguntar, e a resposta de cada uma

Tudo o que está aqui sai do relatório e dos arquivos que a execução oficial grava. Nenhum
número foi estimado. As perguntas estão agrupadas por tema; as dos dois últimos grupos são as
da minha parte e são as mais prováveis de virem para mim.

#### Base, alvo e amostra

**"Quantos filmes e de onde?"** 2.626 filmes da ANCINE, de 1995 a 2024, com 35 colunas na forma
bruta. Ficam 2.590 com alvo definido: 22 saem por não ter público registrado e 14 por serem de
1995, o primeiro ano, que não tem ano anterior para calcular o limiar. Dos 35 campos, 18 viram
atributos: 12 numéricos, 4 nominais e 2 ordinais.

**"Como vocês definiram sucesso?"** Um filme é sucesso se o público dele passa do percentil 75
do público dos filmes brasileiros do ano anterior. O limiar é móvel, um por ano.

**"Por que não usar a mediana global?"** Porque o mercado mudou demais. Com mediana global,
85,6% dos filmes dos anos 1990 seriam sucesso e só 26,3% dos anos 2020. O alvo mediria década,
não filme. Com o limiar móvel a proporção de positivos fica entre 23,0% e 29,1% por década.

**"Então o alvo está equilibrado?"** Por década sim, por ano não. O ano mais baixo é 2020 com
10,2% e o mais alto é 2021 com 34,9%. A pandemia derrubou o público de 2020 e o limiar daquele
ano veio de 2019, que foi normal.

**"A base é desbalanceada?"** 25,3% de positivos. É desbalanceio moderado, nada próximo de
fraude ou doença rara. Testamos reamostragem mesmo assim e ela não ajudou em nenhum modelo.

**"Como é a distribuição do público?"** Mediana 2.806 e média 148.399, assimetria 10,0 e curtose
135,2. O 1% de cima concentra 36% do público total e a metade de baixo concentra 0,28%. É por
isso que o problema é de classificação e não de regressão: prever o número exato numa cauda
dessas não produz nada usável.

**"Por que o percentil 75 e não outro?"** É convenção, e dizemos isso na seção de limitações.
Tem apoio empírico: uma mistura de duas gaussianas ajustada ao logaritmo do público separa os
dois grupos no percentil 68,7, perto do 75. Mas é escolha nossa, e um corte diferente poderia
mudar as ordens.

**"Faltava muito dado?"** Fora dos históricos, 0,46%. Nos históricos a falta é alta e é
estrutural: 67,9% em histórico de direção, 59,6% em produtora e 20,8% em distribuidora. Mais de
99,8% dessas faltas são estreias, gente que não tinha filme anterior. Não é dado perdido, é
dado que não existe.

**"E a cardinalidade das categorias?"** Distribuidora tem 455 categorias e 278 delas aparecem em
um único filme. Direção tem 1.738. É por isso que usamos codificação por alvo com validação
cruzada interna em vez de uma coluna por categoria.

#### Protocolo, vazamento e reprodutibilidade

**"Como foi a validação?"** Validação cruzada aninhada: 10 partições externas estratificadas
para medir e 5 internas para escolher hiperparâmetro, critério AUC, semente 42. Cada partição
de treino tem 2.331 filmes.

**"Por que aninhada e não uma validação só?"** Porque escolher hiperparâmetro olhando o mesmo
conjunto em que você depois reporta o resultado é contaminar a medida. A banca interna escolhe,
a externa mede, e a externa nunca foi vista durante a escolha.

**"Onde poderia ter vazamento?"** Em três lugares, e os três estão fechados. Padronização,
imputação e codificação por alvo ficam todas dentro do pipeline, então são ajustadas só no
treino de cada partição. A codificação por alvo em específico usa validação cruzada interna,
senão cada categoria carregaria o próprio rótulo. E a reamostragem, quando entra, entra pelo
`imbalanced-learn`, que a aplica só no treino.

**"Os históricos não vazam o futuro?"** Não. Histórico de distribuidora, produtora e direção é
calculado só com filmes anteriores ao filme em questão. São atributos conhecíveis antes da
estreia, que é a restrição do trabalho inteiro.

**"Dá para reproduzir?"** O ambiente está registrado: Linux x86-64, Python 3.12.16,
scikit-learn 1.9.1, NumPy 2.5.5, pandas 3.1.2, imbalanced-learn 0.14.2, semente 42. Duas
execuções oficiais, 80 avaliações externas cada. Registramos também uma diferença honesta: o
kNN com k igual a 7 da entrega anterior deu 0,8373897574 no Windows e 0,8374368605 aqui. A
diferença de ambiente é hipótese, não causa confirmada.

**"Por que AUC como critério?"** Porque ela não depende do corte. Acurácia num problema com
25,3% de positivos premia quem chuta tudo negativo. A AUC mede se o modelo ordena os filmes
certo, que é o que interessa para quem vai escolher onde pôr dinheiro.

#### Resultados e teste estatístico

**"Qual foi o melhor modelo?"** Pela média, a floresta, com 0,8833. Mas a resposta honesta é
que não há um melhor: do primeiro ao oitavo há 0,0299 de AUC, e o desvio do oitavo entre
partições é 0,0306. A diferença entre os modelos é menor que a variação de um mesmo modelo
entre partições.

**"O teste de Friedman deu o quê?"** Estatística 36,03 com 7 graus de liberdade e p igual a
7,1 vezes 10 elevado a menos 6. Então há diferença em algum lugar entre os oito.

**"E o Nemenyi?"** Distância crítica 3,320 para 8 modelos e 10 partições. Ele separa 7 dos 28
pares, e todos os 7 envolvem árvore ou Naive Bayes. Os seis do topo não se separam entre si.

**"Friedman rejeitou mas Nemenyi quase não separa. Isso não é contradição?"** Não. Friedman
pergunta se existe alguma diferença no conjunto e Nemenyi pergunta quais pares resistem a
correção por comparações múltiplas. O primeiro é mais sensível que o segundo por construção.
A leitura conjunta é: há diferença, e ela está entre os dois do fim e o resto.

**"Boosting tem a melhor ordem média e floresta a melhor AUC média. Qual vale?"** Os dois
medem coisas diferentes. Ordem média 2,7 do boosting contra 2,8 da floresta; AUC média difere
em 0,0006. O boosting é um pouco mais consistente partição a partição e a floresta tem média
um fio mais alta. Nenhum dos dois é uma vitória.

**"Por que o bagging tem a melhor acurácia e não é o melhor em AUC?"** Acurácia 0,8510, a maior
de todas, e terceiro lugar em AUC. São perguntas diferentes: acurácia depende do corte de 0,5 e
AUC não. Um modelo pode acertar mais no corte e ordenar pior.

**"O Naive Bayes é o pior?"** É o último em AUC e em precisão, e o primeiro em revocação, com
0,7264. Ele erra para o lado de dizer sucesso. Se o custo de perder um sucesso for alto, ele
deixa de ser o pior.

**"O p do Friedman é confiável?"** Não inteiramente, e dizemos isso. Dois conjuntos de treino
de uma validação de 10 partições compartilham cerca de 89% dos filmes, então as medidas não
são independentes e o teste rejeita mais do que deveria. O p verdadeiro é maior que o
reportado, o que reforça a conclusão de empate em vez de enfraquecê-la.

#### Pré-processamento e ablação

**"O que é a ablação de vocês?"** Um fatorial 2 elevado a 4: quatro técnicas ligadas e
desligadas em todas as combinações, escala, codificação, balanceamento e seleção por
componentes principais. 16 células por modelo, oito modelos.

**"Por que fatorial e não tirar uma técnica de cada vez?"** Porque as técnicas interagem. A
interação entre escala e projeção em componentes principais é maior que qualquer efeito
principal nos oito modelos. Medir uma por vez teria reportado a média de dois contextos opostos
em oito casos de oito.

**"Qual técnica mais pesa?"** A escala, e varia muito por modelo: 0,1513 na logística, 0,1087
no kNN, 0,1010 na MLP, e só 0,0505 na floresta. Os modelos de distância e de gradiente sentem,
as árvores não.

**"E a projeção em componentes principais?"** Ela custa em todos: de menos 0,0584 a menos
0,1156 de AUC. Reduzir dimensão aqui joga fora sinal. Mas o custo some quando a matriz está
padronizada: sobre matriz não padronizada custa de 0,112 a 0,244, sobre padronizada custa quase
nada, e em dois modelos o sinal até inverte.

**"Por que isso acontece?"** É geométrico. A componente principal maximiza variância, e sem
padronização a variância é dominada pela coluna de maior escala bruta. A primeira componente
vira quase essa coluna sozinha. É um argumento que vale para qualquer modelo, e por isso não há
exceção nos oito.

**"O balanceamento não ajudou mesmo?"** Efeitos entre menos 0,0174 e mais 0,0011. Nenhum ganho
em nenhum modelo. Com 25,3% de positivos não havia o que corrigir.

**"Nem todos os modelos reajustam hiperparâmetro na ablação?"** Cinco dos oito reajustam, numa
grade reduzida dentro de cada célula. Três entram congelados por custo: bagging, boosting e
floresta. Para esses três o efeito medido é limite inferior, porque parte do que a técnica
tiraria poderia ser recuperada por reajuste.

#### Robustez temporal e troca de alvo

**"Vocês testaram num cenário real, com o futuro separado?"** Sim. Treino até 2017, teste de
2018 em diante. Todos os oito caem: as 10 partições superestimam a AUC em 0,056 a 0,087.

**"Isso não invalida os resultados principais?"** Não invalida, dimensiona. O otimismo é
conhecido e está reportado. E a ordem sobrevive em parte: árvore e Naive Bayes, os dois
excluídos do empate, continuam últimos e ficam quase quatro pontos abaixo do sexto. A
correlação de Spearman entre as duas ordens é 0,71, com p igual a 0,047.

**"Quem ganha no teste temporal?"** O boosting, com 0,824. Mas seis modelos cabem em 0,013 de
AUC, num único conjunto de teste e sem desvio para dizer se a diferença é real. O kNN fica em
0,815 e a MLP em 0,816.

**"A revocação temporal não é preocupante?"** É, e é o resultado mais desconfortável do
trabalho. No corte de 0,5 a MLP encontra 31,8% dos sucessos de 2018 em diante e o kNN 35,8%. A
AUC cai pouco e a revocação cai muito, o que diz que a ordenação sobrevive mas o corte de 0,5
não. Em uso real o corte teria de ser recalibrado.

**"Por que o teste temporal é mais difícil?"** Porque inclui 2020, com 10,2% de sucessos, e
2021, com 34,9%. A prevalência muda sob os pés do modelo. Registramos a prevalência junto do
resultado justamente para que a queda não seja confundida com isso.

#### Interpretabilidade

**"Em que os modelos se apoiam?"** Distribuidora, gênero e histórico da distribuidora estão
entre os cinco primeiros por permutação nos oito modelos, e são os três maiores coeficientes da
logística. Distribuidora soma 0,66, gênero 0,59, histórico da distribuidora 0,41 e ano 0,29.

**"Modelos tão diferentes concordam sobre isso?"** Concordam no sinal principal, que é aditivo.
A correlação de Spearman entre permutação e coeficientes da logística é 0,95 na MLP, 0,64 no
kNN e 0,49 no Naive Bayes, todas com p abaixo de 0,05. O que as árvores fazem de diferente está
na cauda, em interação e limiar com atributos que pesam pouco.

**"Isso quer dizer que a distribuidora causa o sucesso?"** Não. Importância por permutação diz
em que o modelo se apoia, não o que faz um filme ter público. A distribuidora grande pega os
filmes que já iam bem, e as duas coisas andam juntas sem que uma explique a outra.

**"E os documentários?"** São 908 filmes com 5,6% de taxa de sucesso, e nenhum modelo encontra
mais de 10% deles. Bagging, floresta, kNN e MLP encontram 2,0%. Em ficção a revocação vai de
63,7% no kNN a 84,3% na logística. É um subgrupo onde o trabalho falha, e isso está escrito.

#### Custo

**"Quanto custou rodar isso?"** A busca inteira levou cerca de 47 minutos, somando as 10
partições externas. Floresta e bagging sozinhos são 72% desse tempo: 860,7 e 1.177,5 segundos
contra 17,3 do Naive Bayes.

**"E o kNN e a MLP?"** kNN 215,6 segundos de busca e MLP 193,9. Mas a composição é oposta: no
kNN só 59% do tempo é ajuste, a menor fração dos oito, e na MLP 97%, a maior. O kNN gasta
prevendo e a MLP gasta treinando.

**"Isso importa na prática?"** Para este trabalho, pouco: a predição mais cara custa 0,084
segundo por mil filmes. Num cenário com milhões de consultas por dia a conta mudaria, e aí o
perfil do kNN seria o problema.

#### kNN, a minha parte

**"Por que k igual a 41?"** Porque a base tem 2.590 filmes e 25,3% de positivos. Vizinhança
pequena pega ruído; com 41 a decisão é a proporção de sucessos num bairro razoável. E o 41 não
foi escolhido por mim: foi o valor que mais apareceu nas dez buscas internas.

**"Como foi a busca do k?"** Grade de 208 pontos: 26 valores de k, duas formas de peso, duas
métricas e duas opções de balanceamento. Todos os k ímpares de 1 a 51.

**"Por que só k ímpar?"** Para não haver empate em problema de duas classes. Com k par pode dar
metade e metade, e aí o desempate é arbitrário.

**"Qual configuração venceu?"** k igual a 41, distância euclidiana, peso uniforme, sem
reamostragem.

**"Peso uniforme não é pior que peso por distância?"** Não aqui. O peso por distância esteve na
grade e perdeu. Com 41 vizinhos e muita variável categórica codificada, as distâncias dentro da
vizinhança são parecidas, então pesar por elas muda pouco e adiciona variância.

**"O que o kNN faz exatamente?"** Ele não treina nada. Guarda os 2.331 filmes de treino, e para
um filme novo calcula a distância euclidiana até cada um deles num espaço de 18 dimensões, pega
os 41 mais próximos e devolve a proporção de sucessos entre eles como probabilidade.

**"Por que ele é tão sensível a escala?"** Porque distância euclidiana soma diferenças ao
quadrado. Se uma coluna varia de 0 a 30 e outra de 0 a 1, uma diferença de 29 na primeira entra
como 841 e uma diferença máxima na segunda entra como 1. A coluna de escala maior decide quem é
vizinho sozinha. Padronizar é pôr todas as colunas em média zero e desvio um, para que cada uma
entre com o mesmo peso na conta.

**"Quanto isso custou de fato?"** 0,1087 de AUC, o terceiro maior efeito de escala dos oito
modelos. Sem padronização o kNN sai do empate.

**"O kNN é o pior em alguma coisa?"** Ele tem o maior desvio entre partições do topo, 0,0298, e
a revocação mais baixa em ficção, 63,7%. E a concordância dele com a logística é 0,64, bem
abaixo dos 0,95 da MLP: ele chega perto do mesmo resultado por um caminho diferente.

#### MLP, a minha parte

**"O que é a MLP e o que ela tem que a logística não tem?"** É uma rede com uma camada
escondida. A logística desenha uma única fronteira reta no espaço dos atributos; a camada
escondida permite dobrar essa fronteira, então a MLP consegue representar combinações que uma
reta não representa.

**"Qual a arquitetura escolhida?"** Uma camada escondida com 16 unidades, regularização 10,0,
taxa de aprendizado 0,001, sem parada antecipada e sem reamostragem.

**"Por que só 16 unidades?"** Porque são 2.331 filmes de treino por partição e 18 atributos.
Rede maior decora. A busca testou arquiteturas maiores e a de 16 venceu.

**"Como vocês escolheram, se o espaço é grande?"** O espaço tem 1.120 combinações: 8
arquiteturas, 7 valores de regularização, 5 taxas, 2 opções de parada antecipada e 2 de
balanceamento. Rodar as 1.120 dentro de cada partição interna não cabia no orçamento, então
sorteamos 25 por partição.

**"Busca aleatória não é inferior a grade completa?"** É menos exaustiva e isso está dito.
Mas quando poucos hiperparâmetros importam de verdade, sorteio cobre melhor a faixa de cada um
que uma grade com o mesmo número de pontos. O boosting usou o mesmo critério, 30 de 288.

**"Regularização 10,0 não é muito alta?"** É alta, e é o ponto. Ela é o freio: pune peso
grande, então a rede fica próxima de algo quase linear. Com 2.331 filmes e sinal em boa parte
aditivo, a rede que se segura é melhor que a rede solta.

**"Por que a MLP quase não sofreu com a projeção, se rede neural é sensível a escala?"** O
efeito de escala nela foi 0,1010, que não é pequeno. O que chamou atenção foi a projeção em
componentes principais: com padronização o custo dela na MLP fica em mais 0,0017, praticamente
zero. A explicação é que a regularização foi reajustada dentro de cada célula da ablação, então
parte do dano foi absorvida pelo reajuste.

**"Isso não pode ser erro de implementação?"** A prova de que não está na mesma tabela: os
quatro modelos baseados em árvore dão exatamente 0,0000 no efeito de escala, que é o que a
teoria manda sair, porque árvore corta por limiar e limiar não muda com reescala monótona. Se a
conta estivesse errada, não acertaria justo onde dá para conferir.

**"Como a MLP aprende?"** Por descida de gradiente: ela faz uma previsão, mede o erro, e ajusta
cada peso um pouco na direção que diminui o erro, muitas vezes. A taxa de aprendizado de 0,001
diz o tamanho de cada passo.

**"Por que sem parada antecipada?"** Porque com regularização 10,0 a rede não chega a decorar,
então parar cedo só tiraria treino útil. A opção esteve na busca e perdeu.

**"Por que a MLP concorda tanto com a logística?"** Spearman 0,95 entre a importância por
permutação dela e os coeficientes da logística. Faz sentido: com regularização alta, a rede
usa pouco a capacidade de dobrar a fronteira e acaba perto de um modelo aditivo.

**"Então a MLP não serviu para nada?"** Serviu para mostrar que não há ganho em não linearidade
aqui. Ela fica em 0,8760, dentro do empate, com o quinto maior custo de busca. Um resultado
negativo medido é resultado.

#### Limitações e perguntas difíceis

**"O que falta na base?"** Duração, orçamento, valor do fomento, data exata de estreia e número
de salas na primeira semana. Salas na primeira semana seria provavelmente o atributo mais forte
de todos, e não o temos.

**"As dez partições misturam anos. Isso não é um problema?"** É, e por isso existe a validação
temporal. A partição aleatória permite que o modelo treine com 2020 e teste em 2005, o que não
corresponde a uso real. O número honesto do uso real é o da Tabela XII, não o da Tabela IV.

**"Por que então reportar os dez folds como resultado principal?"** Porque a pergunta principal
do trabalho é comparar oito modelos entre si, e para isso precisamos de desvio por partição e
de teste estatístico. O teste temporal tem um único conjunto de teste e nenhum desvio.

**"Se tivessem mais tempo, o que fariam?"** Três coisas: buscar os atributos que faltam, em
especial salas na estreia; tratar documentário como problema separado, porque a base é outra;
e recalibrar o corte por ano em vez de usar 0,5 fixo.

**"Qual é a conclusão em uma frase?"** Com atributos conhecíveis antes da estreia dá para
ordenar filmes por chance de sucesso com AUC próxima de 0,88, e seis dos oito modelos fazem
isso igualmente bem, então a escolha entre eles deve ser por custo e interpretabilidade, não
por desempenho.

## Parte 5. De onde vem cada número da fala

Esta parte existe para uma coisa só: se a professora apontar para qualquer número que você
falou e perguntar de onde veio, você abre o relatório na tabela certa. Nenhum número da fala
foi arredondado de cabeça.

| o que você fala | o número | onde está no relatório |
|---|---|---|
| "pergunta a 41 vizinhos" | k igual a 41, euclidiana, peso uniforme | Tabela III, linha do kNN |
| "a busca testou 208 combinações" | grade de 208 pontos | Tabela II, linha do kNN |
| "dois mil trezentos e trinta e um filmes de treino" | 2.331 por partição | Seção III-B |
| "padronizar vale cinquenta e três milésimos" | 0,0530 | Tabela VIII, coluna sem componentes principais |
| "a nossa medição diz dois milésimos" | 0,0020, MLP | Tabela VIII, mesma coluna |
| "os quatro modelos de árvore dão exatamente zero" | 0,0000 nos quatro | Tabela VIII, mesma coluna |
| "16 unidades e regularização 10" | camada de 16, regularização 10,0, taxa 0,001 | Tabela III, linha da MLP |
| "sorteamos de 1.120 combinações" | aleatória, 25 de 1.120 | Tabela II, linha da MLP |
| "a MLP em quinto com 0,8760" | 0,8760 mais ou menos 0,0204 | Tabela IV |
| "o kNN em sexto com 0,8714" | 0,8714 mais ou menos 0,0298 | Tabela IV |
| "a floresta tem 0,8833" | 0,8833 mais ou menos 0,0201 | Tabela IV |
| "7 de 28 pares" | os sete pares, nominalmente | Tabela V |
| "do primeiro ao oitavo vão 0,0299" | 0,0299 contra desvio 0,0306 | Seção IV-A |
| "um terço dos sucessos de 2018 em diante" | 31,8% da MLP e 35,8% do kNN | Tabela XII |

Três coisas que você fala e que **não** estão em tabela nenhuma, porque são argumento e não
medida. Se perguntarem, diga exatamente isso:

- **841 contra 1.** É aritmética do atributo ano, que vai de 1995 a 2024, contra um indicador de
  zero ou um. A diferença máxima é 29 numa coluna e 1 na outra; elevadas ao quadrado dentro da
  distância euclidiana, viram 841 e 1. Não é resultado do experimento, é o motivo pelo qual o
  resultado tinha de sair como saiu.
- **"padronizar não troca a ordem dos cortes".** É a razão teórica de os quatro modelos de
  árvore darem zero. A árvore escolhe um limiar numa coluna de cada vez; padronizar move todos
  os valores daquela coluna do mesmo jeito, então os cortes candidatos continuam na mesma
  ordem. O relatório usa esses zeros como conferência da aritmética do cubo inteiro: seria
  improvável a conta errar justo onde a teoria diz qual número tem de sair.
- **"o estrago já remendado".** É leitura do protocolo, não um número. Cinco dos oito modelos
  reajustam um hiperparâmetro dentro de cada célula da ablação, e a MLP é um deles; os três
  congelados são bagging, boosting e floresta. Está na Seção IV-C e repetido nas limitações.

### Para se aprofundar antes do dia

- **Os dois modelos com calma, do zero:**
  [`conceitos-knn-mlp-preprocessamento.html`](html/conceitos-knn-mlp-preprocessamento.html).
  É a Seção II do relatório, só a parte de kNN, MLP e pré-processamento.
- **O efeito do pré-processamento, que é de onde sai o 0,053:**
  [`4-3-efeito-do-preprocessamento.html`](html/4-3-efeito-do-preprocessamento.html). As Tabelas
  VII a XI estão todas aí.
- **O desempenho e o teste estatístico, que é de onde sai o 7 de 28:**
  [`4-1-desempenho.html`](html/4-1-desempenho.html).
- **O relatório inteiro:** [`relatorio-final.html`](html/relatorio-final.html).
- **O projeto contado sem termo técnico:**
  [`explicacao-projeto.html`](html/explicacao-projeto.html), capítulo 6.
