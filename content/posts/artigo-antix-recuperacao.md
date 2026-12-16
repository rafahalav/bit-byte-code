+++
title = "Recuperação de acesso ao antiX Linux usando Kali Live USB"
date = 2026-12-16
cover = "/images/articles/antix-recuperacao-capa.png"
draft = false
description = "Esqueci o login e o hostname de um PC antigo com antiX Linux — a senha, por incrível que pareça, eu lembrava. Em vez de formatar, bootei um Kali Live com persistência pelo Ventoy, identifiquei a partição e recuperei hostname e usuário lendo o próprio sistema instalado."
categories = ["Engenharia e Infraestrutura"]
tags = ["Linux", "antiX", "Kali Linux", "Recuperação de Sistemas", "Chroot", "Ventoy", "Administração de Sistemas", "Laboratório"]
+++

# Recuperação de acesso ao antiX Linux usando Kali Live USB

Eu estava preparando um computador antigo para virar estação de acesso
SSH ao meu servidor FreeBSD, o HubBSD, quando esbarrei num problema
clássico de bancada: o acesso à instalação existente do antiX Linux
tinha sido perdido. Hostname esquecido, login esquecido. A senha,
por incrível que pareça, eu lembrava — faltava saber de qual usuário
ela era.

A saída fácil seria formatar e reinstalar. A saída certa — e a que
ensina — foi recuperar. Com um pendrive Kali Linux Live, identifiquei
a partição e li as informações do próprio sistema instalado,
preservando arquivos e configuração. Nem precisei redefinir senha:
identificado o usuário, a que eu lembrava abriu a porta.

Este artigo registra o procedimento completo. Não é pauta inventada:
é um recurso técnico aplicado a uma situação real, com êxito — e com
fotos.

## 01. O ambiente: quatro sistemas, quatro papéis

O laboratório onde isso aconteceu não roda um sistema só. Cada um tem
um papel, e nenhum é pago:

- **Kali Linux** — a ferramenta de recuperação, num pendrive Live com
  persistência: o que eu uso nele continua gravado depois de sair,
  inclusive o histórico do terminal.
- **antiX Linux** — o sistema recuperado, instalado num PC Positivo
  antigo, que vai virar estação de acesso.
- **FreeBSD** — o servidor HubBSD, destino do SSH e razão de toda a
  preparação.
- **MX Linux** — minha estação principal de gerenciamento, de onde já
  administro o laboratório.

| Componente | Identificação |
|---|---|
| Computador | Positivo POS-MIG31AG |
| Plataforma | Intel G31 / ICH7 (2007) |
| Memória | 2 GB de RAM |
| Sistema instalado | antiX Linux |
| Sistema auxiliar | Kali Linux 2026.2 Live |
| Mídia de inicialização | Pendrive USB via Ventoy |
| Partição identificada | `/dev/sda2` |
| Sistema de arquivos | ext4 |

Esse PC já tinha passado por manutenção minha: limpeza profunda, um
módulo de RAM a mais e a instalação do antiX, que é justamente a
distribuição feita para esse hardware. O que faltava era voltar a
entrar nele.

## 02. Inicialização pelo Kali Linux Live

O primeiro passo foi conectar o pendrive e selecionar o dispositivo
USB no menu de boot da máquina. No Ventoy, a ISO do Kali estava ao
lado do MemTest — o kit de bancada de sempre.

![Menu do Ventoy com a ISO do Kali Linux selecionada](/images/articles/antix-01-ventoy-kali.png)

***Figura 1:** Seleção da ISO do Kali Linux no Ventoy.*

No menu do Kali, o caminho é o modo Live com persistência em USB —
não foi necessário instalar nada. Todo o procedimento aconteceu a
partir do ambiente Live, sem tocar na instalação do disco até o
momento certo.

![Menu de inicialização do Kali Linux em modo BIOS](/images/articles/antix-02-menu-kali-live.jpg)

***Figura 2:** Menu do Kali Linux Live em modo BIOS.*

## 03. Identificação da instalação do antiX

Com a área de trabalho do Kali carregada, a partição do antiX já
aparecia como ícone no desktop, com o rótulo dela. Mesmo assim,
identificação de disco se faz no terminal, com evidência:

```bash
lsblk -f
```

O comando apresenta dispositivos, partições, sistemas de arquivos,
UUIDs e rótulos. A análise apontou a partição raiz da instalação:

- **Dispositivo:** `/dev/sda2`
- **Sistema de arquivos:** ext4
- **Rótulo:** `rootantiX26`

![Área de trabalho do Kali com o ícone da partição do antiX](/images/articles/antix-03-desktop-kali.jpg)

***Figura 3:** Desktop do Kali Live; à esquerda, o ícone da partição do antiX já visível.*

## 04. Montagem somente leitura: primeiro olhar, depois mexer

Para consultar os arquivos da instalação sem alterar nada, criei o
ponto de montagem e montei a partição em modo somente leitura:

```bash
sudo mkdir -p /mnt/antix
sudo mount -o ro,noload /dev/sda2 /mnt/antix
```

Os parâmetros têm motivo:

- `ro` — montagem somente para leitura;
- `noload` — evita a reprodução do journal do ext4 durante a
  montagem.

Essa é a parte prudente do procedimento: primeiro só olhar. Nenhuma
escrita acontece na partição enquanto eu ainda estou diagnosticando.

## 05. Recuperação do hostname

Com a partição montada, o hostname da instalação estava onde sempre
esteve: no arquivo que o guarda.

```bash
cat /mnt/antix/etc/hostname
```

Resultado:

```text
antix-linux
```

Hostname recuperado: **antix-linux**.

## 06. Identificação do usuário

O próximo objetivo era descobrir a conta de usuário existente. O
diretório `/home` da instalação responde:

```bash
ls /mnt/antix/home
```

![Terminal do Kali mostrando o conteúdo de /mnt/antix/home](/images/articles/antix-06-terminal-ls-home.png)

***Figura 4:** O `ls` no `/home` da instalação revela o usuário: `rafa_antix`.*

Usuário identificado: **rafa_antix**.

## 07. E se a senha também tivesse sido esquecida?

No meu caso, não foi preciso ir além: identificado o usuário
`rafa_antix`, a senha que eu lembrava funcionou. Nenhuma escrita foi
feita na partição — todo o procedimento ficou no somente leitura.

Mas vale registrar, para fins didáticos, o passo seguinte, para quem
esquecer também a senha. Ele exige sair do somente leitura, remontando
a partição em leitura/escrita:

```bash
sudo mount -o remount,rw /mnt/antix
```

E então o `chroot` executa o `passwd` dentro do ambiente da instalação
original — o processo passa a enxergar `/mnt/antix` como raiz do
sistema, e a senha alterada é a do antiX, não a do Kali:

```bash
sudo chroot /mnt/antix passwd rafa_antix
```

O terminal pede a nova senha e a confirmação. Um detalhe que assusta
quem está começando: ao digitar a senha, nenhum caractere aparece na
tela. É o comportamento normal — a senha está sendo digitada, só não
é exibida.

Reforçando: esse passo é o recurso para quando a senha também se
perde. Aqui, ele ficou só no registro.

## 08. O retorno: login e desktop

Desmontada a partição e reiniciada a máquina pelo disco, o antiX
voltou a pedir login — agora com credencial conhecida. A sessão
`zzz-icewm`, leve como o hardware pede, abriu o desktop de volta.

![Área de trabalho do antiX recuperado](/images/articles/antix-05-desktop-antix.png)

***Figura 5:** O desktop do antiX de volta, rodando no hardware antigo.*

## 09. Resultado do laboratório

| Informação | Resultado |
|---|---|
| Distribuição | antiX Linux |
| Hostname | `antix-linux` |
| Usuário | `rafa_antix` |
| Partição | `/dev/sda2` |
| Sistema de arquivos | ext4 |
| Senha do usuário | Lembrada; não precisou redefinir |
| Reinstalação | Não foi necessária |

## 10. A lição de segurança

Vale registrar o outro lado do episódio: o mesmo procedimento que me
devolveu o acesso funcionaria para qualquer pessoa com acesso físico
à máquina e um pendrive bootável. Num sistema sem criptografia de
disco, a senha de login protege a sessão, não os dados — quem boota
por outra mídia lê a partição e pode redefinir a credencial —
exatamente o passo didático registrado na seção 07.

Isso não é defeito do antiX; é o desenho de qualquer Linux ou BSD sem
criptografia, inclusive o meu HubBSD. A conclusão prática é simples:
onde o dado importa, criptografia de disco e credenciais guardadas em
lugar seguro deixam de ser opcionais. Senha de BIOS e ordem de boot
travada são barreiras fracas diante de acesso físico prolongado.

## 11. Conhecimentos aplicados

- Inicialização de sistemas por dispositivos USB, com Ventoy.
- Operação de distribuição Linux em modo Live com persistência.
- Identificação de discos e partições com `lsblk`.
- Montagem de sistemas de arquivos, primeiro somente leitura.
- Consulta de arquivos de configuração da instalação.
- Estrutura de diretórios Linux: `/etc/hostname`, `/home`.
- Utilização de `chroot` para operar dentro da instalação original.
- Administração de contas; redefinição de senha via `chroot` como
  recurso registrado para quando ela também se perde.

## 12. Próxima etapa: SSH no servidor FreeBSD

Com o computador recuperado, o próximo objetivo é usá-lo como estação
de acesso remoto ao HubBSD. Ele é a máquina separada na rede local que
permite provar o login por chave SSH antes de fechar o acesso por
senha no servidor — o desenho seguro que o laboratório exige.

O comando básico será:

```bash
ssh rafa@IP_DO_SERVIDOR
```

A conexão depende do serviço SSH habilitado e acessível no FreeBSD —
e é exatamente essa a próxima etapa do Nível 2 do laboratório.

## 13. Conclusão

O que parecia só um esquecimento de credenciais virou um laboratório
completo de administração Linux. O sistema Live demonstrou, na
prática, que diagnosticar e recuperar vem antes de formatar: montar
somente leitura, identificar a partição pelo rótulo, ler hostname e
usuário dos arquivos do próprio sistema. No fim, nem escrita foi
necessária: a senha lembrada abriu a porta do usuário certo.

Mais importante do que recuperar o acesso foi compreender o processo.
E o PC antigo, que muitos dariam como descartado, segue em serviço: limpo,
com memória, antiX recuperado e prestes a virar estação SSH de um
servidor FreeBSD. Infraestrutura livre, de baixo orçamento, funcionando
na bancada — com foto para provar.

*Bit Byte Code — Tecnologia, computação e inteligência artificial.*
