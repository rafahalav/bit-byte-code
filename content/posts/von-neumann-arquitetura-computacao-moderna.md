+++
title = "Von Neumann: A arquitetura que moldou a computação moderna"
date = 2026-12-08
draft = false
cover = "images/articles/von-neumann-arquitetura-computacao-moderna.png"
description = "A história da arquitetura de von Neumann, do conceito de programa armazenado aos computadores modernos, passando pelo EDVAC, Manchester Baby e os fundamentos da computação."
categories = ["Desenvolvimento"]
tags = ["John von Neumann", "Arquitetura de Computadores", "Programa Armazenado", "História da Computação", "EDVAC", "ENIAC", "Manchester Baby", "EDSAC", "Hardware", "CPU", "Memória"]
+++

# Von Neumann

## A arquitetura que moldou a computação moderna

*Como a ideia de armazenar instruções e dados na memória transformou máquinas especializadas em computadores de propósito geral.*

## Introdução — Quando os computadores aprenderam a executar programas

Imagine um computador atual.

Você liga a máquina, abre um navegador, executa um programa, edita um documento ou utiliza uma ferramenta de inteligência artificial. Tudo parece acontecer naturalmente. O processador busca instruções, interpreta operações, movimenta dados e produz resultados.

Mas existe uma pergunta fundamental por trás desse funcionamento:

Como uma mesma máquina consegue executar milhares de programas diferentes sem precisar ser reconstruída fisicamente a cada nova tarefa?

A resposta está em uma das ideias mais importantes da história da computação: o programa armazenado na memória.

Antes dessa transformação, muitos computadores precisavam ser configurados fisicamente para executar determinadas operações. Cabos, interruptores e painéis controlavam o comportamento da máquina. Alterar completamente uma tarefa podia exigir horas ou até dias de trabalho.

A evolução desse modelo mudou profundamente a engenharia dos computadores.

Entre os nomes associados a essa transformação está John von Neumann, matemático que participou do desenvolvimento de projetos fundamentais para a computação eletrônica e ajudou a divulgar uma organização de computador que ficaria conhecida como arquitetura de von Neumann.

Em 1945, seu documento *First Draft of a Report on the EDVAC* apresentou uma descrição influente de uma máquina eletrônica capaz de armazenar instruções e dados na memória.

Essa ideia ajudaria a estabelecer os fundamentos dos computadores de propósito geral.

Entretanto, a transformação não aconteceu de maneira isolada. Engenheiros, matemáticos e pesquisadores de diferentes instituições contribuíram para desenvolver e implementar esses conceitos.

A história envolve nomes como Charles Babbage, Ada Lovelace, Alan Turing, John von Neumann, J. Presper Eckert, John Mauchly, Herman Goldstine, Arthur Burks, Maurice Wilkes, Freddie Williams e Tom Kilburn.

Também envolve máquinas que marcaram diferentes etapas dessa evolução: ENIAC, EDVAC, Manchester Baby, EDSAC e IAS.

Neste artigo, vamos acompanhar essa trajetória desde as primeiras ideias de máquinas programáveis até os processadores modernos, compreendendo por que uma arquitetura concebida há mais de oito décadas continua influenciando a tecnologia atual.

---

## Capítulo 1 — Antes dos computadores modernos: as primeiras ideias de máquinas programáveis
![Charles Babbage e a Máquina Analítica](/images/articles/babbage-maquina-analitica.png)
***Figura 1:** Ilustração de Charles Babbage ao lado de sua Máquina Analítica.*

A história dos computadores não começou com os circuitos eletrônicos.

Muito antes da década de 1940, matemáticos e engenheiros já imaginavam máquinas capazes de executar operações de maneira automática.

Uma das figuras mais importantes desse período foi Charles Babbage.

No século XIX, Babbage desenvolveu projetos de máquinas mecânicas destinadas a automatizar cálculos matemáticos.

Sua Máquina Diferencial foi concebida para produzir tabelas numéricas com maior precisão e reduzir erros humanos.

Posteriormente, apresentou o projeto da Máquina Analítica, uma proposta muito mais ambiciosa.

A Máquina Analítica possuía conceitos que lembram elementos encontrados nos computadores modernos:

- Uma unidade de processamento, chamada por Babbage de *mill*.
- Um espaço para armazenar números, denominado *store*.
- Um mecanismo de controle das operações.
- A possibilidade de receber instruções por meio de cartões perfurados.
- A capacidade de executar diferentes sequências de operações.

A máquina nunca foi concluída integralmente durante a vida de Babbage, principalmente devido às dificuldades técnicas, financeiras e mecânicas de sua construção.

Entretanto, suas ideias representaram um avanço conceitual extraordinário.

Outra personagem fundamental foi Ada Lovelace.
![Ada Lovelace, matemática e pioneira da computação](/images/articles/ada-lovelace-primeiro-algoritmo.png)
***Figura 2:** Ada Lovelace, matemática e pioneira da computação, é amplamente reconhecida por ter desenvolvido o primeiro algoritmo para a Máquina Analítica.*

Ao estudar a Máquina Analítica, Lovelace descreveu procedimentos que poderiam ser executados pelo equipamento, incluindo um algoritmo destinado ao cálculo de números de Bernoulli.

Sua contribuição ajudou a estabelecer uma compreensão importante: uma máquina poderia manipular símbolos e executar sequências de instruções, não apenas realizar cálculos aritméticos isolados.

A Máquina Analítica antecipava conceitos que seriam fundamentais para a computação programável.

Décadas depois, a eletrônica permitiria transformar essas ideias em equipamentos reais.

## Capítulo 2 — 1936: Alan Turing e a máquina universal

Em 1936, o matemático britânico Alan Turing publicou um trabalho que transformaria os fundamentos teóricos da computação.

Em seu artigo *On Computable Numbers, with an Application to the Entscheidungsproblem*, Turing apresentou um modelo matemático de máquina capaz de executar operações seguindo uma sequência de instruções.

Esse modelo ficou conhecido como Máquina de Turing.

Sua estrutura teórica era relativamente simples:

- Uma fita dividida em posições.
- Um mecanismo capaz de ler e escrever símbolos.
- Um conjunto de estados internos.
- Regras que determinavam as operações seguintes.

Apesar da simplicidade, o modelo permitia investigar quais problemas poderiam ser resolvidos por procedimentos computacionais.

Turing também descreveu a ideia de uma máquina universal: um sistema capaz de simular o comportamento de outras máquinas mediante a representação apropriada de suas instruções.

Essa ideia é especialmente importante para compreender a evolução dos computadores.

Em vez de construir uma máquina diferente para cada problema, seria possível desenvolver um equipamento capaz de interpretar diferentes conjuntos de instruções.

O conceito de computabilidade de Turing estabeleceu uma base matemática para compreender a programação e os limites da automação.

É importante observar que uma máquina teórica não é a mesma coisa que um computador eletrônico físico.

O trabalho de Turing não descreveu diretamente a arquitetura moderna de um processador, mas ofereceu fundamentos conceituais para compreender máquinas capazes de executar procedimentos diferentes.

Essas ideias seriam relevantes para pesquisadores envolvidos nos primeiros projetos de computadores eletrônicos.

## Capítulo 3 — A era das máquinas eletrônicas: ENIAC, Colossus e os limites da primeira geração
![Técnicos trabalhando em um computador eletrônico da primeira geração, em um laboratório histórico](/images/articles/eniac-primeira-geracao-computadores.png)
***Figura 3:** Representação de técnicos trabalhando em computador eletrônico da primeira geração.*

Durante a Segunda Guerra Mundial, a necessidade de realizar cálculos complexos e analisar informações em alta velocidade impulsionou o desenvolvimento de máquinas especializadas.

O Colossus, desenvolvido no Reino Unido, demonstrou que válvulas eletrônicas poderiam ser utilizadas para executar operações digitais em grande escala.

Nos Estados Unidos, outro projeto importante estava sendo desenvolvido na Universidade da Pensilvânia: o ENIAC.

O Electronic Numerical Integrator and Computer foi construído por J. Presper Eckert e John Mauchly para realizar cálculos relacionados a tabelas de tiro de artilharia.

Concluído em 1945, o ENIAC utilizava milhares de válvulas eletrônicas e podia executar operações matemáticas em velocidades muito superiores às dos métodos manuais.

Entretanto, existia uma limitação importante.

O equipamento não armazenava seus programas na memória da maneira como os computadores posteriores fariam.

Para executar uma nova tarefa, os operadores precisavam configurar fisicamente a máquina utilizando cabos, painéis e interruptores.

Essa abordagem era poderosa, mas pouco flexível.

O ENIAC demonstrava a capacidade da eletrônica de processar informações rapidamente. Entretanto, a configuração física das operações dificultava a reutilização da máquina em tarefas diferentes.

O desafio seguinte seria encontrar uma maneira de preservar a velocidade da eletrônica e, ao mesmo tempo, simplificar a programação.

## Capítulo 4 — O problema da programação física

Imagine que você precise alterar completamente o funcionamento de um equipamento eletrônico.

Nos computadores atuais, basta carregar outro programa ou executar uma aplicação diferente.

Nos primeiros computadores eletrônicos, essa mudança poderia exigir uma intervenção física extensa.

O ENIAC utilizava painéis de conexão e interruptores para estabelecer os caminhos necessários à execução das operações.

Os operadores precisavam modificar as conexões para alterar a sequência de cálculos.

Esse processo era conhecido como programação por cabos ou *plugboard programming*.

A máquina possuía grande capacidade de processamento, mas sua flexibilidade era limitada pela forma como as instruções eram configuradas.

A dificuldade não estava apenas no tempo necessário para preparar o equipamento.

A própria organização do computador separava a configuração física da execução dos cálculos.

A proposta de programa armazenado modificaria essa relação.

Em vez de depender exclusivamente de conexões físicas, as instruções poderiam ser representadas digitalmente e armazenadas na memória.

Dessa maneira, o computador passaria a utilizar sua própria capacidade de processamento para interpretar e executar os programas.

A mudança foi fundamental.

O hardware deixaria de precisar ser completamente reorganizado para cada nova tarefa. A programação poderia evoluir como uma atividade independente da construção física da máquina.

Essa separação ajudaria a criar as bases da indústria de software.

## Capítulo 5 — 1944–1945: a equipe por trás do EDVAC

A transformação arquitetural dos computadores foi resultado de um trabalho coletivo.

Entre 1944 e 1945, pesquisadores envolvidos no projeto ENIAC começaram a desenvolver ideias para uma máquina sucessora, conhecida como EDVAC.

O nome significava *Electronic Discrete Variable Automatic Computer*.

O objetivo era construir um computador eletrônico com uma organização mais flexível, capaz de armazenar instruções e dados na memória.

Entre os profissionais associados a esse desenvolvimento estavam:

**J. Presper Eckert**

Engenheiro responsável por importantes aspectos da construção eletrônica do ENIAC e envolvido no desenvolvimento do EDVAC.

**John Mauchly**

Físico e um dos principais idealizadores do ENIAC, participou da concepção dos primeiros computadores eletrônicos de grande escala.

**Herman Goldstine**

Matemático e oficial do Exército dos Estados Unidos, teve participação importante na coordenação do projeto e na divulgação dos trabalhos desenvolvidos pela equipe.

**Arthur Burks**

Matemático e pesquisador que participou do trabalho técnico relacionado à arquitetura dos primeiros computadores eletrônicos.

**John von Neumann**

Matemático de grande influência científica, ingressou no grupo do ENIAC em 1944 e participou das discussões sobre a organização de uma nova geração de computadores.

Von Neumann possuía conhecimentos em matemática, física, lógica e teoria dos jogos. Sua capacidade de conectar diferentes áreas do conhecimento foi importante para o desenvolvimento conceitual dos computadores.

O grupo buscava uma organização que permitisse armazenar instruções e dados em um mesmo sistema de memória.

A proposta seria descrita de maneira influente em um documento publicado em 1945.

Entretanto, a participação de diferentes profissionais é essencial para compreender corretamente a história.

O conceito de programa armazenado não surgiu de uma única pessoa. Eckert, em particular, já havia considerado a importância de armazenar instruções eletronicamente antes da elaboração do documento associado a von Neumann.

## Capítulo 6 — 1945: o First Draft e a divulgação de uma nova arquitetura
![John von Neumann e o First Draft of a Report on the EDVAC, de 1945](/images/articles/john-von-neumann-first-draft-1945.png)
***Figura 4:** Von Neumann produz o primeiro "esboço" do que seria a organização de um computador eletrônico digital de uso geral.*

Em 30 de junho de 1945, John von Neumann produziu o documento conhecido como *First Draft of a Report on the EDVAC*.

O texto descrevia uma organização para um computador eletrônico digital de propósito geral.

Sua importância histórica está relacionada à forma como apresentou e difundiu os princípios de uma máquina capaz de armazenar instruções e dados na memória.

O documento não era um projeto completo de fabricação, mas uma descrição conceitual de grande influência.

Entre os elementos apresentados estavam:

- Uma unidade responsável pelos cálculos.
- Uma unidade de controle.
- Uma memória para armazenar informações.
- Dispositivos de entrada.
- Dispositivos de saída.

A proposta permitia que as instruções fossem representadas de maneira codificada e armazenadas na memória.

Isso significava que o computador poderia executar diferentes programas sem depender exclusivamente da reorganização física de seus circuitos.

O documento circulou entre pesquisadores e engenheiros interessados na construção de computadores eletrônicos.

Posteriormente, as ideias apresentadas influenciaram projetos em diferentes países.

O termo arquitetura de von Neumann passou a ser utilizado para descrever essa organização.

Entretanto, a associação do nome de von Neumann não deve apagar as contribuições de outros pesquisadores envolvidos na evolução do conceito.

Sua importância histórica está principalmente na sistematização e divulgação de uma arquitetura que se tornou uma referência para a computação moderna.

## Capítulo 7 — O nascimento do programa armazenado

O princípio do programa armazenado modificou a relação entre hardware e software.

Antes dessa transformação, a sequência de operações de determinados computadores precisava ser estabelecida fisicamente.

Com o programa armazenado, as instruções passaram a ser representadas por códigos que poderiam permanecer na memória.

A memória deixava de guardar apenas valores utilizados nos cálculos e também passava a armazenar as próprias instruções responsáveis por controlar o processamento.

Isso trouxe uma consequência fundamental: o computador poderia executar diferentes programas utilizando a mesma estrutura física.

Para compreender a mudança, imagine uma máquina capaz de realizar operações matemáticas.

Em uma configuração tradicional, a sequência de cálculos seria determinada por conexões físicas.

Em um computador de programa armazenado, as operações poderiam ser descritas por instruções codificadas.

O processador buscaria essas instruções na memória, interpretaria seu significado e executaria as operações correspondentes.

A sequência poderia ser modificada simplesmente substituindo o programa armazenado.

Essa abordagem também permitia utilizar instruções de controle, como desvios condicionais e repetições.

Assim, os programas poderiam tomar decisões com base nos resultados obtidos durante sua execução.

O computador deixava de ser apenas uma máquina configurada para executar uma sequência fixa de operações.

Passava a ser um sistema capaz de interpretar e executar diferentes conjuntos de instruções.

Esse princípio ajudou a estabelecer a distinção entre hardware e software, tornando possível o desenvolvimento de sistemas operacionais, linguagens de programação e aplicações cada vez mais complexas.

## Capítulo 8 — Por dentro da arquitetura de von Neumann
![Arquitetura de John Von Neumann e a base dos computadores modernos](/images/articles/arquitetura-de-von-neumann.png)
***Figura 5:** Arquitetura de Von Neumann - base da computação moderna.*

A arquitetura clássica associada a von Neumann pode ser compreendida por meio de cinco componentes fundamentais.

### 1. Unidade Central de Processamento — CPU

A CPU é responsável por executar instruções e coordenar as operações do computador.

Ela reúne componentes internos que realizam cálculos, interpretam instruções e controlam o fluxo de processamento.

### 2. Unidade Lógica e Aritmética — ULA

A Unidade Lógica e Aritmética realiza operações matemáticas e lógicas.

Entre suas funções estão:

- Adição e subtração.
- Operações de comparação.
- Operações booleanas.
- Deslocamentos de bits.
- Manipulação de valores binários.

Essas operações são essenciais para a execução dos programas.

### 3. Unidade de Controle

A unidade de controle coordena a execução das instruções.

Ela interpreta os códigos das operações e organiza os sinais necessários para que os componentes do processador trabalhem de maneira sincronizada.

### 4. Memória

A memória armazena instruções e dados utilizados durante o processamento.

Na arquitetura clássica, ambos compartilham o mesmo espaço de memória.

Essa característica permite que o processador busque instruções e manipule os dados necessários à execução dos programas.

### 5. Entrada e saída

Os dispositivos de entrada permitem que informações sejam introduzidas no computador.

Os dispositivos de saída apresentam os resultados do processamento.

Teclados, leitores, monitores, impressoras e interfaces de comunicação são exemplos de dispositivos associados a essas funções.

### Diagrama conceitual da arquiteturas
![Diagrama conceitual da arquitetura de von Neumann com CPU, unidade de controle, ULA, memória e dispositivos de entrada e saída](/images/articles/von-neumann-arquitetura-diagrama.png)

***Figura 6:** Organização conceitual da arquitetura de von Neumann. O processador busca instruções e dados na memória e utiliza dispositivos de entrada e saída para interagir com o ambiente externo.*

O diagrama representa a organização lógica do computador. Implementações reais podem apresentar diferenças na estrutura interna, na organização dos barramentos e na hierarquia de memória.

O aspecto fundamental é a integração entre processamento, controle, armazenamento e comunicação.

## Capítulo 9 — 1948: Manchester Baby e a demonstração do programa armazenado
![Representação do simulador Manchester Baby, em Laboratório de pesquisa](/images/articles/ilustracao-da-manchester-baby.png)
***Figura 7:** Representação do Simulador Manchester Baby, em laboratório de pesquisa.*

A teoria precisava ser demonstrada por uma máquina real.

No Reino Unido, pesquisadores da Universidade de Manchester trabalhavam no desenvolvimento de sistemas de memória eletrônica.

Entre os profissionais envolvidos estavam Freddie Williams e Tom Kilburn.

O projeto tinha como objetivo desenvolver uma memória confiável utilizando tubos de raios catódicos, tecnologia que permitia armazenar informações por meio de padrões elétricos em uma superfície eletrônica.

Para testar o sistema, a equipe construiu uma pequena máquina experimental.

Conhecida como Manchester Baby ou Small-Scale Experimental Machine, ela entrou para a história em 21 de junho de 1948.

Naquela data, executou com sucesso um programa armazenado eletronicamente em sua memória.

O programa possuía apenas 17 instruções e foi desenvolvido para encontrar o maior divisor próprio de um número.

A máquina era extremamente limitada quando comparada aos computadores atuais.

Sua memória armazenava apenas 32 palavras de 32 bits, e seu conjunto de instruções era pequeno.

Entretanto, a demonstração foi histórica.

Pela primeira vez, um computador eletrônico funcional executava um programa armazenado em sua própria memória.

O Manchester Baby demonstrou concretamente que o conceito poderia funcionar.

Não era ainda uma máquina de uso geral comparável aos computadores comerciais posteriores, mas representava uma etapa decisiva na implementação da computação de programa armazenado.

## Capítulo 10 — 1949: EDSAC e o início da computação científica

Enquanto Manchester desenvolvia o Baby, outro projeto importante avançava na Universidade de Cambridge.

O matemático Maurice Wilkes liderava o desenvolvimento do EDSAC, sigla de *Electronic Delay Storage Automatic Calculator*.

A máquina foi construída com o objetivo de disponibilizar capacidade computacional para pesquisadores e departamentos universitários.

O EDSAC realizou seus primeiros cálculos em maio de 1949.

Sua importância estava não apenas na arquitetura, mas também na maneira como foi utilizado.

Diferentemente de um equipamento construído apenas para demonstração experimental, o EDSAC foi concebido para oferecer serviços computacionais a diferentes áreas científicas.

Pesquisadores podiam submeter problemas para serem processados pela máquina.

O equipamento utilizava linhas de atraso de mercúrio para armazenar informações, além de válvulas eletrônicas e dispositivos de entrada e saída.

A experiência de Cambridge demonstrou que computadores de programa armazenado poderiam se tornar ferramentas práticas de pesquisa.

O desenvolvimento de programas, rotinas e métodos de utilização passou a fazer parte da operação cotidiana da máquina.

A computação começava a deixar de ser apenas um campo experimental de engenharia para se tornar uma infraestrutura científica.

## Capítulo 11 — 1950–1952: a máquina IAS e a consolidação de uma arquitetura

Depois da guerra, John von Neumann concentrou parte de seu trabalho no Institute for Advanced Study, em Princeton, nos Estados Unidos.

Nesse ambiente, participou do desenvolvimento de um novo computador eletrônico conhecido como IAS Machine.

O projeto contou com a participação de pesquisadores e engenheiros, entre eles Herman Goldstine, Arthur Burks e Julian Bigelow.

A máquina foi concebida para executar cálculos científicos complexos.

Sua organização utilizava memória eletrônica, processamento binário e uma estrutura de controle baseada em instruções armazenadas.

O projeto IAS teve grande influência na história da computação porque seus relatórios técnicos foram amplamente utilizados como referência por outras equipes.

A arquitetura inspirou máquinas desenvolvidas em diferentes instituições.

Entre os projetos relacionados à influência do modelo IAS estavam:

- ORDVAC.
- ILLIAC.
- MANIAC.
- JOHNNIAC.
- WEIZAC.

Esses computadores não eram necessariamente cópias idênticas, mas compartilhavam princípios arquiteturais importantes.

A divulgação dos documentos técnicos permitiu que diferentes equipes aproveitassem conceitos já desenvolvidos, acelerando a evolução dos computadores.

O projeto IAS também demonstrou como a pesquisa acadêmica poderia contribuir diretamente para a engenharia de sistemas computacionais de grande porte.

## Capítulo 12 — Da válvula ao transistor e ao microprocessador

A arquitetura de um computador não depende exclusivamente de um tipo específico de componente eletrônico.

Durante as décadas seguintes, a tecnologia utilizada na construção dos computadores mudou profundamente.

### Primeira geração: válvulas eletrônicas

Os primeiros computadores eletrônicos utilizavam válvulas termiônicas.

Eram componentes grandes, consumiam muita energia e produziam calor.

Apesar das limitações, permitiram construir máquinas capazes de executar cálculos em velocidades extraordinárias para a época.

### Segunda geração: transistores

O transistor começou a substituir as válvulas em diferentes aplicações eletrônicas.

Menor, mais eficiente e confiável, tornou possível desenvolver computadores com dimensões reduzidas e consumo energético inferior.

### Terceira geração: circuitos integrados

A integração de diversos componentes em pequenos dispositivos semicondutores permitiu aumentar a capacidade dos computadores e reduzir sua complexidade física.

Os circuitos integrados transformaram a fabricação dos equipamentos eletrônicos.

### Quarta geração: microprocessadores

Com o desenvolvimento dos microprocessadores, componentes que anteriormente ocupavam grandes estruturas eletrônicas passaram a ser integrados em um único chip.

A CPU tornou-se progressivamente menor, mais rápida e mais acessível.

Computadores pessoais, servidores, equipamentos industriais e dispositivos embarcados passaram a utilizar microprocessadores.

Apesar dessas transformações, muitos princípios fundamentais da arquitetura de von Neumann continuaram presentes.

A organização entre processamento, memória, instruções e entrada e saída permaneceu como referência para uma grande parte dos sistemas computacionais.

## Capítulo 13 — O gargalo de von Neumann: quando a memória limita o processador

A arquitetura clássica trouxe flexibilidade e eficiência, mas também apresentou limitações.

Uma das mais conhecidas é o chamado gargalo de von Neumann.

O problema está relacionado ao compartilhamento do caminho de comunicação entre processador e memória para transferir instruções e dados.

Mesmo quando a CPU consegue executar operações muito rapidamente, pode precisar aguardar a chegada de informações armazenadas na memória.

A velocidade do processador, portanto, não é o único fator que determina o desempenho de um computador.

A comunicação entre os componentes também exerce influência significativa.

Esse problema se tornou especialmente importante com o aumento da velocidade dos processadores.

Enquanto as CPUs evoluíam rapidamente, o acesso à memória principal não acompanhava necessariamente o mesmo ritmo.

Para reduzir essa diferença, os computadores modernos passaram a utilizar diferentes níveis de memória.

### Memória cache

A memória cache armazena temporariamente informações que podem ser necessárias novamente em pouco tempo.

Sua proximidade com o processador permite acessos mais rápidos do que os realizados diretamente na memória principal.

### Hierarquia de memória

Os computadores atuais utilizam diferentes níveis de armazenamento:

- Registradores dentro do processador.
- Cache L1, L2 e L3.
- Memória RAM.
- Armazenamento em SSD ou outros dispositivos.

Cada nível possui características próprias de capacidade, velocidade e custo.

### Arquiteturas alternativas

O gargalo também estimulou pesquisas sobre outras formas de organização computacional.

Entre elas estão:

- Arquitetura Harvard, que separa os caminhos ou espaços de armazenamento de instruções e dados.
- Processamento paralelo, que permite executar diferentes operações simultaneamente.
- Arquiteturas distribuídas, que dividem tarefas entre diferentes máquinas.
- Computação especializada, desenvolvida para determinadas classes de operações.

A arquitetura de von Neumann continua importante, mas não representa a única possibilidade de organização de um sistema computacional.

## Capítulo 14 — Da arquitetura clássica aos computadores atuais
![Estação de trabalho com computadores modernos, ano 2026](/images/articles/estacao-de-trabalho-computadores-modernos.png)
***Figura 8:** Ilustração de uma estação de trabalho, em 2026.*

A arquitetura associada a von Neumann permanece presente em grande parte dos computadores modernos.

Entretanto, sua implementação evoluiu consideravelmente.

Os processadores atuais possuem múltiplos núcleos, unidades especializadas, mecanismos de execução paralela, predição de desvios e hierarquias complexas de memória.

Uma CPU contemporânea pode executar diversas instruções em diferentes estágios de processamento.

A organização interna também pode incluir unidades específicas para operações vetoriais, criptografia e outras tarefas.

As GPUs representam outro avanço importante.

Desenvolvidas inicialmente para acelerar operações gráficas, elas passaram a desempenhar um papel fundamental em aplicações científicas, simulações e inteligência artificial.

Seus milhares de unidades de processamento permitem executar grandes quantidades de operações em paralelo.

Essa característica é especialmente útil no treinamento e na execução de modelos de aprendizado de máquina.

A inteligência artificial contemporânea depende de uma infraestrutura que combina processadores, aceleradores, memória de alta velocidade e sistemas distribuídos.

Mesmo nesse cenário, os conceitos históricos continuam relevantes.

A ideia de representar instruções digitalmente, armazenar informações e coordenar operações permanece central para compreender o funcionamento dos sistemas computacionais.

A arquitetura de von Neumann não explica sozinha todos os computadores atuais, mas oferece uma base essencial para entender como a computação eletrônica evoluiu.

A partir dela, podemos compreender tanto os computadores pessoais quanto servidores, dispositivos embarcados e parte da infraestrutura utilizada para desenvolver modelos de inteligência artificial.

---

## Conclusão — A arquitetura que transformou máquinas em sistemas programáveis

A história da computação é marcada por transformações que nem sempre podem ser atribuídas a uma única invenção.

A Máquina Analítica de Charles Babbage antecipou conceitos de processamento e memória.

Ada Lovelace demonstrou como sequências de instruções poderiam representar procedimentos executáveis por uma máquina.

Alan Turing estabeleceu fundamentos matemáticos para compreender máquinas capazes de executar diferentes operações.

Colossus e ENIAC demonstraram o potencial dos circuitos eletrônicos para processar informações em alta velocidade.

O desenvolvimento do EDVAC e a divulgação do *First Draft* de 1945 ajudaram a consolidar uma organização baseada no armazenamento de instruções e dados na memória.

Em seguida, máquinas como Manchester Baby e EDSAC demonstraram que esse princípio poderia funcionar na prática.

O trabalho de John von Neumann e de inúmeros outros pesquisadores contribuiu para estabelecer uma arquitetura que influenciaria gerações de computadores.

O avanço dos transistores, circuitos integrados e microprocessadores modificou radicalmente a engenharia dos equipamentos, mas não eliminou os princípios fundamentais dessa organização.

Hoje, quando executamos um programa, abrimos um aplicativo ou utilizamos inteligência artificial, estamos utilizando sistemas construídos sobre décadas de desenvolvimento científico e tecnológico.

A arquitetura de von Neumann representa uma das etapas mais importantes dessa trajetória.

**A grande transformação não foi apenas construir máquinas mais rápidas. Foi permitir que uma mesma máquina pudesse executar diferentes programas, ampliando profundamente o que os computadores seriam capazes de fazer.**

A partir dessa ideia, a computação deixou de ser limitada a equipamentos especializados e passou a se tornar uma tecnologia de propósito geral.

---

## Linha do tempo — Os principais marcos da arquitetura de von Neumann

| Ano | Marco histórico |
|---|---|
| 1837 | Charles Babbage apresenta o projeto da Máquina Analítica |
| 1843 | Ada Lovelace publica suas notas sobre a Máquina Analítica, incluindo um algoritmo |
| 1936 | Alan Turing publica seu trabalho sobre números computáveis e a máquina universal |
| 1943 | Colossus começa a ser desenvolvido no Reino Unido |
| 1945 | ENIAC é concluído nos Estados Unidos |
| 30 de junho de 1945 | Von Neumann produz o First Draft of a Report on the EDVAC |
| 1946 | As palestras da Moore School difundem conceitos dos projetos ENIAC e EDVAC |
| 21 de junho de 1948 | Manchester Baby executa um programa armazenado eletronicamente |
| Maio de 1949 | EDSAC realiza seus primeiros cálculos |
| 1951 | Ferranti Mark I é instalado em Manchester; EDVAC entra em operação nesse período |
| 1951–1952 | A máquina IAS alcança sua fase operacional |
| Década de 1950 | Transistores começam a transformar a construção dos computadores |
| Década de 1960 | Circuitos integrados impulsionam uma nova geração de equipamentos |
| Década de 1970 | Microprocessadores aceleram a expansão dos computadores pessoais |
| Atualidade | CPUs multicore, GPUs e sistemas especializados ampliam a arquitetura computacional |

---

## Referências e leituras complementares

1. **STANFORD ENCYCLOPEDIA OF PHILOSOPHY.** *The Modern History of Computing*. Estudo histórico sobre a evolução dos computadores, ENIAC, EDVAC, Turing e programa armazenado.
   https://plato.stanford.edu/entries/computing-history/

2. **COMPUTER HISTORY MUSEUM.** *Timeline of Computer History*. Cronologia dos principais acontecimentos da história da computação.
   https://www.computerhistory.org/timeline/computers/

3. **UNIVERSITY OF MANCHESTER.** *The Birth of the Manchester Computers*. História do Manchester Baby e dos primeiros computadores de programa armazenado.
   https://www.digital60.org/birth/manchestercomputers/

4. **CAMBRIDGE UNIVERSITY PRESS.** *The Computing Universe*, de Tony Hey e Gyuri Pápay. Obra de referência sobre a evolução histórica e tecnológica da computação.
   https://www.cambridge.org/

5. **COPELAND, B. Jack.** *The Modern History of Computing*. Análise histórica dos fundamentos teóricos e tecnológicos da computação.
   https://plato.stanford.edu/entries/computing-history/

6. **CERUZZI, Paul E.** *A History of Modern Computing*. Estudo sobre o desenvolvimento dos computadores eletrônicos, programa armazenado e indústria da computação.

7. **PRIESTLEY, Mark.** *Reconsidering the Stored-Program Concept*. IEEE Annals of the History of Computing. Análise histórica da origem e evolução do conceito de programa armazenado.
   https://markpriestley.net/pdfs/ReconsideringTheStoredProgramConcept.pdf

---

*Bit Byte Code — Tecnologia, computação e inteligência artificial.*
