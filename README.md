<div align="center">

# Line Rush

**Desenhe a linha. O carro obedece.**

Jogo mobile de corrida em 3D em que você traça o caminho do carro com o dedo, e a velocidade do traço define a velocidade do carro.

![Plataforma](https://img.shields.io/badge/plataforma-Android%20%7C%20Web-3ddc84)
![Three.js](https://img.shields.io/badge/Three.js-r128-black)
![Capacitor](https://img.shields.io/badge/Capacitor-9-119eff)
![AdMob](https://img.shields.io/badge/an%C3%BAncios-AdMob-ea4335)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-ffd23f)

<img src="docs/screenshots/01-menu.jpg" width="200" alt="Menu com a pista em 3D ao fundo">
<img src="docs/screenshots/02-desenho.jpg" width="200" alt="Fase de desenho na Estrada do Canavial">
<img src="docs/screenshots/04-serra-corrida.jpg" width="200" alt="Corrida com câmera atrás do carro na Serra das Araucárias">

</div>

---

## Sumário

- [Sobre o jogo](#sobre-o-jogo)
- [Funcionalidades](#funcionalidades)
- [Como funciona](#como-funciona)
- [Tecnologias](#tecnologias)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Primeiros passos](#primeiros-passos)
- [Monetização com AdMob](#monetização-com-admob)
- [Publicação na Google Play](#publicação-na-google-play)
- [Roadmap](#roadmap)
- [Créditos e licença](#créditos-e-licença)

## Sobre o jogo

Line Rush é um jogo de corrida e planejamento. Antes da largada, o jogador desenha duas voltas sobre a pista vista de cima. Traço rápido e fino significa carro rápido; traço lento e grosso significa frear. Quando o desenho termina, a câmera desce para trás do carro, que percorre exatamente a linha traçada contra três adversários.

O desafio é equilibrar velocidade e precisão: entrar rápido demais numa curva fechada faz o carro derrapar, e sair da estrada custa tempo.

A mecânica de "desenhar a linha" é inspirada no DrawRace 2 (RedLynx, 2011), que não está mais disponível. Pistas, veículos, física, arte e código deste projeto são originais.

## Funcionalidades

- **Desenho com o dedo ou o mouse**, com velocidade medida em tempo real e linha colorida de amarelo (devagar) a vermelho (rápido)
- **Corrida em 3D** com câmera de perseguição ou visão da pista inteira
- **Física de aderência**: derrapagem nas curvas, perda de velocidade fora da estrada e turbo recarregável
- **3 adversários** com velocidade calculada pela curvatura da pista e dificuldade crescente
- **Retorno pós-corrida**: classificação, recorde, marcação das derrapagens na pista e uma dica personalizada
- **Recordes e medalhas** salvos no aparelho
- **Funciona offline** no app Android
- **Anúncios**: intersticial a cada 3 corridas e anúncio recompensado com turbo extra

### Pistas

<img src="docs/screenshots/03-dunas.jpg" width="180" align="right" alt="Pista Dunas e Lagoas vista de cima">

| # | Pista | Dificuldade | Destaque |
|---|---|---|---|
| 1 | Estrada do Canavial | Fácil | Terra vermelha, canavial, celeiro e ipês |
| 2 | Avenida da Orla | Fácil | Calçadão em ondas, coqueiros, quiosques e mar animado |
| 3 | Dunas e Lagoas | Médio | Dunas brancas, lagoas e areia que escorrega |
| 4 | Serra das Araucárias | Difícil | Chuva, neblina, asfalto molhado e grampos |
| 5 | Metrópole à Noite | Muito difícil | Prédios iluminados, neon e curvas de 90° |

### Veículos

| Veículo | Velocidade | Aceleração | Aderência | Fora da estrada | Perfil |
|---|:---:|:---:|:---:|:---:|---|
| Kart | ★★ | ★★★★ | ★★★★★ | ★★ | Gruda nas curvas, pouco motor |
| Buggy | ★★★ | ★★★ | ★★★ | ★★★★ | Ideal para terra e areia |
| Rali | ★★★★ | ★★★ | ★★★ | ★★★ | Equilibrado, firme no molhado |
| Fórmula | ★★★★★ | ★★★★★ | ★★★★ | ★ | O mais rápido no asfalto |
| Monstro | ★★ | ★★ | ★★ | ★★★★★ | Passa por cima de qualquer terreno |

<br clear="right">

## Como funciona

**Desenho.** Cada movimento do dedo é projetado no chão da cena 3D por raycasting. A velocidade do traço é medida em pixels de tela por segundo, numa janela móvel de 90 ms, e convertida numa fração da velocidade máxima do veículo. O jogo acompanha o progresso ao longo da linha central da pista, o que impede atalhos, desenho no sentido contrário e traços muito fora da estrada.

**Preparação da corrida.** A linha desenhada é reamostrada a cada 4 unidades e suavizada para eliminar o tremor natural da mão. A curvatura é calculada sobre um trecho de 24 unidades, o que evita derrapagens falsas causadas por pequenas oscilações.

**Física.** A cada passo de 1/120 s, o carro acelera ou freia até a velocidade-alvo do traço. Quando a aceleração lateral (v²·κ) passa do limite de aderência do veículo naquele piso, o carro derrapa: perde velocidade e desliza para fora da linha. Pistas molhadas ou de areia reduzem a aderência, e cada veículo resiste a isso de um jeito diferente.

**Adversários.** Cada adversário segue a linha central com um perfil de velocidade calculado a partir da curvatura da pista, com frenagem antecipada antes das curvas e um fator de habilidade que aumenta a cada pista.

## Tecnologias

| Camada | Tecnologia |
|---|---|
| Jogo | HTML, CSS e JavaScript, sem framework |
| Gráficos 3D | [Three.js](https://threejs.org) r128 (luz, sombras, instancing e texturas geradas em canvas) |
| App Android | [Capacitor](https://capacitorjs.com) 9 |
| Anúncios | [`@capacitor-community/admob`](https://github.com/capacitor-community/admob) 9 com consentimento UMP |
| Fontes | Russo One e Barlow via [Fontsource](https://fontsource.org), empacotadas localmente |

## Estrutura do projeto

```
line-rush/
├── src/
│   └── index.html            # O jogo completo (fonte única)
├── scripts/
│   └── build-www.mjs         # Gera www/ com Three.js e fontes locais
├── android/                  # Projeto Android Studio (Capacitor)
├── docs/
│   └── screenshots/          # Imagens deste README
├── capacitor.config.json     # appId com.igorbrito.linerush
├── package.json
├── PRIVACY.md                # Rascunho da política de privacidade
└── README.md
```

A pasta `www/` é gerada pelo build e não fica no repositório.

## Primeiros passos

### Requisitos

- [Node.js](https://nodejs.org) 24 ou mais recente
- [Android Studio](https://developer.android.com/studio) com JDK 21 (somente para o app)

### Jogar no navegador

Abra `src/index.html` em qualquer navegador moderno. Para simular um celular, use o modo de dispositivo do DevTools (`Ctrl+Shift+M`). No navegador, os anúncios são simulados.

### Rodar no Android

```bash
git clone https://github.com/igor080101/line-rush.git
cd line-rush
npm install
npm run android
```

O Android Studio abre com o projeto. Selecione um emulador ou um celular com depuração USB ativada e clique em **Run**.

### Scripts

| Comando | O que faz |
|---|---|
| `npm run build` | Gera `www/` a partir de `src/index.html`, com dependências locais |
| `npm run sync` | Build + copia o jogo para o projeto Android |
| `npm run android` | Sync + abre o Android Studio |

Sempre que alterar `src/index.html`, rode `npm run sync` antes de compilar o app.

### Controles

| Ação | Toque | Teclado |
|---|---|---|
| Desenhar o trajeto | Arrastar a partir do carro | Arrastar com o mouse |
| Turbo | Botão **TURBO** | `Espaço` |
| Trocar câmera | Botão **Câmera** | `C` |

## Monetização com AdMob

<img src="docs/screenshots/06-recompensa.jpg" width="180" align="right" alt="Anúncio premiado simulado oferecendo turbo extra">

O projeto está configurado com os **IDs de teste do Google**. Antes de publicar, substitua-os pelos IDs da sua conta:

| Configuração | Arquivo | Chave |
|---|---|---|
| ID do app | `android/app/src/main/res/values/strings.xml` | `admob_app_id` |
| Bloco intersticial | `src/index.html` | `ADS.interstitial` |
| Bloco premiado | `src/index.html` | `ADS.rewarded` |
| Modo de teste | `src/index.html` | `ADS.test` → `false` |
| Frequência | `src/index.html` | `ADS.everyRaces` (3), `ADS.minGapSec` (90) |

**Regras de exibição adotadas**, de acordo com as políticas do AdMob:

- O intersticial aparece apenas na pausa entre o fim da corrida e a tela de resultado.
- Nunca aparece ao abrir ou sair do app, nem durante o desenho ou a corrida.
- O anúncio premiado é sempre opcional e iniciado pelo jogador.
- O consentimento (GDPR/UMP) é solicitado antes de carregar qualquer anúncio.

> Não clique nos seus próprios anúncios reais: isso pode suspender a conta. Para testar no seu celular, cadastre-o como dispositivo de teste no AdMob.

<br clear="right">

## Publicação na Google Play

- [ ] Criar a conta de desenvolvedor (taxa única de US$ 25)
- [ ] Rodar o teste fechado obrigatório para contas pessoais novas: 12 testadores por 14 dias seguidos
- [ ] Gerar ícone e tela de abertura com `npx @capacitor/assets generate`
- [ ] Trocar os IDs de teste do AdMob pelos reais
- [ ] Gerar o App Bundle assinado (`.aab`) no Android Studio e guardar a chave `.jks` **fora** do repositório
- [ ] Publicar a política de privacidade (ver `PRIVACY.md`) e informar o link na Play Console
- [ ] Preencher a ficha da loja, a classificação de conteúdo e o formulário de Segurança dos dados (o AdMob usa o ID de publicidade)
- [ ] Publicar o `app-ads.txt` no site do desenvolvedor

> Já existe outro app chamado "Line Rush" na Google Play. Sugestão de título na loja: **Line Rush: Draw & Race**.

## Roadmap

- [x] Mecânica de desenho com velocidade variável
- [x] Cenários 3D com 5 pistas e 5 veículos
- [x] Adversários, turbo, medalhas e recordes
- [x] Projeto Android com anúncios intersticiais e premiados
- [ ] Ícone e identidade visual definitivos
- [ ] Botão voltar do Android (`@capacitor/app`)
- [ ] Compra "Remover anúncios" (Google Play Billing)
- [ ] Fantasma do melhor traçado
- [ ] Modo para 2 jogadores no mesmo aparelho
- [ ] Novas pistas e desafios diários

## Créditos e licença

Desenvolvido por **[Igor Brito](https://www.linkedin.com/in/igor-oliveira-brito1/)**.

- [Three.js](https://github.com/mrdoob/three.js) — licença MIT
- [Capacitor](https://github.com/ionic-team/capacitor) — licença MIT
- [`@capacitor-community/admob`](https://github.com/capacitor-community/admob) — licença MIT
- Fontes Russo One e Barlow — SIL Open Font License

© 2026 Igor Brito. Todos os direitos reservados. Código-fonte privado; não é permitido copiar ou redistribuir sem autorização.
