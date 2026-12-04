# Apresentação da Pessoa 2: kNN e MLP

Ana Raquel, Grupo 11, CIN0144. Apresentação de dez minutos para três pessoas, então o bloco
desta parte tem cerca de **3 minutos e 20 segundos**. Este arquivo tem quatro coisas: os slides
como estão montados, a fala pronta, a explicação de por que a fala é assim, e a explicação dos
dois modelos para ela saber do que está falando.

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

Cerca de 480 palavras: 3 minutos e 20 no ritmo normal de apresentação, 3 e 26 se ela falar
devagar. As marcações de tempo são para ensaiar, não para ler. A fala tem um fio: dois personagens opostos, uma armadilha que
aparece no primeiro, a mesma armadilha que não aparece no segundo, e a explicação de por que
não apareceu.

### Slide 1, até 0:30

"Os meus dois modelos resolvem o mesmo problema de maneiras opostas, e por isso eu apresento os dois juntos.

O kNN não aprende nada. Ele guarda a base inteira e, diante de um filme novo, procura os
mais parecidos e olha quantos deram certo. É perguntar aos vizinhos.

A MLP faz o contrário. Não guarda filme nenhum: ajusta pesos até achar uma regra e joga os
dados fora. É a única dos oito que pode inventar uma combinação que ninguém programou.

Um lembra e não aprende. O outro aprende e não lembra."

### Slide 2, até 1:05

"Começo pelo kNN, o mais simples dos oito e o que mais me ensinou.

Ele pergunta a 41 vizinhos. Esse 41 não foi chute: a busca testou 208 combinações dentro do
pacote de treino, nunca olhando o teste.

E ele tem o maior número do trabalho inteiro: padronizar as colunas vale cinquenta e três
milésimos de AUC para o kNN. Nenhum outro modelo ganha tanto."

### Slide 3, até 1:40

"E por que justo ele.

Para o kNN, parecido quer dizer perto. E perto depende da régua. Se uma coluna é o ano, de 1995 a 2024, e
a outra é um indicador de zero ou um, a distância entre dois filmes é decidida quase só pelo
ano. As outras dezessete informações somem.

Ele só sabe medir distância. Então quem escolhe a régua está escolhendo o resultado."

### Slide 4, até 2:15

"Da MLP eu esperava o mesmo, e não foi o que aconteceu.

A configuração que venceu é pequena: uma camada de 16 unidades, regularização 10. Com dois mil
trezentos e trinta e um filmes de treino em cada pacote, rede grande só decora.

A teoria diz que rede neural sofre com escala, igual ao kNN. A nossa medição diz dois milésimos.
Cinquenta e três de um lado, dois do outro, com o mesmo pré-processamento."

### Slide 5, até 2:50

"A resposta não é que a teoria está errada. É que a MLP foi socorrida.

A regularização dela era reajustada dentro de cada combinação testada. Em escala ruim, a busca interna
escolhia outra regularização e devolvia o resultado ao lugar.

Dá para confiar nessa leitura: os quatro modelos de árvore dão exatamente zero, que
é o que a teoria manda. A conta acerta onde dá para conferir.

Então a rede não é imune à escala. Foi protegida pelo protocolo, e isso está no relatório como
limitação."

### Slide 6, até 3:20

"E onde os dois terminaram.

A MLP ficou em quinto, com 0,8760 de AUC, e o kNN em sexto, com 0,8714. A floresta, primeira
colocada, tem 0,8833.

Só que o pós-teste de Nemenyi não separa os seis primeiros, e os meus dois estão lá. A
distância deles para o topo é menor que a variação do próprio resultado ao trocar a partição.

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
de [`explicacao-projeto.html`](html/explicacao-projeto.html).

### A régua de nota do trabalho: por que AUC e não acerto

Dos 2.590 filmes, 25,3% são sucesso. Um modelo que dissesse "fracasso" para todo filme
acertaria 74,7% e não serviria para nada. Por isso a nota não é acerto.

A nota é a **área sob a curva ROC**. Em linguagem direta: sorteie um filme que deu certo e um
que não deu; a AUC é a chance de o modelo dar nota maior ao que deu certo. Meio é moeda jogada
para o alto, um é perfeito. Os nossos ficam perto de 0,88, ou seja, em quase nove de cada dez
pares o modelo põe o filme certo na frente.

> A AUC não pergunta "quantos você acertou". Pergunta "você sabe ordenar".

Isso importa para a parte dela porque ordenar é exatamente o que um kNN e uma MLP fazem bem: os
dois devolvem uma nota contínua, não um carimbo de sim ou não.

### O kNN por dentro

**O que ele faz.** Não constrói teoria nenhuma. Guarda os 2.331 filmes de treino de cada pacote
e, diante de um filme novo, mede a distância dele para todos, pega os 41 mais próximos e
devolve a proporção de sucessos entre esses 41.

> É mudar para uma rua e perguntar aos 41 vizinhos mais próximos como é morar ali. Você não
> estuda a cidade. Pergunta a quem já está lá.

**Distância euclidiana.** É a distância em linha reta, a mesma do teorema de Pitágoras, só que
em dezoito dimensões em vez de duas. Para cada atributo, a diferença entre os dois filmes é
elevada ao quadrado; soma tudo e tira a raiz.

**Peso uniforme.** Os 41 vizinhos valem o mesmo. A alternativa testada era peso pela distância,
em que o vizinho mais próximo pesa mais. A busca escolheu uniforme.

**Por que 41 e não 3.** Vizinhança pequena copia o barulho: um filme esquisito ao lado decide a
resposta. Vizinhança grande demais vira a média do país inteiro e perde o bairro. Com 2.590
filmes e 25,3% de positivos, 41 foi o ponto em que a nota parou de melhorar. E o k só assume
valores ímpares, para nunca haver empate entre duas classes.

**O custo dele é invertido.** Treinar um kNN é só guardar a tabela, e isso é instantâneo.
Responder é que é caro, porque a conta de distância acontece na hora da pergunta, contra a base
inteira.

> É o aluno que não estuda no semestre e lê tudo na hora da prova. Barato o ano todo, caro no
> dia.

Isso tem consequência prática: no uso deste trabalho, que é prever filme a filme antes da
estreia, a conta que se repete é a da pergunta, não a do treino.

**E a armadilha, que é a lição do trabalho inteiro.** O kNN só enxerga distância. Se o ano vai
de 1995 a 2024, a diferença entre dois filmes nessa coluna pode chegar a 29. Se "recebeu
fomento" é zero ou um, a diferença máxima é 1. Elevando ao quadrado, 29 ao quadrado é 841 e 1
ao quadrado é 1. O ano decide quase sozinho quem é vizinho de quem, e as outras dezessete
informações somem dentro da raiz.

Padronizar é pôr todas as colunas na mesma escala, cada uma com média zero e desvio um, para
que nenhuma mande mais que a outra só por causa da unidade em que foi escrita. Isso vale 0,053
de AUC para o kNN, o maior ganho por mérito próprio entre os oito modelos.

### A MLP por dentro

**O que é.** Perceptron de múltiplas camadas. Os dezoito atributos entram, passam por uma
camada escondida de 16 unidades, e saem como uma nota. Cada unidade da camada escondida é uma
conta: multiplica cada atributo por um peso, soma tudo e passa o resultado por uma função que
dobra a reta. É essa dobra que permite à rede representar o que uma reta não representa.

> Cada unidade escondida é uma pergunta que a rede inventou sozinha, do tipo "é documentário
> com fomento e distribuidora grande?". Ninguém escreveu essa pergunta. Ela apareceu porque
> ajudava a errar menos.

É isso que a torna a única dos oito capaz de criar combinações que ninguém programou. A
logística só soma os atributos com pesos e não combina nada; as árvores combinam, mas por
cortes sucessivos numa coluna de cada vez.

**Como ela aprende.** Começa com pesos aleatórios, calcula o erro, e empurra cada peso um pouco
na direção que diminui o erro. Repete até o erro parar de cair. O tamanho desse empurrão é a
taxa de aprendizado, que ficou em 0,001.

> É afinar uma mesa de som com dezenas de botões, no escuro, mexendo um pouquinho em cada um e
> ouvindo se melhorou.

**Regularização, que é o freio.** O parâmetro de regularização, aqui chamado alpha, penaliza
peso grande. Peso grande é a rede se agarrando a um detalhe de um filme específico, e é assim
que ela decora em vez de aprender. O valor escolhido, 10, é alto: o freio está puxado.

**Por que uma camada de 16 unidades e não uma rede grande.** Cada pacote de treino tem 2.331
filmes e 18 atributos. Rede grande tem mais pesos do que exemplos para ajustá-los, e o que ela
faz é guardar os exemplos. Pequena e com o freio puxado foi o que a busca escolheu, dez vezes
seguidas.

**Por que busca aleatória e não a grade inteira.** No kNN, cada ponto da grade custa quase
nada, então os 208 cabem. Na MLP, cada ponto é um treino iterativo, e os quatro eixos com as
duas opções de balanceamento dão 1.120 pontos. Rodar 1.120 treinos dentro de cada pacote de uma
validação aninhada não cabe no orçamento da entrega. Foram 25 sorteios.

E a justificativa não é só custo: quando poucos eixos decidem o resultado, sortear cobre melhor
a faixa de cada eixo do que uma grade do mesmo tamanho, porque a grade repete valores nos eixos
que não importam.

**A surpresa.** Pela teoria, rede neural sofre com escala pelo mesmo motivo que o kNN: atributo
com números grandes domina a soma de cada unidade. A medição deu 0,0020, praticamente nada.

A explicação é que o alpha era reajustado dentro de cada célula da ablação. Chegando os dados
em escala ruim, a busca interna escolhia outro alpha e recolocava o resultado no lugar. A rede
não é imune à escala; ela foi socorrida pelo protocolo. Está no relatório como limitação.

E dá para confiar na conta porque ela acerta onde é possível conferir: os quatro modelos
baseados em árvore dão exatamente zero até a quarta casa, que é o que a teoria manda sair, já
que um corte por limiar não muda quando a coluna muda de escala.

### Como a medição foi feita

**Validação cruzada aninhada.** A base é dividida em dez pacotes. Nove treinam, um testa, e isso
roda dez vezes, com um pacote diferente de teste a cada vez. Dentro dos nove de treino, outra
divisão em cinco, só para escolher o hiperparâmetro. O pacote de teste nunca participa da
escolha.

> É uma banca interna que escolhe o candidato sem nunca ver a prova da banca externa. Se o
> mesmo dado escolhesse e avaliasse, a nota seria a de um modelo que já viu a prova.

A semente é 42 e a partição é a mesma para os oito modelos. É isso que permite comparar modelo
contra modelo no mesmo pacote, e é o que autoriza o teste de Friedman depois.

**A ablação fatorial.** Para saber quanto cada etapa de preparo vale, não basta ligar e desligar
uma de cada vez: duas etapas podem se anular ou se somar. Então são quatro fatores ligados e
desligados em todas as combinações, 16 células por modelo, e daí saem tanto o efeito de cada
etapa quanto a interação entre elas.

> Medir uma etapa por vez devolve a média de situações diferentes. A Entrega 2 mediu que o PCA
> custa 0,065 sem padronização antes e 0,002 com ela. A média, 0,033, não descreve nenhuma das
> duas.

**O teste estatístico.** Friedman compara os oito pelos postos em cada pacote. Rejeitando, o
pós-teste de Nemenyi diz quais pares se separam. Para oito modelos e dez pacotes, a diferença
crítica é 3,320 postos, e os seis primeiros não chegam lá.

> É um cronômetro que erra um segundo tentando separar corredores que chegaram com meio segundo
> de diferença. Dizer quem ganhou seria falar do cronômetro.

### Três perguntas prováveis, e a resposta de cada uma

**"Por que k igual a 41, que é um número alto?"** Porque a base tem 2.590 filmes e 25,3% de
positivos. Vizinhança pequena pega ruído; com 41 a decisão é a proporção de sucessos num bairro
razoável. E o 41 não foi escolhido por ela, foi o que mais apareceu nas dez buscas internas.

**"A MLP não ter sofrido com escala não é um erro de implementação?"** Não, e a prova está na
mesma tabela: os quatro modelos baseados em árvore dão exatamente zero até a quarta casa, que é
o que a teoria manda sair. Se a conta estivesse errada, não acertaria justo onde dá para
conferir. O que aconteceu com a MLP foi a regularização ser reajustada dentro de cada célula.

**"Vocês não deviam ter escolhido um vencedor?"** A diferença do primeiro para o oitavo é
0,030, e o desvio do oitavo entre partições é 0,031. Apontar um vencedor seria falar sobre a
partição, não sobre os modelos. Por isso a conclusão é de grupos.
