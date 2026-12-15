+++
title = "Meu laboratório FreeBSD: do zero à primeira jail"
date = 2026-12-15
cover = "/images/articles/freebsd-laboratorio-capa.png"
draft = false
description = "Baixei a ISO, verifiquei o checksum, criei e configurei a VM, instalei o FreeBSD 15.1, montei o desktop, pratiquei ZFS, criei minha primeira jail com nginx e fechei com SSH. O caminho completo, com os tropeços incluídos."
categories = ["Engenharia e Infraestrutura"]
tags = ["FreeBSD", "BSD", "ZFS", "Jails", "VirtualBox", "Window Maker", "Servidores", "Laboratório"]
+++

# Meu laboratório FreeBSD: do zero à primeira jail

Eu queria aprender BSD sem arriscar minha máquina de trabalho. A ideia
inicial era simples: um NomadBSD persistente em pendrive. A pesquisa
mudou o plano — e essa foi a primeira lição do laboratório: **verificar
antes de supor**.

Em dois dias, o caminho foi completo: baixar a ISO, verificar a
integridade, criar e configurar a máquina virtual, instalar o sistema,
montar um desktop com identidade própria, organizar o espaço de
estudos, praticar ZFS, criar uma jail, subir um servidor web dentro
dela e, no fim, conectar tudo via SSH. Este artigo conta cada etapa —
inclusive os tropeços, porque foi neles que eu mais aprendi.

## 01. A escolha: por que FreeBSD, por que VM

O NomadBSD atual, versão 141R-20240711, é baseado no FreeBSD 14.1, que
saiu de suporte em 31 de março de 2025. Para estudar, serve. Como
sistema principal com dados sensíveis, não.

O GhostBSD, alternativa com desktop pronto, pede 8 GB de RAM só para a
máquina virtual. Meu notebook tem 8 GB no total. Descartado por
aritmética.

O MidnightBSD também ficou fora: as restrições anunciadas pelo projeto
para residentes no Brasil e a falta de um caminho claro para comprovar a
elegibilidade de uso tornaram a opção pouco prática para o laboratório.

A decisão foi o **FreeBSD 15.1 no VirtualBox**, com o MX Linux como
hospedeiro. A vantagem da VM sobre o pendrive é prática: velocidade do
disco interno, snapshots da máquina inteira e nenhum desgaste de flash.
O pendrive de 32 GB USB 2.0 ficou como plano futuro de laboratório
portátil, ciente do limite da base antiga do NomadBSD.

**Nota sobre a versão:** o laboratório foi construído com o FreeBSD 15.1-RELEASE,
versão utilizada durante os testes e a configuração do ambiente. O FreeBSD 15.2-RELEASE
foi lançado oficialmente em 15 de dezembro de 2026, mesma data de publicação deste relato.

## 02. Baixando a ISO e verificando a integridade

Antes de instalar qualquer sistema, o básico que muita gente pula:
conferir se o arquivo baixado é o arquivo certo.

Baixei a `FreeBSD-15.1-RELEASE-amd64-disc1.iso` e o arquivo de
checksums `CHECKSUM.SHA256-FreeBSD-15.1-RELEASE-amd64`, e verifiquei:

```bash
sha256sum -c CHECKSUM.SHA256-FreeBSD-15.1-RELEASE-amd64
```

Resultado: `FreeBSD-15.1-RELEASE-amd64-disc1.iso: OK`. ISO íntegra,
sem surpresa no meio da instalação. São trinta segundos que evitam
horas de diagnóstico errado depois.

## 03. Criando e configurando a máquina virtual

A VM `FreeBSD-15.1-estudo` foi dimensionada para o meu hardware, não
para o hardware dos tutoriais:

- **4 GB de RAM** e **2 núcleos** — metade da máquina, sem sufocar o
  hospedeiro
- **Disco virtual dinâmico de 32 GB** — cresce conforme o uso
- **Firmware EFI**
- **Vídeo VBoxSVGA com 128 MB**, aceleração 3D desligada — o próprio
  pacote de Guest Additions do FreeBSD recomenda assim
- **Rede NAT** com adaptador Intel PRO/1000 MT Desktop, que o FreeBSD
  reconhece como `em0`
- **Mouse USB Tablet**, para o ponteiro entrar e sair da VM sem ficar
  preso

Nada disso é detalhe cosmético: cada escolha evita um problema
conhecido. VM mal dimensionada é a primeira causa de "esse sistema é
lento" — quando o problema nunca foi o sistema.

## 04. A instalação e os tropeços

O instalador do FreeBSD é texto puro, dirigido por teclado: setas,
Tab, Espaço e Enter. Sem mouse, sem assistente gráfico. Escolhi
particionamento automático com **ZFS**, pool `zroot`, swap de 2 GB e
sem criptografia — é um laboratório, não um cofre. Os pacotes vieram
da internet, não da mídia de instalação.

Nas opções de hardening, marquei as proteções de laboratório —
ocultar processos de outros usuários, limpar o `/tmp` no boot,
desativar sendmail e syslogd, entre outras — e deixei duas
desmarcadas de propósito: `proc_debug`, para poder depurar enquanto
estudo, e `secure_console`, para manter aberta a porta de recuperação
em single-user mode. Essa segunda escolha me salvou no dia seguinte.

Os tropeços vieram em sequência:

**Instalei o sistema duas vezes.** A VM reiniciou e caiu de volta na
tela de instalação. O motivo: a ISO continuava anexada e o boot pegava
o DVD antes do disco. A correção não era reinstalar — era remover a
ISO pelo menu Devices e resetar. Lição: quando o sintoma se repete,
o problema costuma estar fora do lugar onde você está procurando.

**Não consegui entrar com a senha de root.** Recuperei em single-user
mode, redefinindo a senha — exatamente a porta que o `secure_console`
desmarcado tinha deixado aberta. Decisão de configuração tomada na
instalação virou recuperação no dia seguinte.

**A VM não estava registrada no VirtualBox.** Ela existia em disco,
funcionava, mas não aparecia na lista. Registro feito, boot ajustado
para disco primeiro, e o primeiro snapshot tirado com o sistema limpo:
`base-instalada`. Ponto de retorno número um.

O sistema que subiu foi o **FreeBSD 15.1-RELEASE-p8**, com o pool
`zroot` ONLINE e zero erros. A partir daqui, cada experimento teria
rede de segurança.

## 05. Desktop: do Xfce ao Window Maker

O FreeBSD não traz desktop: a base é só o sistema, e a interface é
escolha de quem instala. Comecei pelo caminho conhecido:

```bash
pkg install xorg xfce virtualbox-ose-additions-72 doas
```

Depois, a configuração manual que nenhum instalador automático
mostra: habilitar `dbus`, `vboxguest` e `vboxservice` no `rc.conf`,
montar o `/proc` no `fstab`, escrever a regra do `doas` — `permit
:wheel`, porque a opção `persist` é ignorada no FreeBSD — e criar o
`~/.xinitrc` com o `VBoxClient-all`. Errei digitação, corrigi,
reiniciei e rodei `startx`. O Xfce subiu, igual ao que eu conhecia do
Arch Linux.

Mas eu queria cara de BSD. O **Window Maker** é o clássico descendente
do NeXTSTEP: doca lateral, clip de áreas de trabalho e nenhuma
concessão ao desktop moderno. Instalei, troquei o `.xinitrc` — guardando
o do Xfce para voltar quando quiser — e aprendi na prática que
`startx` só roda do console, não de dentro de outro desktop.

Um aviso honesto: as capturas bonitas que circulam por aí são de
desktops **customizados**. O padrão do Window Maker é um degradê azul
vazio. Desktop de verdade se constrói — e foi o que eu fiz.

## 06. Identidade visual: o BSD_HUB

Criei um banner próprio para o laboratório, o **BSD_HUB**: primeiro em
azul-petróleo e amarelo, com faixa branca e listras, a partir de uma
paleta que eu tinha guardado. Depois gerei uma segunda versão
vermelha, combinando com a identidade do FreeBSD. Tema de janelas
acompanhando — título vermelho, barra de redimensionamento amarela —,
doca escura para contrastar com o banner claro, ícones Numix com
pastas laranja no Thunar e um script, `tema-bsdhub.sh`, para alternar
entre os dois temas com um comando.

Transferir os arquivos para dentro da VM já foi uma lição: arrastar e
soltar não funcionou, pasta compartilhada também não. O que funcionou
foi servir a pasta no hospedeiro com um servidor HTTP simples e baixar
de dentro da VM com `fetch`, apontando para o gateway do NAT,
`10.0.2.2`. Guarde esse endereço: ele volta no fim do artigo.

Duas lições de persistência, aprendidas do jeito difícil:

- Papel de parede só sobrevive ao reboot com `wmsetbg -s -u`, que grava
  o `WorkspaceBack` nas preferências. Sem o `-u`, é só para a sessão.
- Tema de ícones GTK dentro do Window Maker precisa do `xfsettingsd`
  rodando na inicialização — e da propriedade gravada no xfconf —
  senão, some no próximo login.

Também configurei o teclado ABNT2 no `.xinitrc`, captura de tela na
tecla PrtSc com `scrot` e `xbindkeys`, relógio na doca com `wmclock` e
o navegador **Falkon** — leve o bastante para a VM, completo o
bastante para a web moderna. Escolhi ele em vez do LibreWolf pelo peso:
privacidade é importante, mas laboratório que engasga não ensina nada.

![Desktop Window Maker com o tema azul do BSD_HUB](/images/articles/freebsd-desktop-azul.png)
***Figura 1:** Window Maker com o primeiro tema do BSD_HUB, em azul-petróleo e amarelo.*

![Desktop Window Maker com o tema vermelho do BSD_HUB](/images/articles/freebsd-desktop-vermelho.png)
***Figura 2:** O mesmo desktop com o tema vermelho, combinando com a identidade do FreeBSD.*

Com o desktop pronto e persistente após reboot, snapshot
`desktop-pronto`. Depois, com o tema vermelho fechado, outro:
`tema-vermelho`. Cada estado bom vira ponto de retorno.

## 07. Organização: o bsd_hub

Laboratório sem organização vira depósito. Montei o `~/bsd_hub` por
domínio técnico, espelhando a estrutura que já uso no Linux:

```
~/bsd_hub
├── 00_sistema_base
├── 01_estudos
├── 02_redes_e_servicos
├── 03_zfs_e_jails
├── 04_desktop_e_janelas
├── 05_logs_e_relatorios
├── 06_scripts_e_automacao
└── 07_projetos
```

Cada domínio guarda suas notas em markdown: comandos de update,
comandos essenciais, redes e serviços, ZFS e snapshots. Um script gera
relatórios do sistema — data, kernel, uptime, disco, estado do pool,
quantidade de pacotes — e os prints de tela caem em
`05_logs_e_relatorios`. É esse material que alimenta este artigo.

Um tropeço pequeno e instrutivo: tentei criar as pastas com expansão
de chaves, `{00_sistema_base,01_estudos,...}`, hábito do bash. O shell
padrão do FreeBSD é o `sh`, que não faz essa expansão — criou uma pasta
literal com o nome inteiro. Cada sistema tem seu shell, e o hábito de
um vira erro no outro.

![Thunar mostrando a estrutura do bsd_hub](/images/articles/freebsd-bsd-hub.png)
***Figura 3:** O bsd_hub no Thunar, com as pastas por domínio técnico e os ícones Numix.*

## 08. Atualização: pacotes e sistema base são coisas separadas

Quem vem do Linux espera um comando único de atualização. No FreeBSD,
não existe equivalente ao `pacman -Syu`: **pacotes** e **sistema base**
atualizam por caminhos separados.

```bash
doas pkg update
doas pkg upgrade
doas pkg audit -F
```

O `pkg audit` merece destaque: ele cruza os pacotes instalados com a
base de vulnerabilidades conhecidas. Rodar isso de tempos em tempos é
higiene de servidor, não paranoia.

## 09. ZFS na prática

Minha home é um dataset próprio, `zroot/home/rafa`. O experimento foi
direto:

1. Criei um arquivo com o texto "antes do snapshot".
2. Tirei um snapshot do dataset.
3. Sobrescrevi o arquivo com outro conteúdo.
4. Li a versão original direto de `~/.zfs/snapshot/`.

Funcionou. E o snapshot de teste da home ocupava só **56K** — ele
guarda apenas o que mudou, não uma cópia do dataset. Depois do teste,
apaguei esse snapshot: snapshot esquecido segura espaço sem você
perceber. O snapshot da jail, que ficou como ponto de retorno,
aparece na figura com 296K.

A distinção que importa: o snapshot do ZFS guarda o estado de um
dataset **dentro** da VM, para recuperar arquivos ou voltar aquele
pedaço do sistema; o do VirtualBox guarda o estado da máquina
virtual como um todo, para voltar a VM inteira a um ponto anterior.
Uso os dois, em camadas — lembrando que nenhum dos dois substitui
backup fora da máquina.

![Terminal do laboratório FreeBSD](/images/articles/freebsd-terminal.png)
***Figura 4:** Terminal da VM com o pool ZFS saudável, a jail em execução e o snapshot da jail, de 296K.*

## 10. A primeira jail

Jail é o container original do FreeBSD, anterior ao Docker em mais de
uma década: um sistema isolado dentro do sistema, compartilhando o
kernel, sem hypervisor.

A construção foi manual:

- Dataset próprio: `zroot/jails/lab`, montado em `/usr/jails/lab`.
- Base instalada com `bsdinstall jail`, pelo método tradicional de
  Distribution Sets — o método Packages ainda é prévia tecnológica.
- Um `/etc/jail.conf` enxuto: rede herdada da VM com `ip4 = inherit`,
  `mount.devfs` e `persist`.
- `jail_enable=YES` para subir no boot.

O tropeço: o cadastro do usuário falhou no instalador porque o grupo
`rafa` não existia dentro da jail. A correção foi um comando só,
`pw useradd` — bem melhor que repetir o questionário inteiro do
`adduser`. Retrabalho repetido é sinal de ferramenta errada para a
tarefa.

A jail `lab` sobe no boot da VM, eu entro nela com `jexec` e o estado
pronto está fotografado no snapshot `zroot/jails/lab@pronta`.

## 11. Um serviço de verdade: nginx na jail

Para fechar a arquitetura, instalei o **nginx dentro da jail** e servi
uma página com a identidade do laboratório. O `pkg` da jail é
independente do da VM: bootstrapping próprio, repositórios próprios,
pacotes próprios. O acesso é pelo Falkon da própria VM, em
`127.0.0.1` — sem redirecionamento da porta 80, o nginx só responde
dentro da própria VM.

A primeira página era uma linha só. Sem conteúdo, sem identidade.
Substituí por uma página completa do BSD_HUB, nas cores do tema
vermelho, contando o que foi construído ali dentro.

Um detalhe que me pegou: `/usr/local/www/nginx` é um link simbólico
para `nginx-dist`. Dentro da jail, ele resolve certo; de fora, aponta
para a VM, onde o caminho não existe. Link simbólico absoluto muda de
significado conforme o sistema que o lê — exatamente o tipo de coisa
que só se aprende fazendo.

![Página do BSD_HUB servida pela jail, aberta no Falkon](/images/articles/freebsd-nginx-jail.png)
***Figura 5:** Página servida pelo nginx dentro da jail lab, acessada pelo Falkon da VM.*

## 12. Senhas: o laboratório virou servidor

Quando percebi que o laboratório tinha virado um servidor — com
serviço rodando, contas próprias e rede —, percebi também que as
senhas fracas do começo não combinavam mais com ele. São quatro
contas: usuário e root na VM, usuário e root na jail.

Fortaleci as senhas, diferentes entre si, e anotei identificadas. O
risco imediato era pouco provável, com a VM em NAT. Mas hábito se constrói
antes da necessidade: o dia em que um serviço for exposto, a senha
fraca esquecida é a porta aberta.

## 13. A luta final: tirar os prints da VM

Os prints deste artigo nasceram dentro da VM, capturados com PrtSc e
cortados no mtpaint — seleção e Delete, sem precisar do GIMP, com o
qual eu tenho dificuldade. Nomeei cada um, organizei na pasta de
relatórios... e travei na fronteira: como levar as imagens para o
projeto do site, no hospedeiro?

Copiar no gerenciador de arquivos copia o caminho, não a imagem. A
área de transferência entre VM e hospedeiro só leva texto. Pasta
compartilhada e arrastar-e-soltar já tinham falhado. O pendrive USB
exigiu adicionar meu usuário ao grupo `vboxusers`, reiniciar o
notebook, entregar o dispositivo à VM — e mesmo assim montou como
somente leitura e desconectou no meio do caminho.

A solução foi a profissional: **SSH**. Serviço ligado na VM,
redirecionamento de porta no VirtualBox — host 2222 para guest 22,
criado pela linha de comando quando a interface gráfica não salvou a
regra — e, do hospedeiro:

```bash
ssh -p 2222 rafa@127.0.0.1
scp -P 2222 'rafa@127.0.0.1:~/bsd_hub/05_logs_e_relatorios/freebsd-*.png' ~/Downloads/
```

Um comando, cinco prints transferidos. E o canal fica: terminal da VM
direto no hospedeiro, transferência de arquivo para sempre, sem
pendrive, sem ginástica. Era para ter sido o primeiro passo, não o
último.

## 14. Isso é arquitetura ou gambiarra?

Sistema dentro de sistema, dentro de sistema pode parecer improviso.
Não é: é **defesa em profundidade**, o mesmo desenho usado em produção.

- O NAT não expõe a VM diretamente: sem redirecionamento de porta.
- A VM isola o laboratório do meu sistema principal.
- A jail reduz o impacto de um eventual comprometimento do nginx.
- Usuário sem privilégio e `doas` para elevação explícita.
- Snapshots em dois níveis para recuperação rápida.
- SSH como único canal de entrada, com senha forte.

Os limites honestos: a jail compartilha o kernel com a VM, herda o IP
dela em vez de ter rede própria, e snapshot não é backup — se o disco
morrer, os dois níveis vão juntos. O que separa laboratório de
produção são os próximos passos, não o desenho.

E o hardware? Meu notebook de 8 GB, com a VM usando 4 GB, aguenta o
laboratório com folga — porque jail é leve, compartilha o kernel, e o
nginx consome poucos megabytes. Modelo de IA grande local e serviço
público pesado ficam para a nuvem, quando fizer sentido. O que se
constrói aqui migra para uma VPS ou um mini PC no futuro, com os
mesmos comandos. Hardware se compra depois; a habilidade é o que está
sendo construído agora.

## 15. Lições

1. **Verificar antes de supor.** Versão, suporte, requisitos e
   checksum mudaram todas as decisões deste laboratório.
2. **Snapshot antes de experimento, sempre** — nos dois níveis.
3. **Configuração manual ensina** o que o instalador automático esconde.
4. **Identidade visual não é futilidade.** É o que transforma uma VM
   genérica no seu laboratório.
5. **Comando único e curto** vence questionário repetido.
6. **Canal de transferência se configura no começo**, não no fim. SSH
   primeiro, o resto depois.
7. **Senha forte quando vira servidor**, não quando vira problema.

## 16. Próximos passos

- Rede própria e firewall `pf` para as jails.
- Mais serviços, cada um na sua jail: git próprio, wiki de notas, uma
  API pequena.
- Backup externo de verdade, além dos snapshots.
- O NomadBSD em pendrive, como laboratório portátil — ciente do limite
  da base antiga.

O laboratório continua. E cada etapa vira conteúdo aqui no Bit Byte
Code, com print, relatório e tropeços incluídos.

*Bit-Byte Code — Tecnologia, computação e inteligência artificial.*
