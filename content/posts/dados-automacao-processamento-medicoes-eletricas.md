+++
title = "Da medição ao relatório: processamento e automação de dados com C"
date = 2026-12-04
cover = "/images/articles/dados-automacao-electric-reports.png"
draft = false
description = "Como transformar medições elétricas em informações organizadas por meio de processamento de dados, análise estatística e geração automatizada de relatórios com C."
categories = ["Dados e Automacao"]
tags = ["Dados", "Automação", "Linguagem C", "Análise de Dados", "Engenharia Elétrica", "Linux", "Relatórios Técnicos"]
+++

# Da medição ao relatório: processamento e automação de dados com C

Dados são fundamentais para a tomada de decisões técnicas. Na engenharia elétrica, medições de tensão, corrente, potência, resistência, energia e frequência ajudam a compreender as condições de funcionamento de uma instalação.

Entretanto, coletar valores é apenas uma parte do trabalho. Para que essas informações sejam úteis, é necessário organizá-las, processá-las, identificar variações relevantes e apresentar os resultados de maneira compreensível.

Quando esse processo depende exclusivamente de anotações e cálculos manuais, surgem oportunidades para erros, inconsistências e retrabalho.

É nesse cenário que a programação e a automação de tarefas se tornam ferramentas importantes.

Neste artigo, vamos explorar como estruturar um fluxo de processamento de dados técnicos utilizando C, com base no projeto Electric Reports, desenvolvido para análise de medições elétricas trifásicas.

## 1. O problema: transformar medições em informações úteis

Imagine uma atividade de campo na qual um profissional precisa registrar diferentes parâmetros elétricos de uma instalação.

Entre os valores coletados podem estar:

- Tensões entre fases.
- Correntes elétricas.
- Resistências.
- Potências.
- Energia consumida.
- Frequência da rede.

Esses dados precisam ser organizados e analisados antes de serem utilizados em um relatório técnico.

Quando o processamento é feito manualmente, cada nova medição exige operações repetitivas: organizar valores, calcular médias, identificar extremos, verificar variações e preparar a documentação.

O problema não está apenas no volume de informações, mas também na necessidade de manter um padrão de processamento.

Uma solução automatizada permite transformar uma sequência de valores em resultados estruturados, reduzindo tarefas repetitivas e tornando o processo mais consistente.

## 2. O fluxo de dados: da coleta à apresentação

Um sistema de processamento de dados pode ser organizado em etapas independentes.

No caso do Electric Reports, o fluxo de trabalho é:

```text
COLETA EM CAMPO
       |
       v
ENTRADA DOS DADOS
       |
       v
ORGANIZAÇÃO DAS MEDIÇÕES
       |
       v
PROCESSAMENTO EM C
       |
       v
ANÁLISE ESTATÍSTICA
       |
       v
GERAÇÃO DO RELATÓRIO
```

Cada etapa possui uma responsabilidade específica.

**Coleta:** os valores são obtidos por instrumentos de medição utilizados em campo.

**Entrada:** os dados coletados são informados ao programa.

**Organização:** os valores são associados aos respectivos parâmetros elétricos.

**Processamento:** o software executa os cálculos necessários.

**Análise:** são obtidos indicadores como média, máximo, mínimo e variação.

**Apresentação:** os resultados são organizados em um relatório técnico.

Essa divisão facilita a compreensão do processo e permite evoluir cada etapa sem precisar reconstruir toda a aplicação.

Na versão 0.5, as medições são realizadas em campo com instrumentos físicos e os valores são inseridos manualmente no terminal. A partir dessa entrada, o programa automatiza a organização, o processamento estatístico e a geração do relatório.

## 3. Estruturando os dados com a linguagem C

Antes de processar informações, precisamos definir como elas serão representadas na memória.

A linguagem C oferece estruturas (`struct`) que permitem agrupar diferentes campos relacionados.

No Electric Reports, a estrutura `MedicaoEletrica` organiza os parâmetros de uma medição:

```c
typedef struct {
    float tensao_l1_l2;
    float tensao_l2_l3;
    float tensao_l3_l1;
    float corrente_fase[3];
    float resistencia[3];
    float potencia[3];
    float energia[3];
    float frequencia[3];
} MedicaoEletrica;
```

Essa estrutura reúne diferentes grandezas elétricas em uma única representação.

Observe duas características:

- As tensões entre fases são armazenadas em campos específicos.
- Corrente, resistência, potência, energia e frequência utilizam vetores para representar os valores das três fases.

Essa organização torna os dados mais fáceis de manipular e permite que diferentes módulos trabalhem com uma representação comum.

Em sistemas de engenharia, definir corretamente o modelo dos dados é uma etapa importante. Uma estrutura inadequada pode dificultar cálculos, manutenção e expansão do software.

## 4. Aplicando análise estatística aos dados

Depois de organizar as medições, podemos extrair informações que ajudam a compreender o comportamento dos valores registrados.

O Electric Reports realiza análise estatística automática, incluindo:

- Média aritmética.
- Valor máximo.
- Valor mínimo.
- Variação total.

Observe os resultados de uma análise executada pelo Electric Reports:

```text
[ ANALYSIS ]
┌── ANALYSIS ─────────────────────────────────────────────────┐
│  Average Voltage             222.00           V             │
│  Maximum Voltage             224.00           V             │
│  Minimum Voltage             219.00           V             │
│  Variation                     5.00           V             │
└─────────────────────────────────────────────────────────────┘
```
![Análise estatística de tensão e corrente no Electric Reports](/images/articles/electric-reports-analise-tensao-corrente.png)

*Figura 1 — Resultados estatísticos de tensão e corrente processados pelo Electric Reports.*

![Análise de resistência, potência e energia no Electric Reports](/images/articles/electric-reports-analise-resistencia-potencia-energia.png)

*Figura 2 — Processamento estatístico das grandezas de resistência, potência e energia.*

A média aritmética é calculada pela soma dos valores dividida pela quantidade de medições:

\[
\bar{x} = \frac{224+223+219}{3}
\]

\[
\bar{x} = 222\ V
\]

Também podemos identificar:

- Máximo: 224 V.
- Mínimo: 219 V.
- Variação: 5 V.

A variação total é obtida pela diferença entre o maior e o menor valor:

\[
\Delta = x_{\max} - x_{\min}
\]

Esses indicadores não substituem uma análise de engenharia completa, mas ajudam a organizar os resultados e identificar pontos que merecem investigação.

É importante lembrar que a interpretação técnica depende do contexto, das condições de medição, dos instrumentos utilizados e dos critérios aplicáveis à instalação.

## 5. Automatizando a geração de relatórios

O processamento só entrega seu valor completo quando os resultados podem ser consultados e utilizados.

No Electric Reports, a saída é apresentada diretamente no terminal, com tabelas ASCII, identificação do relatório e organização das informações.

![Registro de medições no Electric Reports](/images/articles/electric-reports-registro-medicoes.png)

*Figura 3 — Registro das medições e identificação do relatório técnico EL-2026-0001.*

Um relatório pode conter:

- Identificação da aplicação.
- Versão do sistema.
- Identificador único do relatório.
- Tipo de rede.
- Tensão nominal.
- Frequência nominal.
- Data e horário.
- Indicadores estatísticos.

O projeto utiliza identificadores no formato:

```text
EL-YYYY-NNNN
```

![Análise de frequência e conclusão do processamento no Electric Reports](/images/articles/electric-reports-analise-frequencia-concluida.png)

*Figura 4 — Análise de frequência e indicação de processamento concluído.*

### Exemplo de relatório consolidado

Para demonstrar o resultado do processamento, podemos observar uma execução completa do Electric Reports, identificada pelo relatório **EL-2026-0001**.

A aplicação recebeu medições de uma rede trifásica configurada com tensão nominal de 220 V e frequência nominal de 60 Hz.

A partir dos valores informados, o sistema processou seis grupos de grandezas elétricas:

| Parâmetro | Média | Máximo | Mínimo | Variação |
|---|---:|---:|---:|---:|
| Tensão (V) | 222,00 | 224,00 | 219,00 | 5,00 |
| Corrente (A) | 34,00 | 35,00 | 33,00 | 2,00 |
| Resistência (Ω) | 14,00 | 15,00 | 13,00 | 2,00 |
| Potência (W) | 1.346,67 | 1.400,00 | 1.290,00 | 110,00 |
| Energia (Wh) | 1.816,67 | 1.900,00 | 1.750,00 | 150,00 |
| Frequência (Hz) | 59,00 | 60,00 | 58,00 | 2,00 |

Os resultados são organizados automaticamente pelo programa, permitindo consultar os indicadores estatísticos de diferentes parâmetros em uma única execução.

Ao final do processamento, o sistema apresenta os seguintes estados:

- **Measurement state:** RECORDED
- **Analysis state:** COMPLETED

Esse resultado demonstra a integração entre entrada de dados, organização das medições, processamento estatístico e geração de informações estruturadas.

É importante observar que os indicadores apresentados representam os resultados matemáticos das medições registradas. Uma avaliação sobre conformidade elétrica ou condições de funcionamento exige critérios técnicos adicionais, limites de referência e análise do contexto da instalação.

A apresentação estruturada permite consultar e copiar os resultados, facilitando sua incorporação à documentação técnica.

O objetivo da automação não é apenas realizar cálculos mais rapidamente. É também estabelecer um padrão para a apresentação das informações.

## 6. Uma arquitetura modular facilita a evolução

Um projeto de processamento de dados não deve concentrar todas as operações em um único arquivo.

No Electric Reports, o código é organizado em diretórios separados:

```text
electric-reports/
├── bin/
├── build/
├── include/
├── src/
├── scripts/
├── REPORTS/
└── Makefile
```

O diretório `include/` contém os arquivos de cabeçalho, responsáveis por declarar interfaces e estruturas.

O diretório `src/` concentra as implementações dos módulos.

Entre os módulos estão componentes relacionados a cálculos, medições, corrente, energia, frequência, potência, resistência e geração de relatórios.

O `Makefile` automatiza a compilação e a ligação dos componentes.

Essa organização apresenta algumas vantagens:

1. Separação de responsabilidades.
2. Melhor manutenção do código.
3. Reutilização de componentes.
4. Compilação padronizada.
5. Facilidade para incorporar novas funcionalidades.

A modularidade também permite que futuras integrações sejam desenvolvidas sem misturar aquisição de dados, cálculos e apresentação dos resultados.

## 7. Automatizando a compilação no Linux

A automação não precisa estar restrita ao processamento dos dados.

O próprio processo de desenvolvimento pode ser automatizado.

Em projetos C, o `Makefile` permite centralizar as regras de compilação, reduzindo a necessidade de executar manualmente uma sequência de comandos do compilador.

No Electric Reports, o projeto pode ser iniciado pelo script:

```bash
./scripts/start.sh
```

![Inicialização e configuração do Electric Reports](/images/articles/electric-reports-inicializacao-configuracao.png)

*Figura 5 — Inicialização do Electric Reports e seleção dos parâmetros nominais da rede.*

Também é possível executar diretamente o binário, quando já compilado:

```bash
./bin/electric_reports
```

Para limpar os arquivos gerados durante a compilação:

```bash
make clean
```

Esse tipo de automação ajuda a padronizar a execução e torna o processo mais simples de reproduzir em diferentes sessões de trabalho.

## 8. Limitações e possibilidades de evolução

É importante distinguir o que uma aplicação já realiza daquilo que ainda pode ser implementado.

Na versão 0.5 do Electric Reports, a coleta é realizada com instrumentos físicos em campo, mas a entrada dos valores no programa acontece manualmente pelo terminal.

O processamento estatístico e a geração do relatório são automatizados; a aquisição direta dos dados pelos instrumentos ainda não faz parte dessa versão.

Essa distinção é importante porque automação de processamento não significa necessariamente aquisição automática.

A arquitetura do projeto permite estudar possibilidades futuras, como:

- Comunicação serial com microcontroladores.
- Integração com ESP32 ou Arduino.
- Aquisição automatizada de medições.
- Telemetria em tempo real.
- Armazenamento estruturado de históricos.
- Integração com interfaces de visualização.

Essas possibilidades representam caminhos de evolução, não funcionalidades que devam ser atribuídas à versão atual.

Uma boa arquitetura deve permitir crescer sem comprometer a confiabilidade do que já funciona.

## 9. O que esse projeto demonstra na prática?

O Electric Reports demonstra como conhecimentos de engenharia e programação podem ser combinados para resolver um problema concreto.

O projeto reúne:

| Área | Aplicação |
|---|---|
| Engenharia elétrica | Representação de grandezas e medições trifásicas |
| Processamento de dados | Organização e análise de valores |
| Estatística | Média, máximo, mínimo e variação |
| Programação | Implementação modular em C |
| Linux | Compilação e execução no terminal |
| Automação | Processamento e geração padronizada de relatórios |

O resultado é uma ferramenta que transforma dados coletados em campo em informações organizadas para consulta e documentação técnica.

O código-fonte está disponível no GitHub:

**Electric Reports:** [github.com/rafahalav/electric-reports](https://github.com/rafahalav/electric-reports)

## Conclusão

Dados isolados possuem valor limitado quando não são organizados e interpretados corretamente.

A combinação entre programação, processamento estatístico e automação permite transformar medições em informações mais úteis, consistentes e fáceis de consultar.

O Electric Reports é um exemplo prático dessa abordagem: uma aplicação em C que recebe medições elétricas, organiza parâmetros, executa análises estatísticas e apresenta os resultados em relatórios técnicos.

Mais do que automatizar cálculos, o projeto demonstra como estruturar um fluxo de trabalho que conecta a realidade do campo ao processamento computacional.

**A automação começa quando tarefas repetitivas deixam de depender exclusivamente de operações manuais e passam a seguir processos claros, reproduzíveis e verificáveis.**
