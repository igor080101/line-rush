<div align="center">

# Line Rush

**Jogo de corrida 3D em que você desenha o caminho com o dedo, e a velocidade do traço vira a velocidade do carro.**

[Como funciona](#como-funciona) · [Rodar localmente](#rodar-localmente) · [Arquitetura](#arquitetura) · [Criar uma pista](#criar-uma-pista)

![Three.js](https://img.shields.io/badge/Three.js-r128-16141A?logo=threedotjs&logoColor=white)
![Capacitor](https://img.shields.io/badge/Capacitor-9-16141A?logo=capacitor&logoColor=119EFF)
![Android](https://img.shields.io/badge/Android-8%2B-16141A?logo=android&logoColor=3DDC84)
![AdMob](https://img.shields.io/badge/An%C3%BAncios-AdMob-16141A?logo=googleadmob&logoColor=EA4335)

<img src="docs/screenshots/01-menu.jpg" width="200" alt="Menu com a pista em 3D ao fundo">
<img src="docs/screenshots/02-desenho.jpg" width="200" alt="Fase de desenho na Estrada do Canavial">
<img src="docs/screenshots/04-serra-corrida.jpg" width="200" alt="Corrida com câmera atrás do carro na Serra das Araucárias">

</div>

---

## Por que o Line Rush existe

O DrawRace 2 (RedLynx, 2011) tinha uma das mecânicas mais originais dos jogos de corrida para celular: em vez de pilotar, você **desenhava a corrida inteira** antes da largada, e o carro seguia o traço. O jogo saiu das lojas e nada parecido ocupou esse espaço.

O Line Rush recria essa ideia com pistas, veículos, física e arte próprios, em 3D e pensado para o celular: um jogo de **planejamento** em que vencer depende de saber onde frear e onde acelerar, e não de reflexo.

## Como funciona

Cada corrida tem duas voltas e três adversários, em quatro fases:

| Fase | Etapa | O que o jogador faz | Como o jogo calcula |
|:---:|---|---|---|
| **1** | Desenhar | Arrasta o dedo a partir do carro e traça duas voltas | Velocidade do dedo em pixels por segundo, numa janela de 90 ms, convertida em fração da velocidade máxima do veículo |
| **2** | Largada | Assiste à contagem regressiva; antes dela, pode ganhar +1 turbo com um anúncio | O traço é reamostrado a cada 4 unidades e suavizado para tirar o tremor da mão |
| **3** | Correr | Usa o turbo e troca a câmera | A cada 1/120 s o carro busca a velocidade do traço; se v²·κ passar da aderência, derrapa e perde tempo |
| **4** | Resultado | Vê a classificação, o recorde e onde derrapou | Uma dica é escolhida a partir das derrapagens, do tempo fora da estrada e da velocidade média do traço |

O traço fica colorido enquanto é desenhado: **grosso e amarelo** é devagar, **fino e vermelho** é rápido. Se o dedo sair demais da pista ou voltar no sentido contrário, o desenho pausa, e o jogador continua do fim da linha.

São 5 pistas com cenários brasileiros: **Estrada do Canavial**, **Avenida da Orla**, **Dunas e Lagoas**, **Serra das Araucárias** (chuva e asfalto molhado) e **Metrópole à Noite**.

## Funcionalidades

- **Desenho com o dedo ou o mouse**, projetado no chão da cena 3D por raycasting
- **Corrida em 3D** com câmera de perseguição ou visão da pista inteira
- **5 veículos** com atributos diferentes: Kart, Buggy, Rali, Fórmula e Monstro
- **Física de aderência** por piso: asfalto, terra, areia, grama molhada e calçada
- **3 adversários** com velocidade calculada pela curvatura da pista e dificuldade crescente
- **Turbo** recarregável, acionado por botão ou pela barra de espaço
- **Retorno pós-corrida** com marcação das derrapagens na pista e dica personalizada
- **Recordes e medalhas** salvos no aparelho
- **Anúncios**: intersticial a cada 3 corridas e anúncio premiado com turbo extra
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

O jogo inteiro está em um único arquivo HTML, sem framework e sem servidor. O Three.js desenha a cena; a lógica de pista, desenho, física e adversários roda em JavaScript puro. O Capacitor empacota esse HTML como app Android, e o plugin do AdMob só é usado quando o jogo detecta que está rodando no app.

### Veículos

| Veículo | Velocidade máx. | Aceleração | Aderência | Fora da estrada | Resistência a piso escorregadio |
|---|:---:|:---:|:---:|:---:|:---:|
| Kart | 330 | 560 | 1600 | 42% | 20% |
| Buggy | 365 | 480 | 1150 | 80% | 45% |
| Rali | 395 | 470 | 1250 | 58% | 70% |
| Fórmula | 470 | 590 | 1420 | 28% | 10% |
| Monstro | 340 | 390 | 960 | 92% | 50% |

Os valores ficam na constante `VEH` de `src/index.html`. "Fora da estrada" é a fração da velocidade máxima mantida fora do asfalto; a resistência reduz a perda de aderência em pisos como areia e asfalto molhado.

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

## Publicar uma versão nova

1. **Código:** altere `src/index.html` e rode `npm run sync` para copiar o jogo para o projeto Android.
2. **Ícone e abertura:** coloque `assets/icon.png` (1024×1024) e `assets/splash.png` e rode `npx @capacitor/assets generate`.
3. **Anúncios:** troque os IDs de teste pelos reais e defina `ADS.test = false`.
4. **Build:** aumente `versionCode` e `versionName` em `android/app/build.gradle` e gere o App Bundle assinado no Android Studio (Build > Generate Signed App Bundle). Guarde a chave `.jks` **fora** do repositório: sem ela não é possível atualizar o app.
5. **Google Play:** na primeira publicação, contas pessoais novas precisam de um teste fechado com 12 testadores por 14 dias seguidos. Preencha a ficha da loja, a classificação de conteúdo, o formulário de Segurança dos dados (o AdMob usa o ID de publicidade) e o link da política de privacidade (`PRIVACY.md`). Já existe outro app chamado "Line Rush": um título sugerido é **Line Rush: Draw & Race**.

## Estrutura do projeto

```
src/
  index.html             o jogo completo: pistas, desenho, física, adversários, 3D, menu e anúncios
scripts/
  build-www.mjs          gera www/ com Three.js e fontes locais (o app funciona offline)
android/                 projeto Android Studio gerado pelo Capacitor
  app/build.gradle       versionCode e versionName
  app/src/main/
    AndroidManifest.xml  ID do AdMob e tela travada em retrato
    res/values/strings.xml  nome do app e admob_app_id
docs/screenshots/        imagens deste README
capacitor.config.json    appId com.igorbrito.linerush e nome "Line Rush"
PRIVACY.md               rascunho da política de privacidade
```

Dentro de `src/index.html`, as partes principais são:

```
TRACKS, TH, VEH          dados das pistas, dos temas e dos veículos
centerOf()               linha central da pista (Catmull-Rom centrípeta, amostrada a cada 4 unidades)
paintTex()               textura do chão: estrada, zebras, faixas e linha de chegada
PROPS                    cenário 3D de cada tema, com instancing
makeCar()                modelos 3D dos veículos
addPoint()               leitura do traço, velocidade e validação do caminho
buildRace(), stepPlayer()  suavização do traço e física da corrida
makeAI(), stepAI()       perfil de velocidade e movimento dos adversários
Ads                      AdMob no app e anúncios simulados no navegador
```

## Criar uma pista

As pistas ficam na lista `TRACKS` de `src/index.html`; o visual de cada tema fica em `TH` (cores e física) e `PROPS` (objetos 3D).

1. Desenhe a pista como uma lista de pontos num espaço de 600×900, no sentido da corrida. O primeiro ponto é a linha de chegada.
2. Deixe pelo menos 30 unidades de folga entre trechos vizinhos da estrada, descontada a largura. Pontos mais próximos geram curvas mais fechadas.
3. Escolha um tema existente em `TH` ou crie um novo, com a sua função em `PROPS`.
4. Ajuste `ai` até a pista ficar vencível: comece perto de 0,85 e suba aos poucos.

| Campo | Descrição |
|---|---|
| `name` | Nome mostrado no menu e na corrida |
| `th` | Tema: `cana`, `orla`, `dunas`, `serra` ou `metro` |
| `w` | Largura da estrada (de 56 a 74 nas pistas atuais) |
| `ai` | Habilidade dos adversários, como fração da velocidade ideal (de 0,80 a 0,94) |
| `seed` | Semente do sorteio do cenário |
| `lvl`, `tc` | Rótulo de dificuldade e a cor da etiqueta |
| `pts` | Pontos de controle `[x, y]` da linha central |

| Campo do tema (`TH`) | Descrição |
|---|---|
| `ground`, `road`, `curbA`, `curbB`, `line`, `edgeLine` | Cores do chão, da estrada, das zebras e das faixas |
| `roadGrip`, `offGrip` | Aderência no asfalto e fora dele (1 = seco) |
| `offCap` | Fração da velocidade mantida fora da estrada |
| `sky`, `fog`, `hemi`, `sun` | Céu, neblina e luzes |
| `rain`, `night` | Ativa chuva ou a iluminação noturna |

## Próximos passos

- [ ] Ícone e identidade visual definitivos
- [ ] Botão voltar do Android (`@capacitor/app`)
- [ ] Compra "Remover anúncios" com Google Play Billing
- [ ] Fantasma do melhor traçado para correr contra si mesmo
- [ ] Modo para 2 jogadores no mesmo aparelho
- [ ] Novas pistas e desafios diários

---

<div align="center">
Line Rush · © 2026 Igor Brito
</div>
