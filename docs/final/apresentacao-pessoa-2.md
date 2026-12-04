# Apresentação da Pessoa 2: kNN e MLP

Ana Raquel, Grupo 11, CIN0144. Apresentação de dez minutos para três pessoas, então o bloco
desta parte tem cerca de **3 minutos e 20 segundos**. Este arquivo tem três coisas: os slides
como estão montados, a fala pronta e a explicação de por que a fala é assim.

A parte dela são **seis slides**, nas páginas 9 a 14 do Canva. Nenhum slide das outras duas
pessoas foi mexido.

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

Cerca de 465 palavras, que em ritmo de apresentação dá os 3 minutos e 20. As marcações de
tempo são para ensaiar, não para ler.

### Slide 1, até 0:30

"Eu fiquei com dois modelos que resolvem o mesmo problema de maneiras opostas.

O kNN não aprende nada. Ele guarda a base inteira e, quando chega um filme novo, procura os
mais parecidos e olha quantos deram certo. É perguntar aos vizinhos.

A MLP é o contrário. Ela não guarda filme nenhum. Ela ajusta pesos até achar uma regra, e
depois joga os dados fora. É a única dos nossos oito modelos que pode inventar uma combinação
que ninguém programou."

### Slide 2, até 1:05

"Começando pelo kNN. O número de vizinhos foi 41, com distância euclidiana e peso uniforme, e
isso não foi chute: a busca testou 208 combinações, sempre dentro do pacote de
treino, nunca olhando o teste.

E padronizar as colunas vale cinquenta e três milésimos de AUC para ele. É o maior ganho com
padronização entre os oito modelos do trabalho."

### Slide 3, até 1:40

"Por que esse número é tão grande.

Para o kNN, parecido quer dizer perto. E perto depende da régua. Se uma coluna é o ano, que vai
de 1995 a 2024, e outra é um indicador de zero ou um, a distância entre dois filmes passa a ser
decidida quase só pelo ano. As outras dezessete informações somem.

Ele mede distância, então a escala é a vida dele."

### Slide 4, até 2:15

"Agora a MLP, e aqui eu tenho um resultado que contraria o que a gente esperava.

A configuração que venceu é pequena: uma camada de 16 unidades, regularização 10. Com dois mil
trezentos e trinta e um filmes de treino em cada pacote, rede grande só decora.

A teoria diz que rede neural sofre com escala, igual ao kNN. A nossa medição diz que padronizar
valeu dois milésimos. Praticamente nada."

### Slide 5, até 2:50

"A explicação é que a regularização da MLP era reajustada dentro de cada combinação testada.
Quando os dados chegavam em escala ruim, a busca interna compensava escolhendo outra
regularização.

Dá para confiar nessa leitura: os quatro modelos baseados em árvore dão exatamente zero até a
quarta casa, que é o que a teoria manda sair.

Ou seja, a rede não é imune à escala. Ela foi socorrida pelo protocolo. Isso está escrito como
limitação no relatório."

### Slide 6, até 3:20

"E onde os dois terminaram.

A MLP ficou em quinto, com AUC de 0,8760, e o kNN em sexto, com 0,8714. A primeira colocada, a
floresta, tem 0,8833.

Só que o pós-teste de Nemenyi não separa os seis primeiros colocados, e os meus dois estão
nesses seis. A distância deles para o topo é menor que a variação que o próprio resultado tem
só por trocar a partição.

Então a conclusão não é que os meus modelos perderam. É que, nesta base, a escolha
entre eles e os conjuntos de árvores não é decidida pelos dados. Quem decide é o
pré-processamento, e isso é o que a Pessoa 3 mostra a seguir."

## Parte 3. Por que a fala é assim

A explicação de cada decisão, para ela poder improvisar se o tempo apertar ou se a professora
cortar.

**A abertura usa oposição, não definição.** "Um não aprende e lembra, o outro aprende e não
lembra" prende em dez segundos e já organiza o resto da fala. Começar por "kNN é um algoritmo
baseado em instância" faz a plateia desligar antes do primeiro número.

**O número vem antes da explicação, nos dois pares.** Os slides 2 e 3 são o kNN, e os slides 4
e 5 são a MLP, sempre no mesmo desenho: primeiro o número medido, depois o porquê. Quem só
olhar a tela leva os dois números; quem acompanhar a fala leva a razão de cada um.

**A régua do kNN é a parte que mais rende, e por isso ganhou slide próprio.** A frase "parecido
quer dizer perto, e perto depende da régua" explica em uma linha por que a padronização é o
fator dominante do trabalho inteiro. É a ponte da parte dela para a conclusão geral do grupo.

**O resultado da MLP é apresentado como surpresa, não como erro.** Dizer "contraria o que a
gente esperava" e depois dar a explicação mostra que o grupo entendeu o próprio resultado.
Esconder isso seria pior: é exatamente o tipo de número que uma banca pergunta. O slide 5
existe para que a explicação fique projetada, e não só falada.

**O fecho entrega a bola para a pessoa seguinte.** Terminar em "quem decide é o
pré-processamento, e isso é o que a Pessoa 3 mostra a seguir" costura a apresentação e evita o
silêncio constrangido de troca de orador.

**Os números falados por extenso.** "Cinquenta e três milésimos" é mais fácil de ouvir que
"zero vírgula zero cinquenta e três". O número exato fica na tela.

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
