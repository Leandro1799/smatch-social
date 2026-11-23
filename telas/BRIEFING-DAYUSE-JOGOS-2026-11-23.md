# Briefing de divulgação: Day Use e Jogos abertos (23/11/2026)

Para o marketing. Tudo aqui foi conferido no código do app (commit `ba4b0faf`, de 22/11/2026), no
arquivo de textos em português e nas telas da homologação. O que **não** foi conferido está dito
em cada item. Detalhe completo em [FUNCIONALIDADES.md](FUNCIONALIDADES.md) (seções 6, 10, 11 e 15).

Endereço base dos links: `https://app.smatchbeach.com`.

---

## A. Day Use

### 1. O que mudou desde 12/11

| | Em 12/11 | Agora |
|---|---|---|
| Quem aparece na aba Day use | Só a arena assinante que cadastrou um Day Use | A arena assinante **e todas as outras arenas da cidade** (sem cadastro no Smatch ou com cadastro grátis) |
| O que a arena sem plano mostra | Nada | **Sexta à noite, sábado e domingo**, com Manhã, Tarde e Noite, sem ninguém cadastrar nada (22/11) |
| O que o jogador faz | Abre o Day Use da arena e confirma presença | Além disso, toca no período direto na lista ou na página da arena para dizer "eu vou" e vê quantos vão (22/11) |
| Períodos | — | Seguem o horário do Google: período em que a arena está fechada não aparece (22/11) |
| Filtro | Lista do país inteiro | Filtra pela cidade ou "Perto de mim" (15/11) |
| Day Use da arena assinante | Com valor obrigatório | Valor opcional ("Valor na arena"); nome da arena no título; lista de confirmados com a categoria de cada pessoa (16 e 17/11) |
| Arena com aluguel de quadra | Não podia ter Day Use junto | Day Use e aluguel convivem (15/11) |

### 2. Passo a passo no app

**Jogador**
1. Barra de baixo › **Arenas** › **Day use**.
2. Escolha a cidade ou **Perto de mim**.
3. No alto ficam os Day Uses das arenas assinantes (card com data, horário e valor). Embaixo, o bloco **Day use do fim de semana nas arenas**.
4. Em cada arena, toque em **Manhã**, **Tarde** ou **Noite** no dia em que você vai. O número ao lado é quantos vão ("Manhã · 6"). Tocar de novo desmarca.
5. Toque na arena para abrir a página dela: **Quem vai** mostra os nomes para quem também marcou.
6. No Day Use de arena assinante: abra o card › **Vou nessa! Em qual período?** › **Manhã**, **Tarde** ou **Noite** › **N confirmados**. **Cancelar presença** desfaz.

**Arena assinante (Plano Arena ou Gestão)**
1. Menu do avatar › **Minha Arena** › **Day use**; ou Arenas › **Day use** › **Novo Day Use**.
2. Preencha **Arena**, **Título**, **Cidade**, **Data**, **Início**, **Fim**, **Valor (R$)**, **Extras** e **Descrição** › **Salvar**.
3. Acompanhe os confirmados no card e no detalhe (total, por categoria, por gênero, por período e os nomes).

**Arena sem plano:** não faz nada. Ela já aparece no bloco do fim de semana.

### 3. Para quem é, e quanto custa
- **Jogador:** grátis.
- **Arena sem plano:** grátis, automático. Não escolhe data, horário nem valor e não recebe a lista de quem marcou.
- **Arena assinante:** criar Day Use com data, horário, valor e lista de confirmados está no **Plano Arena (R$ 99,90 por mês)** e no Gestão.
- **Professor:** nada específico.

### 4. O que ainda NÃO faz
- **Não reserva e não cobra.** "Eu vou" é só um aviso para os outros jogadores. Preço e reserva são direto com a arena.
- **Não mostra preço** no day use do fim de semana.
- **Não manda push** e **não avisa os seguidores** da arena.
- **A arena sem cadastro não fica sabendo** de quem marcou.
- **Os nomes não são públicos:** todos veem o número; os nomes, só quem marcou naquela arena.
- **A arena assinante não entra no bloco do fim de semana** (só aparece com o Day Use que cadastra). Isso muda numa versão que ainda não está no ar.
- **Não tem botão de compartilhar** o day use do fim de semana.
- **O horário vem do Google:** ficha errada no Google mostra período errado até o administrador corrigir.
- **Não há uso real ainda:** até 22/11 ninguém tinha marcado "eu vou". Os números das telas são de demonstração.

### 5. Onde já está no ar
- **Web:** em produção desde 22/11/2026, segundo o registro dos PRs #146 a #151 (todos mesclados). Não abri a produção para conferir.
- **Android:** a página pública do Google Play mostra a versão **1.6**, atualizada em 17/11/2026 (lida em 23/11). O número do build não aparece na página; no código a 1.6 é o build 9.
- **iPhone:** a App Store mostra a versão **1.6**, publicada em 18/11/2026 (lida em 23/11). Não conferi o número do build.
- **Importante:** o app das lojas carrega o site ao vivo. A novidade aparece em **qualquer versão instalada**, sem atualizar o app. Conferido na configuração do app; não testado num celular.

### 6. Telas (pasta [`2026-11-23/`](2026-11-23/), 9:16 em 1080×1920, dados de demonstração)
- [`dayuse-lista`](2026-11-23/dayuse-lista.png) — bloco "Day use do fim de semana nas arenas", com os períodos e quantos vão.
- [`dayuse-lista-topo`](2026-11-23/dayuse-lista-topo.png) — a mesma tela do começo: abas, cidade e o Day Use de uma arena assinante.
- [`dayuse-detalhe-confirmados`](2026-11-23/dayuse-detalhe-confirmados.png) — Day Use da arena assinante: "Vou nessa! Em qual período?" e 14 confirmados.
- [`dayuse-fim-de-semana-quem-vai`](2026-11-23/dayuse-fim-de-semana-quem-vai.png) — página da arena: períodos do fim de semana e "Quem vai".
- [`dayuse-criar`](2026-11-23/dayuse-criar.png) — lado da arena: "Novo Day Use" preenchido.

### 7. Frase de benefício
- Jogador: **"quer saber se vai ter gente na arena no sábado? olha no app e marca que você vai"**
- Arena: **"minha arena aparece pra quem tá procurando onde jogar no fim de semana"**

### 8. Links diretos
| Tela | Link | Precisa de conta? |
|---|---|---|
| Lista de day use | `/arenas/explorar?tipo=dayuse` | Não (para marcar "eu vou", sim) |
| Página de uma arena sem plano | `/lugar/<id da arena>` | Não |
| Day Use de arena assinante | `/day-use/<id do day use>` | Não |
| Perfil de arena assinante | `/arena/<id da arena>` | Não |

- **Não use `/day-use`** (sem id): esse endereço vai mudar na próxima versão. Use `/arenas/explorar?tipo=dayuse`.
- A lista abre na cidade guardada no aparelho (ou na cidade do perfil). **Não achei parâmetro de cidade no link**; não dá para mandar o anúncio já filtrado em uma cidade.
- UTM: o app guarda a origem (`utm_source`, `utm_medium`, `utm_campaign`, `utm_content`) do primeiro link que a pessoa abre e grava no perfil quando ela cria a conta. Vale para quem abre o link no navegador. **Quem instala o app pelo anúncio no Android perde a UTM** (achado de outra rodada de testes, de 22/11).
- Abrir o link direto dentro do app instalado: o arquivo que permite isso existe para o iPhone; **não testei** em nenhum celular.

---

## B. Criar jogo / Jogos abertos (Coringa)

### 1. O que mudou desde 12/11

| | Em 12/11 | Agora |
|---|---|---|
| O que era | "Chamada de coringa": um aviso de texto ("faltou um") e as pessoas se candidatavam | **Jogo aberto**: um jogo com dia, hora, arena, formato, categorias e vagas; quem cabe entra na vaga na hora (15/11) |
| Arena | Opcional, só informativa | Obrigatória. Arena que usa o Smatch **confirma a quadra** pelo app (15/11) |
| Arena que não usa o Smatch | — | Dá para abrir jogo nela: abre na hora, e quem abriu reserva a quadra direto com a arena (21/11) |
| Escolher a arena | — | Filtro de lugar: cidade ou "Perto de mim", com as favoritas daquele lugar na frente (22/11) |
| Lista | Chamadas abertas | Abas **Abertos** e **Meus jogos**; filtros com nome em cima (Categoria, Dia, Arena, Cidade); "Meus jogos" só com o que vai acontecer (22/11) |
| Depois do jogo | — | Botão **Não tinha quadra** para quem foi e não achou quadra reservada (21/11) |
| Confiança | — | Cada jogador tem **Confiabilidade**; sair em cima da hora tira pontos (15/11) |

### 2. Passo a passo no app

**Abrir um jogo**
1. Barra de baixo › **Coringa** › **Jogos abertos** › **Abrir um jogo**.
2. Em **Arena**: escolha a cidade ou **Perto de mim**; use **Favoritas** ou **Buscar arena pelo nome**; toque na arena.
3. Preencha **Dia**, **Hora de início**, **Duração**, **Formato** (**Duplas** / **Simples**), **Total de jogadores**, **Quem pode jogar**, **Categorias aceitas** e **Vagas abertas**. Opcionais: **Parceiros que já estão no jogo**, **Valor por pessoa**, **Observação**.
4. Toque em **Enviar para a arena confirmar** (arena que usa o Smatch) ou **Abrir o jogo** (as outras).

**Entrar num jogo**
1. Coringa › **Jogos abertos** › **Abertos**.
2. Filtre por **Categoria**, **Dia**, **Arena** e **Cidade**.
3. No card com o selo **Falta 1**, toque em **Entrar na vaga**.
4. Toque no card para ver **Quem está no jogo** e **Conversar**. **Sair do jogo** desfaz.

**Arena (com cadastro aprovado)**
1. Sino, ou painel › **Jogos abertos na sua arena**.
2. Na tela **Jogos na minha arena**, em **Aguardando sua resposta**: **Confirmar quadra** ou **Recusar**.

### 3. Para quem é, e quanto custa
- **Jogador:** grátis.
- **Arena:** grátis. Basta o cadastro aprovado, mesmo sem plano pago.
- **Professor:** nada específico.

### 4. O que ainda NÃO faz
- **Não reserva a quadra.** Na arena que usa o Smatch, ela confirma o pedido. Nas outras, quem abre o jogo reserva por conta própria, e o app não sabe se reservou.
- **Não paga nada pelo app.** O "valor por pessoa" é só informativo.
- **Não manda push.** Os avisos (alguém entrou, arena confirmou, jogo fechado) aparecem só no sino, dentro do app.
- **Não avisa amigos, seguidores da arena nem jogadores da categoria** de que um jogo foi aberto. Quem acha o jogo é quem abre a aba.
- **Não tem botão de compartilhar** o jogo.
- **Só dá para marcar jogo em arena que está no mapa do app.** Se não estiver, a tela manda adicionar em Perfil › Arenas onde você joga ou **Convidar pelo WhatsApp**.
- **Não busca arena de outra cidade** na hora de abrir o jogo: a busca fica dentro da cidade escolhida. Isso muda numa versão que ainda não está no ar.
- **Limites:** o jogo começa entre 3 horas e 14 dias à frente; de 2 a 8 jogadores; até 3 jogos abertos por pessoa e 5 a cada 24 horas; adulto e menor de idade não entram no mesmo jogo; só amigo do app pode ser marcado como parceiro.
- **A arena tem prazo:** se não responder até 2 horas antes, o pedido expira.
- **Não há uso real ainda:** até 21/11 nenhum jogo real tinha sido aberto. As telas são de demonstração.

### 5. Onde já está no ar
Igual ao Day Use: web em produção (PRs #87, #88, #132, #141, #147, #152 e #153 mesclados; não abri a produção); Android 1.6 e iPhone 1.6 nas lojas; aparece em qualquer versão instalada, porque o app carrega o site ao vivo.

### 6. Telas (pasta [`2026-11-23/`](2026-11-23/))
- [`coringa-criar-jogo`](2026-11-23/coringa-criar-jogo.png) — "Abrir um jogo" com arena, dia, hora, duração, formato e total de jogadores.
- [`coringa-jogos-abertos`](2026-11-23/coringa-jogos-abertos.png) — abas Abertos / Meus jogos, filtros com nome em cima e dois jogos (um com "Falta 1").
- [`coringa-jogos-abertos-topo`](2026-11-23/coringa-jogos-abertos-topo.png) — a mesma tela do começo, com as três visões do Coringa e o botão "Abrir um jogo".
- [`coringa-entrar-no-jogo`](2026-11-23/coringa-entrar-no-jogo.png) — detalhe do jogo: "Falta 1", "Entrar na vaga", observação e quem está no jogo.
- [`coringa-confirmacao-arena`](2026-11-23/coringa-confirmacao-arena.png) — lado da arena: "Jogos na minha arena", com "Confirmar quadra" e "Recusar".

### 7. Frase de benefício
- Jogador: **"faltou 1 pro jogo? abre no app e a galera da tua categoria entra na vaga"**
- Arena: **"o jogador marca o jogo na minha arena e eu confirmo a quadra com um toque"**

### 8. Links diretos
| Tela | Link | Precisa de conta? |
|---|---|---|
| Jogos abertos | `/coringa?visao=jogos` | Sim |
| Abrir um jogo | `/jogos/novo` | Sim |
| Abrir um jogo numa arena | `/jogos/novo?lugar=<id da arena>` | Sim |
| Um jogo | `/jogos/<id do jogo>` | Sim |
| Jogos na minha arena | `/arena/jogos` | Sim (dono de arena aprovada) |

- Quem abre esses links **sem conta** cai na tela **Crie sua conta grátis**. Não conferi se, depois de criar a conta, a pessoa volta para o link que abriu.
- Para anúncio a quem ainda não tem conta, o link que mostra conteúdo sem login é o do Day Use (`/arenas/explorar?tipo=dayuse`) ou a página de uma arena (`/lugar/<id>`), que tem o botão **Abrir um jogo aqui**.
- UTM e abertura dentro do app: valem as mesmas observações do Day Use.

---

## Sobre as telas

- Tiradas em 23/11/2026 na homologação, com o código que está em produção. Os arquivos com os nomes pedidos estão em **9:16 exato (1080×1920)**. Cada um tem uma versão em tamanho de iPhone (1170×2532, igual ao resto da biblioteca), com o final `-iphone`, que mostra um pouco mais da tela.
- Arenas, endereços, jogadores, jogos e marcas de "eu vou" são **fictícios**.
- A única pessoa real é o **Leandro Silva** (o dono), que é a conta que tira as fotos: a foto dele aparece no canto de cima das telas e na lista "Quem vai" de `dayuse-fim-de-semana-quem-vai`. Se a tela precisar sair sem ninguém real, corte o topo e não use essa.
