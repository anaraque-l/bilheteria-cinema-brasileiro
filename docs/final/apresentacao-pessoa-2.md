# Apresentação da Pessoa 2: kNN e MLP

Ana Raquel, Grupo 11, CIN0144. Apresentação de dez minutos para três pessoas, então o bloco
desta parte tem cerca de **3 minutos e 20 segundos**. Este arquivo tem três coisas: os slides a
montar, a fala pronta e a explicação de por que a fala é assim.

Os slides abaixo são uma seção nova da apresentação, para colar depois da parte da Pessoa 1.
Nada do que já existe no Canva precisa ser mexido.

## Parte 1. Os quatro slides

Quatro slides, cerca de cinquenta segundos cada. Títulos curtos, um número grande por slide, e
nenhum parágrafo. O que está em "tela" é o que aparece projetado; o resto é fala.

### Slide 1. kNN e MLP, dois jeitos opostos de decidir

**Tela:**

- Título: `kNN e MLP`
- Subtítulo: `dois jeitos opostos de decidir o mesmo filme`
- Duas colunas, uma linha cada:
  - `kNN: não aprende, lembra`
  - `MLP: não lembra, aprende`
- Rodapé pequeno: `Pessoa 2`

**Figura:** nenhuma. Este slide é a abertura e precisa respirar.

### Slide 2. O kNN pergunta aos vizinhos

**Tela:**

- Título: `kNN: a opinião dos 41 vizinhos`
- Número grande e centralizado: `+0,053`
- Legenda do número: `o que padronizar as colunas vale de AUC só para o kNN`
- Três marcadores curtos:
  - `k = 41, distância euclidiana, peso uniforme`
  - `escolhido entre 208 combinações, dentro do treino`
  - `maior ganho com padronização entre os oito modelos`

**Figura sugerida:** `reports/figuras/final/fig-al-sensibilidade.png`, apontando com uma seta
para a barra azul do kNN, que é uma das duas únicas visíveis do lado do ganho.

### Slide 3. A MLP inventa a combinação, e surpreende

**Tela:**

- Título: `MLP: a rede que se salva sozinha`
- Número grande e centralizado: `+0,0020`
- Legenda do número: `o que padronizar vale para a MLP. Era para doer como no kNN.`
- Três marcadores curtos:
  - `uma camada de 16 unidades, regularização 10`
  - `25 configurações sorteadas de 1.120`
  - `a busca interna compensou a escala ruim trocando a regularização`

**Figura sugerida:** nenhuma. O contraste entre o 0,053 do slide anterior e o 0,0020 deste é a
imagem.

### Slide 4. Onde os dois terminaram

**Tela:**

- Título: `Os dois caem dentro do empate`
- Uma tabelinha de três linhas:

| modelo | AUC | posição |
|---|---|---|
| MLP | 0,8760 | 5ª |
| kNN | 0,8714 | 6ª |
| floresta, 1ª colocada | 0,8833 | 1ª |

- Frase final em destaque: `os seis primeiros não se separam pelo teste de Nemenyi`

**Figura sugerida:** `reports/figuras/final/fig-al-modelos.png`, que mostra a dispersão por
fold e deixa óbvio que as linhas se cruzam.

## Parte 2. A fala

Cerca de 430 palavras, que em ritmo de apresentação dá os 3 minutos e 20. As marcações de tempo
são para ensaiar, não para ler.

### Slide 1, até 0:35

"Eu fiquei com dois modelos que resolvem o mesmo problema de maneiras opostas, e é por isso que
eles são interessantes juntos.

O kNN não aprende nada. Ele guarda a base inteira e, quando chega um filme novo, procura os
filmes mais parecidos e olha quantos deles deram certo. É perguntar aos vizinhos.

A MLP é o contrário. Ela não guarda filme nenhum. Ela ajusta pesos até achar uma regra, e
depois joga os dados fora. É a única dos nossos oito modelos que pode inventar uma combinação
que ninguém programou."

### Slide 2, até 1:30

"Começando pelo kNN. O número de vizinhos foi 41, com distância euclidiana e peso uniforme, e
isso não foi escolhido no chute: a busca testou 208 combinações, sempre dentro do pacote de
treino, nunca olhando o teste.

E aqui está o ponto do kNN, que vale para o trabalho inteiro.

Para o kNN, parecido quer dizer perto. E perto depende da régua. Se uma coluna é o ano, que vai
de 1995 a 2024, e outra é um indicador de zero ou um, a distância entre dois filmes passa a ser
decidida quase só pelo ano. As outras dezessete informações somem.

Por isso padronizar as colunas vale cinquenta e três milésimos de AUC para o kNN. É o maior
ganho com padronização entre os oito modelos do trabalho. Ele mede distância, então a escala é
a vida dele."

### Slide 3, até 2:30

"Agora a MLP, e aqui eu tenho um resultado que contraria o que a gente esperava.

A configuração que venceu é pequena: uma camada de 16 unidades, regularização 10. Com dois mil
trezentos e trinta e um filmes de treino em cada pacote, rede grande só decora.

A teoria diz que rede neural sofre com escala, igual ao kNN. A nossa medição diz que
padronizar valeu dois milésimos para a MLP. Praticamente nada. Ela ficou junto dos modelos que
são indiferentes a escala.

A explicação é que a regularização da MLP era reajustada dentro de cada combinação testada.
Quando os dados chegavam em escala ruim, a busca interna compensava escolhendo outra
regularização. Ou seja, a rede não é imune à escala. Ela foi socorrida pelo protocolo. Isso
está escrito como limitação no relatório."

### Slide 4, até 3:20

"E onde os dois terminaram.

A MLP ficou em quinto, com AUC de 0,8760, e o kNN em sexto, com 0,8714. A primeira colocada, a
floresta, tem 0,8833.

Só que o pós-teste de Nemenyi não separa os seis primeiros colocados, e os meus dois estão
nesses seis. A distância deles para o topo é menor que a variação que o próprio resultado tem
só por trocar a partição.

Então a conclusão que eu trago não é que os meus modelos perderam. É que, nesta base, a escolha
entre eles e os conjuntos de árvores não é decidida pelos dados. Quem decide é o
pré-processamento, e isso é o que a Pessoa 3 mostra a seguir."

## Parte 3. Por que a fala é assim

A explicação de cada decisão, para ela poder improvisar se o tempo apertar ou se a professora
cortar.

**A abertura usa oposição, não definição.** "Um não aprende e lembra, o outro aprende e não
lembra" prende em dez segundos e já organiza o resto da fala. Começar por "kNN é um algoritmo
baseado em instância" faz a plateia desligar antes do primeiro número.

**Cada slide tem um número só.** Três minutos não comportam tabela. O ouvinte leva embora um
número por slide, e os escolhidos são os que ninguém mais do grupo vai falar: 0,053 e 0,0020.

**A régua do kNN é a parte que mais rende.** A frase "parecido quer dizer perto, e perto depende
da régua" explica em uma linha por que a padronização é o fator dominante do trabalho inteiro.
É a ponte da parte dela para a conclusão geral do grupo, e é por isso que ela vem antes do
resultado numérico.

**O resultado da MLP é apresentado como surpresa, não como erro.** Dizer "contraria o que a
gente esperava" e depois dar a explicação mostra que o grupo entendeu o próprio resultado.
Esconder isso seria pior: é exatamente o tipo de número que uma banca pergunta.

**O fecho entrega a bola para a pessoa seguinte.** Terminar em "quem decide é o
pré-processamento, e isso é o que a Pessoa 3 mostra a seguir" costura a apresentação e evita o
silêncio constrangido de troca de orador.

**Os números falados por extenso.** "Cinquenta e três milésimos" é mais fácil de ouvir que "zero
vírgula zero cinquenta e três". O número exato fica na tela.

### Três perguntas prováveis, e a resposta de cada uma

**"Por que k igual a 41, que é um número alto?"** Porque a base tem 2.590 filmes e 25,3% de
positivos. Vizinhança pequena pega ruído; com 41 a decisão é a proporção de sucessos num bairro
razoável. E o 41 não foi escolhido por ela, foi o que mais apareceu nas dez buscas internas.

**"A MLP não ter sofrido com escala não é um erro de implementação?"** Não, e a prova está na
mesma tabela: os quatro modelos baseados em árvore dão exatamente zero até a quarta casa, que é
o que a teoria manda sair. Se a conta estivesse errada, não acertaria justo onde dá para
conferir. O que aconteceu com a MLP foi a regularização ser reajustada dentro de cada célula.

**"Vocês não deviam ter escolhido um vencedor?"** A diferença do primeiro para o oitavo é 0,030,
e o desvio do oitavo entre partições é 0,031. Apontar um vencedor seria falar sobre a partição,
não sobre os modelos. Por isso a conclusão é de grupos.
