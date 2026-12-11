+++
title = "ARPANET: A origem da internet como conhecemos"
date = 2026-12-11
draft = false
cover = "/images/articles/arpanet-origem-da-internet.png"
description = "Conheça a história da ARPANET, a rede experimental que estabeleceu fundamentos para a internet moderna, da comutação de pacotes ao desenvolvimento do TCP/IP."
categories = ["Desenvolvimento"]
tags = ["ARPANET", "Internet", "Redes de Computadores", "TCP/IP", "Comutação de Pacotes", "História da Computação", "Desenvolvimento"]
+++

# ARPANET: A origem da internet como conhecemos

## 1. Introdução

Atualmente, bilhões de dispositivos trocam informações por meio de uma infraestrutura global de comunicação. Computadores, servidores, smartphones, sistemas industriais e serviços em nuvem estão conectados por redes que operam de maneira integrada, independentemente de sua localização ou fabricante.

Essa realidade, entretanto, não surgiu de uma única invenção. A internet é resultado de décadas de pesquisa em computação, telecomunicações, arquitetura de redes e protocolos de comunicação.

Um dos marcos fundamentais dessa trajetória foi a ARPANET (*Advanced Research Projects Agency Network*), uma rede experimental desenvolvida no final da década de 1960, nos Estados Unidos.

Seu propósito inicial era permitir que instituições de pesquisa compartilhassem recursos computacionais e trocassem informações por meio de uma infraestrutura de comunicação digital. Ao longo de sua evolução, a ARPANET ajudou a demonstrar que computadores diferentes, conectados por uma rede de comunicação, poderiam trabalhar de maneira integrada.

Mais do que conectar equipamentos, esse projeto contribuiu para estabelecer conceitos que seriam fundamentais para a internet moderna, especialmente a comutação de pacotes, a comunicação entre computadores e a interconexão de redes.

Para compreender essa transformação, é necessário voltar ao cenário tecnológico dos anos 1960.

## 2. O cenário da computação antes da ARPANET

Durante os anos 1960, os computadores eram equipamentos de grande porte, caros e geralmente instalados em universidades, centros de pesquisa, instituições governamentais e grandes organizações.

![Computadores de grande porte utilizados em centros de pesquisa durante a década de 1960, antes da expansão das redes de computadores.](/images/articles/arpanet-computadores-anos-1960.png)
*Figura 1 - Mainframes utilizados em centros de pesquisa durante a década de 1960.*

Essas máquinas eram utilizadas principalmente para cálculos científicos, processamento de dados, simulações e atividades administrativas.

O acesso normalmente ocorria por meio de terminais conectados diretamente a um computador central. Os usuários enviavam comandos e recebiam os resultados processados pela máquina.

Embora já existissem sistemas de comunicação de dados, a integração entre computadores de diferentes instituições ainda era limitada. Cada equipamento poderia utilizar arquitetura, sistema operacional, formatos de dados e procedimentos de comunicação próprios.

Isso criava uma dificuldade: um pesquisador que precisasse utilizar os recursos computacionais de outra instituição nem sempre conseguia acessá-los de maneira simples ou direta.

A transferência de informações também dependia de mecanismos que não ofereciam a flexibilidade de uma rede de computadores integrada.

O desafio, portanto, não era apenas transmitir dados a distância. Era desenvolver uma infraestrutura que permitisse compartilhar recursos computacionais e conectar sistemas diferentes.

## 3. A ideia de conectar computadores

O conceito de uma rede de computadores interconectados começou a ganhar força antes da implantação da ARPANET.

Em 1962, o pesquisador J. C. R. Licklider, do Massachusetts Institute of Technology (MIT), discutiu a ideia de uma *Galactic Network*: uma rede global por meio da qual pessoas poderiam acessar dados e programas armazenados em computadores distantes.

A proposta antecipava características importantes das redes modernas, embora ainda não representasse uma arquitetura técnica pronta para implementação.

Outras pesquisas avançavam em uma direção complementar: encontrar uma maneira eficiente de transportar informações entre computadores por meio de redes de comunicação.

Nesse contexto, três pesquisadores tiveram contribuições importantes para o desenvolvimento dos princípios da comutação de pacotes:

- **Leonard Kleinrock:** desenvolveu estudos matemáticos sobre redes de comunicação e teoria de filas, contribuindo para a compreensão do desempenho de sistemas de transmissão de dados.
- **Paul Baran:** pesquisou arquiteturas de comunicação distribuídas e técnicas de transmissão de informações em redes capazes de operar mesmo diante de falhas em determinados pontos.
- **Donald Davies:** desenvolveu pesquisas independentes no National Physical Laboratory (NPL), no Reino Unido, e consolidou o conceito de transmissão de dados em unidades denominadas *packets*.

Essas pesquisas não constituíram um único projeto coordenado desde o início. Foram caminhos independentes que ajudaram a formar a base conceitual das redes de pacotes.

A partir dessas ideias, tornou-se possível pensar em uma rede na qual as informações não precisariam ocupar permanentemente um circuito exclusivo entre dois pontos.

## 4. Comutação de circuitos e comutação de pacotes

Para compreender a inovação técnica da ARPANET, é importante diferenciar dois modelos de comunicação.

### Comutação de circuitos

Na comutação de circuitos, uma conexão dedicada é estabelecida entre os participantes da comunicação durante o período de utilização.

![Comparação entre comutação de circuitos e comutação de pacotes](/images/articles/arpanet-comutacao-circuitos-pacotes.png)

*Figura 2 - Comparação entre a comutação de circuitos e a transmissão de dados por pacotes.*

Esse modelo foi amplamente empregado nas redes telefônicas tradicionais.

Uma vez estabelecida a conexão, os recursos do circuito ficam reservados para aquela comunicação, mesmo quando não há transmissão contínua de informações.

### Comutação de pacotes

Na comutação de pacotes, os dados são divididos em unidades menores, chamadas pacotes.

Cada pacote transporta informações necessárias para seu encaminhamento pela rede. Os equipamentos intermediários analisam essas informações e encaminham os pacotes em direção ao destino.

Em determinadas arquiteturas, diferentes pacotes de uma mesma comunicação podem percorrer caminhos distintos e ser reorganizados no destino.

Esse modelo permite compartilhar os recursos de comunicação entre diferentes transmissões, utilizando a infraestrutura de maneira mais flexível.

A comparação pode ser resumida da seguinte maneira:

| Característica | Comutação de circuitos | Comutação de pacotes |
|---|---|---|
| Conexão | Circuito dedicado | Compartilhamento da rede |
| Transmissão | Fluxo associado à conexão | Dados divididos em pacotes |
| Recursos | Reservados durante a conexão | Compartilhados entre transmissões |
| Encaminhamento | Caminho estabelecido | Decisões de encaminhamento por pacote, conforme a arquitetura |
| Aplicação histórica | Telefonia tradicional | ARPANET e redes de dados modernas |

A comutação de pacotes não significa que todos os problemas de comunicação desaparecem. Ela exige mecanismos de endereçamento, encaminhamento, controle e tratamento de falhas.

Entretanto, oferecia uma alternativa adequada ao desafio de conectar computadores geograficamente distribuídos.

## 5. ARPA e o desenvolvimento da rede

A Advanced Research Projects Agency (ARPA) foi criada em 1958, vinculada ao Departamento de Defesa dos Estados Unidos.

A agência tinha como objetivo apoiar pesquisas avançadas em diferentes áreas tecnológicas. Entre seus programas estava o desenvolvimento de tecnologias computacionais e de comunicação.

Na década de 1960, pesquisadores envolvidos com a ARPA passaram a trabalhar na proposta de uma rede capaz de conectar computadores instalados em diferentes centros de pesquisa.

Lawrence Roberts teve papel central na organização do projeto técnico da ARPANET. A proposta de uma rede de comutação de pacotes foi apresentada e desenvolvida a partir de pesquisas anteriores e da colaboração entre diferentes grupos.

Em 1968, a ARPA iniciou o processo de contratação dos equipamentos necessários à implantação da infraestrutura.

A empresa Bolt Beranek and Newman (BBN) foi selecionada para desenvolver os dispositivos responsáveis pela comunicação entre os computadores.

Esses equipamentos ficaram conhecidos como **Interface Message Processors (IMPs)**.

Os IMPs seriam responsáveis por receber, encaminhar e transmitir pacotes entre os diferentes pontos da rede, permitindo que os computadores conectados não precisassem executar diretamente todas as funções de comunicação.

Essa separação entre os computadores principais e os equipamentos responsáveis pelo encaminhamento foi uma decisão importante para a arquitetura da ARPANET.

## 6. Os primeiros nós da ARPANET

A implantação da rede começou em 1969.

Os primeiros quatro pontos de conexão foram instalados em instituições de pesquisa dos Estados Unidos:

1. University of California, Los Angeles (UCLA).
2. Stanford Research Institute (SRI).
3. University of California, Santa Barbara (UCSB).
4. University of Utah.

![Mapa dos quatro primeiros nós da ARPANET em 1969](/images/articles/arpanet-quatro-primeiros-nos-1969.png)

*Figura 3 - Os quatro primeiros nós conectados à ARPANET em 1969.*

Cada instituição possuía um computador diferente, com arquitetura e características próprias.

Essa diversidade representava um desafio técnico importante: a rede precisava permitir a comunicação entre equipamentos que não haviam sido projetados para funcionar como partes de um único sistema.

Os IMPs funcionavam como intermediários entre os computadores locais e a infraestrutura de comunicação.

A BBN desenvolveu os primeiros equipamentos, utilizando computadores Honeywell adaptados para desempenhar as funções de processamento e encaminhamento de pacotes.

Ao final de 1969, os quatro primeiros nós estavam conectados, formando a estrutura inicial da ARPANET.

A rede deixava de ser apenas uma proposta de pesquisa e passava a funcionar como uma infraestrutura experimental de comunicação entre computadores.

## 7. A primeira comunicação entre computadores

Um dos acontecimentos mais conhecidos da história da ARPANET ocorreu em 29 de outubro de 1969.

Na UCLA, o programador Charley Kline tentou estabelecer uma conexão remota com um computador localizado no Stanford Research Institute.

![Representação da primeira comunicação entre UCLA e SRI em 1969](/images/articles/arpanet-primeira-mensagem-login-1969.png)

*Figura 4 - A primeira tentativa de comunicação entre UCLA e SRI transmitiu apenas as letras “LO” antes da interrupção do sistema.*

A intenção era transmitir o comando `LOGIN`, permitindo iniciar uma sessão no sistema remoto.

Entretanto, a primeira tentativa não ocorreu como esperado.

As letras `L` e `O` foram recebidas pelo computador do SRI, mas o sistema apresentou uma falha antes que o comando completo pudesse ser transmitido.

Após os ajustes necessários, a comunicação foi estabelecida.

O episódio ficou conhecido como a primeira transmissão de dados entre dois nós da ARPANET e representa um marco na história das redes de computadores.

O acontecimento também demonstra uma característica essencial do desenvolvimento tecnológico: a construção de uma infraestrutura funcional depende de experimentação, testes e correções.

A partir dessa primeira conexão, a rede continuou sendo expandida e aperfeiçoada.

## 8. Como a ARPANET transportava informações

A arquitetura da ARPANET utilizava os IMPs para realizar o encaminhamento dos pacotes pela infraestrutura de comunicação.

![Interface Message Processor utilizado na ARPANET](/images/articles/arpanet-interface-message-processor-imp.png)

*Figura 5 - O Interface Message Processor (IMP), equipamento responsável pelo encaminhamento de pacotes na ARPANET.*

O computador de origem enviava os dados ao IMP local. Esse equipamento processava as informações de controle e encaminhava os pacotes para outros IMPs, até que chegassem ao equipamento associado ao destino.

O IMP de destino entregava os dados ao computador conectado àquele ponto da rede.

De maneira simplificada, o fluxo podia ser representado assim:

```text
COMPUTADOR DE ORIGEM
        |
        v
      IMP
        |
        v
REDE DE COMUNICAÇÃO
        |
        v
      IMP
        |
        v
COMPUTADOR DE DESTINO
```

Esse modelo permitia separar as funções de processamento realizadas pelos computadores das tarefas de encaminhamento executadas pela rede.

Os computadores conectados eram chamados de *hosts*. Eles executavam aplicações e participavam da comunicação utilizando os protocolos implementados em seus sistemas.

Os IMPs, por sua vez, desempenhavam funções de comutação e encaminhamento de pacotes.

Essa divisão de responsabilidades ajudou a tornar possível a comunicação entre computadores de diferentes fabricantes e arquiteturas.

## 9. NCP, aplicações e expansão da rede

À medida que a ARPANET crescia, tornou-se necessário desenvolver mecanismos que permitissem aos computadores estabelecer uma comunicação organizada.

O primeiro protocolo de comunicação entre hosts da rede foi o **Network Control Protocol (NCP)**.

Desenvolvido pelo Network Working Group, grupo de pesquisadores e engenheiros envolvidos na evolução da ARPANET, o NCP foi concluído em dezembro de 1970 e implementado gradualmente nos anos seguintes.

Sua implementação permitiu que os computadores conectados estabelecessem comunicação e utilizassem aplicações distribuídas pela rede.

Com isso, a ARPANET deixou de ser apenas uma experiência de transmissão de pacotes e passou a oferecer recursos de comunicação entre sistemas.

Em outubro de 1972, a rede foi apresentada publicamente durante a International Conference on Computer Communications (ICCC).

A demonstração ajudou a divulgar o potencial da comunicação entre computadores e mostrou que a tecnologia poderia ser utilizada em diferentes contextos de pesquisa.

Outro desenvolvimento importante foi o correio eletrônico. Em 1971, Ray Tomlinson, pesquisador da BBN, desenvolveu um sistema que permitia enviar mensagens entre computadores conectados à rede.

O correio eletrônico tornou-se uma das aplicações mais utilizadas da ARPANET e demonstrou que a comunicação entre pessoas poderia ser tão importante quanto o compartilhamento de recursos computacionais.

A rede passou a conectar cada vez mais instituições, laboratórios e centros de pesquisa.

## 10. O limite da ARPANET: conectar redes diferentes

Apesar de seu sucesso, a ARPANET não resolvia todos os desafios da comunicação digital.

Outras redes experimentais estavam sendo desenvolvidas utilizando tecnologias e meios de transmissão diferentes.

Entre elas estavam redes de rádio por pacotes e redes de comunicação via satélite.

O problema era que essas redes não necessariamente utilizavam os mesmos formatos de pacotes, mecanismos de transmissão ou procedimentos de comunicação.

Uma rede isolada poderia funcionar adequadamente, mas isso não significava que conseguiria trocar informações diretamente com outra rede.

Era necessário desenvolver uma arquitetura capaz de conectar redes independentes, permitindo que computadores se comunicassem mesmo quando estivessem ligados a infraestruturas diferentes.

Esse conceito ficou conhecido como *internetworking*, ou interconexão de redes.

A solução exigia uma mudança importante de perspectiva: em vez de construir uma única rede homogênea, seria necessário desenvolver protocolos capazes de permitir a comunicação entre diferentes redes.

## 11. TCP/IP: o passo decisivo para a internet

Durante a década de 1970, pesquisadores trabalharam no desenvolvimento de uma arquitetura de comunicação que permitisse interligar redes distintas.

Entre os principais responsáveis por esse trabalho estavam Vinton Cerf e Robert Kahn.

A proposta evoluiu para um conjunto de protocolos conhecido como **Transmission Control Protocol/Internet Protocol (TCP/IP)**.

O modelo estabeleceu uma divisão de responsabilidades entre diferentes funções da comunicação.

### Internet Protocol (IP)

O IP é responsável pelo endereçamento lógico e pelo encaminhamento dos pacotes entre redes.

Ele permite que os dispositivos sejam identificados por endereços e que os pacotes sejam direcionados ao destino por meio dos equipamentos de rede.

O IP trabalha com o encaminhamento de datagramas e não garante, por si só, que todos os pacotes chegarão ao destino ou serão recebidos na ordem em que foram enviados.

### Transmission Control Protocol (TCP)

O TCP oferece comunicação orientada à conexão entre aplicações.

Entre suas responsabilidades estão o controle da transmissão, a identificação de perdas, a retransmissão de dados e a organização das informações recebidas.

Com isso, aplicações podem utilizar um fluxo de dados confiável, mesmo quando a infraestrutura subjacente opera por meio de pacotes independentes.

A combinação desses protocolos permitiu estabelecer uma arquitetura de comunicação capaz de interligar redes com tecnologias diferentes.

Em 1º de janeiro de 1983, a ARPANET realizou a transição oficial do NCP para TCP/IP.

Esse acontecimento é considerado um marco fundamental na consolidação da arquitetura da internet.

A mudança não criou sozinha toda a internet moderna, mas estabeleceu uma base técnica essencial para a expansão da interconexão de redes.

## 12. Da ARPANET à internet moderna

A ARPANET continuou evoluindo durante os anos 1980, enquanto outras redes e instituições passaram a integrar o ambiente de comunicação baseado em TCP/IP.

A expansão das redes acadêmicas e de pesquisa, o desenvolvimento de novas infraestruturas e a adoção de protocolos comuns contribuíram para a formação de uma rede de redes.

Em 1990, a ARPANET foi formalmente desativada, depois de cumprir seu papel histórico e de ter sido gradualmente substituída por outras estruturas de comunicação.

Entretanto, seus conceitos técnicos permaneceram presentes na evolução da internet.

É importante distinguir os dois conceitos:

- **ARPANET:** rede experimental criada no final dos anos 1960, que ajudou a demonstrar a viabilidade da comunicação entre computadores por comutação de pacotes.
- **Internet:** infraestrutura global formada pela interconexão de múltiplas redes independentes, que utilizam protocolos comuns para trocar informações.

A internet moderna não é simplesmente uma versão ampliada da ARPANET. Ela é resultado da evolução de diversas pesquisas, tecnologias, redes e padrões desenvolvidos ao longo de décadas.

Entre os avanços posteriores, a proposta da World Wide Web foi apresentada por Tim Berners-Lee, no CERN, em 1989. Em 1990, foram desenvolvidos o primeiro servidor e o primeiro navegador, dando forma ao sistema de documentos interligados por meio de hipertexto.

A Web, entretanto, não é a própria internet: é um dos serviços que operam sobre sua infraestrutura.

## 13. O legado tecnológico da ARPANET

A importância histórica da ARPANET vai além de sua infraestrutura original.

O projeto ajudou a demonstrar que computadores diferentes poderiam trocar informações por meio de uma rede compartilhada, utilizando mecanismos padronizados de comunicação.

Entre suas principais contribuições estão:

- **Comutação de pacotes:** consolidação de um modelo flexível de transmissão de dados.
- **Comunicação entre hosts:** desenvolvimento de mecanismos para conectar computadores e permitir o uso de aplicações remotas.
- **Protocolos de rede:** evolução de padrões que definem como os sistemas trocam informações.
- **Interconexão de redes:** desenvolvimento de uma arquitetura capaz de integrar diferentes infraestruturas.
- **Colaboração técnica:** participação de universidades, centros de pesquisa, empresas e instituições governamentais na construção de tecnologias compartilhadas.

Esses princípios continuam presentes nas redes atuais.

Quando um computador acessa um servidor remoto, envia uma mensagem ou consulta um serviço hospedado em outro continente, utiliza conceitos de comunicação e interconexão que foram desenvolvidos e aperfeiçoados ao longo dessa trajetória.

A ARPANET foi uma das experiências fundamentais que ajudaram a transformar a comunicação entre computadores em uma infraestrutura global.

## 14. Conclusão

A história da ARPANET representa uma mudança importante na evolução da computação.

Até então, os computadores eram utilizados principalmente como sistemas independentes, concentrando processamento e armazenamento em equipamentos locais.

A construção de uma rede capaz de conectar máquinas diferentes demonstrou que os recursos computacionais poderiam ser compartilhados e que a comunicação digital poderia ultrapassar os limites de uma única instituição.

A comutação de pacotes, os IMPs, os protocolos de comunicação e, posteriormente, a arquitetura TCP/IP estabeleceram fundamentos técnicos que permitiram a expansão das redes de computadores.

O desenvolvimento da internet não foi resultado de uma única descoberta, mas de um processo contínuo de pesquisa, colaboração e evolução tecnológica.

A ARPANET foi um dos pontos de partida dessa transformação: o momento em que a comunicação entre computadores começou a se consolidar como uma infraestrutura capaz de conectar sistemas, instituições e, posteriormente, pessoas em escala global.

---

## Referências históricas e técnicas

- **DARPA — Evolution of ARPANET:** https://www.darpa.mil/news/features/arpanet
- **Internet Society — A Brief History of the Internet:** https://www.internetsociety.org/internet/history-internet/brief-history-internet/
- **Computer History Museum — Internet History, 1960s:** https://www.computerhistory.org/internethistory/1960s/
- **Computer History Museum — 40th Anniversary of First ARPANET Transmission:** https://computerhistory.org/press-releases/museum-celebrates-arpanet-anniversary/
- **RFC 801 — NCP/TCP Transition Plan:** https://www.rfc-editor.org/rfc/rfc801.html
- **RFC 8700 — Fifty Years of RFCs:** https://www.rfc-editor.org/rfc/rfc8700.html

*Bit Byte Code — Tecnologia, computação e inteligência artificial.*
