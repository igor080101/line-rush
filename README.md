<div align="center">

# Line Rush

**Jogo de corrida 3D em que você desenha o caminho com o dedo, e a velocidade do traço vira a velocidade do carro.**

[Como funciona](#como-funciona) · [Rodar localmente](#rodar-localmente) · [Arquitetura](#arquitetura) · [Criar um autódromo](#criar-um-autódromo)

![Three.js](https://img.shields.io/badge/Three.js-r128-16141A?logo=threedotjs&logoColor=white)
![Capacitor](https://img.shields.io/badge/Capacitor-9-16141A?logo=capacitor&logoColor=119EFF)
![Android](https://img.shields.io/badge/Android-8%2B-16141A?logo=android&logoColor=3DDC84)
![AdMob](https://img.shields.io/badge/An%C3%BAncios-AdMob-16141A?logo=googleadmob&logoColor=EA4335)

<img src="docs/screenshots/01-menu.jpg" width="200" alt="Menu da carreira com o autódromo em 3D ao fundo">
<img src="docs/screenshots/02-autodromo.jpg" width="200" alt="Autódromo visto de cima na chuva, antes da largada">
<img src="docs/screenshots/03-corrida.jpg" width="200" alt="Corrida com a câmera atrás do carro">

</div>

---

## Por que o Line Rush existe

O DrawRace 2 (RedLynx, 2011) tinha uma das mecânicas mais originais dos jogos de corrida para celular: em vez de pilotar, você **desenhava a corrida inteira** antes da largada, e o carro seguia o traço. O jogo saiu das lojas e nada parecido ocupou esse espaço.

O Line Rush recria essa ideia com autódromos, veículos, física e arte próprios, em 3D e pensado para o celular: um jogo de **planejamento** em que vencer depende de saber onde frear e onde acelerar, e não de reflexo.

## Como funciona

Cada prova tem uma ou duas voltas, em quatro fases:

| Fase | Etapa | O que o jogador faz | Como o jogo calcula |
|:---:|---|---|---|
| **1** | Desenhar | Arrasta o dedo a partir do carro e traça as voltas | Velocidade do dedo em pixels por segundo, numa janela de 90 ms, convertida em fração da velocidade máxima do veículo |
| **2** | Largada | Assiste à contagem regressiva; antes dela, pode ganhar +1 turbo com um anúncio | O traço é reamostrado a cada 4 unidades e suavizado para tirar o tremor da mão |
| **3** | Correr | Usa o turbo e troca a câmera | A cada 1/120 s o carro busca a velocidade do traço; se v²·κ passar da aderência, derrapa e perde tempo |
| **4** | Resultado | Vê as estrelas, a classificação e onde derrapou | Uma dica é escolhida a partir das derrapagens, da brita, do tempo fora do asfalto e da velocidade média do traço |

O traço fica colorido enquanto é desenhado: **grosso e amarelo** é devagar, **fino e vermelho** é rápido. Placas **3, 2 e 1** na beira da pista avisam as curvas fortes. Fora do asfalto, a grama freia o carro e a **brita** freia ainda mais.

### Carreira

São **200 níveis** em 5 categorias: Novato, Amador, Profissional, Elite e Lenda. Cada categoria passa pelos 10 autódromos em 4 versões (normal, invertido, espelhado e os dois juntos) e alterna 4 tipos de prova:

| Prova | Voltas | Rivais | Estrelas |
|---|:---:|:---:|---|
| Corrida | 2 | 3 | 1º lugar = ★★★, 2º = ★★, 3º = ★ |
| Sprint | 1 | 3 | Igual à corrida |
| Duelo | 2 | 1, mais forte | Vencer = ★★★ |
| Contra o relógio | 1 | 0 | Três metas de tempo |

Cada nível precisa de pelo menos uma estrela para liberar o próximo.

### Multijogador

De **2 a 4 jogadores no mesmo celular**: cada um escolhe o veículo, desenha o seu traço na sua vez (o do anterior fica escondido) e depois todos os carros correm juntos. Dá para escolher o autódromo e as versões invertida e espelhada.

## Funcionalidades

- **10 autódromos no estilo Fórmula 1**, com retas, grampos, chicanes e esses, cada um em 4 versões (40 traçados)
- **Visual de autódromo**: zebras nas curvas, caixas de brita, barreiras de pneus, muretas, boxes, arquibancada, pórtico de largada e grid numerado
- **5 ambientações** que mudam a física: dia, fim de tarde, deserto, noite com torres de luz e chuva com asfalto escorregadio
- **Carreira com 200 níveis**, estrelas e desbloqueio progressivo
- **Multijogador local** de 2 a 4 pessoas no mesmo aparelho
- **5 veículos**: Kart, Buggy, Rali, Fórmula e Monstro
- **3 rivais** com velocidade calculada pela curvatura da pista e dificuldade crescente
- **Turbo** recarregável, acionado por botão ou pela barra de espaço
- **Retorno pós-corrida** com marcação das derrapagens na pista e dica personalizada
- **Anúncios**: intersticial a cada 3 corridas e anúncio premiado com turbo extra
- **Remover anúncios**: compra única pela Google Play, com restauração em outro aparelho
- **Modo offline** no app Android, com Three.js e fontes dentro do pacote

## Arquitetura

```mermaid
flowchart LR
  S[src/index.html] -->|npm run build| W[www/ offline]
  W -->|cap sync| A[App Android]
  A --> M[Plugin AdMob]
  M --> G[(Google Mobile Ads + UMP)]
  S -->|navegador| B[Anúncios simulados]
```

O jogo inteiro está em um único arquivo HTML, sem framework e sem servidor. O Three.js desenha a cena; a lógica de pista, desenho, física e rivais roda em JavaScript puro. O Capacitor empacota esse HTML como app Android, e o plugin do AdMob só é usado quando o jogo detecta que está rodando no app. O progresso da carreira fica no `localStorage` do aparelho.

### Autódromos

Cada autódromo é um polígono de vértices `[x, y, raio]` num espaço de 600×900. O jogo arredonda cada vértice com uma curva de raio constante, o que gera retas e curvas como as de um circuito real. Os 10 traçados foram escolhidos entre centenas de candidatos criados por um gerador, que descartava os que tinham trechos encostados ou curvas fechadas demais.

A partir da linha central, o jogo calcula sozinho onde vão as zebras (curvas com raio menor que 170), as caixas de brita (lado de fora das curvas com raio menor que 105), as placas de frenagem, os boxes e a arquibancada (na reta principal, do lado com espaço livre).

| Superfície | Aderência | Velocidade máxima |
|---|---|---|
| Asfalto | 100% (74% na chuva) | A do veículo |
| Grama ou areia | 55% a 60% | Fração "fora da estrada" do veículo |
| Brita | 50% | 55% da fração "fora da estrada" |

### Veículos

| Veículo | Velocidade máx. | Aceleração | Aderência | Fora da estrada | Resistência a piso escorregadio |
|---|:---:|:---:|:---:|:---:|:---:|
| Kart | 330 | 560 | 1600 | 42% | 20% |
| Buggy | 365 | 480 | 1150 | 80% | 45% |
| Rali | 395 | 470 | 1250 | 58% | 70% |
| Fórmula | 470 | 590 | 1420 | 28% | 10% |
| Monstro | 340 | 390 | 960 | 92% | 50% |

Os valores ficam na constante `VEH` de `src/index.html`.

### Anúncios

- O intersticial aparece **só** na pausa entre o fim da corrida e a tela de resultado, a cada 3 corridas e com pelo menos 90 s de intervalo.
- Nunca aparece ao abrir ou sair do app, nem durante o desenho ou a corrida, conforme as políticas do AdMob.
- O anúncio premiado é opcional e iniciado pelo jogador.
- O consentimento (GDPR/UMP) é pedido antes de carregar qualquer anúncio.
- O repositório usa os **IDs de teste do Google**; os IDs reais entram só na versão publicada.

## Rodar localmente

**Pré-requisitos:** Node.js 24 ou superior e, para o app, Android Studio com JDK 21.

```bash
git clone https://github.com/igor080101/line-rush.git
cd line-rush
npm install
npm run android
```

O Android Studio abre com o projeto: escolha um emulador ou um celular com depuração USB e clique em **Run**. Para jogar no navegador, basta abrir `src/index.html` (no navegador, os anúncios são simulados).

### Configuração dos anúncios

| Configuração | Onde fica | Onde encontrar o valor |
|---|---|---|
| `admob_app_id` | `android/app/src/main/res/values/strings.xml` | AdMob > Apps > ID do app (`ca-app-pub-...~...`) |
| `ADS.interstitial` | `src/index.html` | AdMob > Blocos de anúncios > Intersticial |
| `ADS.rewarded` | `src/index.html` | AdMob > Blocos de anúncios > Premiado |
| `ADS.test` | `src/index.html` | `true` em desenvolvimento, `false` na versão publicada |
| `ADS.everyRaces` / `ADS.minGapSec` | `src/index.html` | Frequência do intersticial (padrão: 3 corridas e 90 s) |

Não clique nos seus próprios anúncios reais: isso pode suspender a conta. Para testar no seu celular, cadastre-o como dispositivo de teste no AdMob.

### Compra "Remover anúncios"

Uma compra única, feita pelo Google Play Billing com o plugin [`@capgo/native-purchases`](https://github.com/Cap-go/capacitor-native-purchases), sem servidor próprio.

- Remove os intersticiais. O anúncio premiado de +1 turbo continua disponível, porque só aparece quando o jogador escolhe assistir.
- A compra fica salva no aparelho e é conferida na Google Play sempre que o jogo abre. O botão **Restaurar compra** recupera a compra num celular novo, na mesma conta do Google.
- No navegador, a compra é simulada e nada é cobrado.

| Configuração | Onde fica | Valor |
|---|---|---|
| ID do produto | `src/index.html` (`IAP.removeAds`) | `remover_anuncios` |

Para ativar na loja:

1. Envie pelo menos um build (`.aab`) com o plugin para uma faixa de teste. A Play Console só libera a criação de produtos depois disso.
2. Configure um perfil de pagamentos na Play Console (Configurações > Perfil de pagamentos).
3. Em **Monetizar > Produtos > Produtos no app**, crie um produto único com o ID `remover_anuncios`, defina o preço e ative-o.
4. Para testar sem pagar, adicione sua conta em **Configurações > Teste de licença** e instale o app pela faixa de teste da Play (o APK instalado direto não consegue comprar).

## Publicar uma versão nova

O passo a passo completo, da chave de assinatura à Play Console, está em [`PUBLICAR.md`](PUBLICAR.md). O app é compilado pelo GitHub Actions (workflow **Build Android**), que gera um APK de teste e o `.aab` assinado para a loja.

1. **Código:** altere `src/index.html` e rode `npm run sync` para copiar o jogo para o projeto Android.
2. **Ícone e abertura:** as imagens-fonte ficam em `assets/` (`icon-only.png`, `icon-foreground.png`, `icon-background.png`, `splash.png`). Se trocar alguma, rode `npx @capacitor/assets generate --android --iconBackgroundColor '#14151a' --splashBackgroundColor '#14151a'`.
3. **Anúncios:** troque os IDs de teste pelos reais e defina `ADS.test = false`.
4. **Build:** rode o workflow **Build Android** na aba Actions informando a versão. O `versionCode` sobe sozinho a cada execução, e a assinatura vem dos secrets do repositório. Guarde a chave `.jks` **fora** do repositório: sem ela não é possível atualizar o app.
5. **Google Play:** na primeira publicação, contas pessoais novas precisam de um teste fechado com 12 testadores por 14 dias seguidos. Preencha a ficha da loja, a classificação de conteúdo, o formulário de Segurança dos dados (o AdMob usa o ID de publicidade) e o link da política de privacidade (`PRIVACY.md`). Já existe outro app chamado "Line Rush": um título sugerido é **Line Rush: Draw & Race**.

## Estrutura do projeto

```
src/
  index.html             o jogo completo: autódromos, carreira, desenho, física, rivais, 3D, menu e anúncios
scripts/
  build-www.mjs          gera www/ com Three.js e fontes locais (o app funciona offline)
  gerar_circuitos.py     gera e valida candidatos a autódromo (python3 scripts/gerar_circuitos.py 0 2000)
android/                 projeto Android Studio gerado pelo Capacitor
  app/build.gradle       versionCode e versionName
  app/src/main/
    AndroidManifest.xml  ID do AdMob e tela travada em retrato
    res/values/strings.xml  nome do app e admob_app_id
docs/screenshots/        imagens deste README
store/                   ícone 512, banner 1024×500 e capturas 1080×1920 para a Play Console
assets/                  imagens-fonte do ícone e da tela de abertura do app
.github/workflows/       build automático do APK e do App Bundle (android.yml)
PUBLICAR.md              passo a passo da publicação na Google Play
capacitor.config.json    appId com.igorbrito.linerush e nome "Line Rush"
PRIVACY.md               rascunho da política de privacidade
```

Dentro de `src/index.html`, as partes principais são:

```
CIRCUITS, ENV, VEH       autódromos, ambientações e veículos
TIERS, level(n)          categorias e geração dos 200 níveis da carreira
fillet(), makeCenter()   arredonda os vértices e monta a linha central (normal, invertida ou espelhada)
computeZones()           zebras, brita, placas de frenagem e reta dos boxes
paintTex(), buildProps() textura do asfalto e cenário 3D do autódromo
makeCar()                modelos 3D dos veículos
addPoint()               leitura do traço, velocidade e validação do caminho
buildRace(), stepRacer() suavização do traço e física da corrida, por superfície
profile(), stepAI()      perfil de velocidade e movimento dos rivais
beginTurn(), finishDraw()  vez de cada jogador no multijogador
Ads                      AdMob no app e anúncios simulados no navegador
```

## Criar um autódromo

Os autódromos ficam na lista `CIRCUITS` de `src/index.html`. Cada novo autódromo entra automaticamente na carreira e no multijogador.

1. Desenhe o traçado como um polígono no espaço de 600×900, no sentido horário da tela.
2. O primeiro vértice deve ter raio `0` e ficar no meio da reta principal: é ali que ficam a linha de chegada, o grid, os boxes e a arquibancada.
3. Deixe pelo menos 95 unidades entre trechos vizinhos da pista (a largura é 58) e mantenha o traçado entre 35 e 565 na horizontal e entre 35 e 865 na vertical.
4. Use raios pequenos (30 a 40) para grampos e chicanes e raios grandes (120 a 160) para curvas rápidas. Curvas mais fechadas ganham brita e placas de frenagem sozinhas.
5. Se adicionar ou remover autódromos, ajuste `level(n)`, que hoje distribui 10 autódromos por bloco de 10 níveis.

| Campo | Descrição |
|---|---|
| `name` | Nome mostrado no menu e na corrida |
| `env` | Ambientação: `dia`, `tarde`, `chuva`, `noite` ou `deserto` |
| `v` | Vértices `[x, y, raio]`; o raio arredonda a curva naquele ponto |

| Campo da ambientação (`ENV`) | Descrição |
|---|---|
| `grass`, `grass2` | Cores do gramado e das faixas de corte |
| `sky`, `fog`, `hemi`, `sun` | Céu, neblina e luzes |
| `grip` | Aderência do asfalto (1 = seco) |
| `rain`, `night`, `sand` | Ativa chuva, torres de luz ou deserto |

## Próximos passos

- [x] Ícone, tela de abertura e imagens da loja
- [x] Build automático do App Bundle no GitHub Actions
- [ ] Botão voltar do Android (`@capacitor/app`)
- [ ] Compra "Remover anúncios" com Google Play Billing
- [ ] Desafio por link: correr contra o traçado de um amigo
- [ ] Liga online com ranking e desafios diários
- [ ] Fantasma do melhor traçado para correr contra si mesmo

---

<div align="center">
Line Rush · © 2026 Igor Brito
</div>
