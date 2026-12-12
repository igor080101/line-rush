# Line Rush

Jogo de corrida 3D em que você **desenha o trajeto do carro com o dedo**: a velocidade do traço vira a velocidade do carro. Mecânica inspirada no DrawRace 2 (RedLynx, 2011); pistas, carros e arte são originais.

- 5 pistas: Estrada do Canavial, Avenida da Orla, Dunas e Lagoas, Serra das Araucárias (chuva) e Metrópole à Noite
- 5 veículos: Kart, Buggy, Rali, Fórmula e Monstro
- 3 adversários, turbo, medalhas e recordes salvos no aparelho
- Anúncios: intersticial a cada 3 corridas e anúncio recompensado (+1 turbo)

Feito com HTML + [Three.js](https://threejs.org) e empacotado para Android com [Capacitor](https://capacitorjs.com). Os anúncios usam o plugin [`@capacitor-community/admob`](https://github.com/capacitor-community/admob).

## Estrutura

```
src/index.html          o jogo inteiro (fonte única)
scripts/build-www.mjs   gera www/ com Three.js e fontes locais (funciona offline)
www/                    gerado, não versionado
android/                projeto Android Studio gerado pelo Capacitor
capacitor.config.json   appId com.igorbrito.linerush, nome "Line Rush"
PRIVACY.md              rascunho de política de privacidade
```

## Rodar no navegador

Abra `src/index.html` no navegador. Para testar como no celular, use o modo de dispositivo do DevTools (Ctrl+Shift+M). No navegador os anúncios são **simulados**.

## Rodar no Android

Requisitos: Node.js 24 ou mais novo, Android Studio e JDK 21.

```bash
npm install
npm run android     # gera www/, sincroniza com o Android e abre o Android Studio
```

No Android Studio, escolha um emulador ou celular com depuração USB e clique em **Run**. Com os IDs de teste, aparecem anúncios de teste do Google.

Depois de mudar `src/index.html`, rode `npm run sync`.

## Anúncios (AdMob)

O código está em `src/index.html`, no bloco `ADS`:

| O quê | Onde | Valor atual |
|---|---|---|
| ID do app | `android/app/src/main/res/values/strings.xml` (`admob_app_id`) | ID de teste do Google |
| Intersticial | `ADS.interstitial` | ID de teste |
| Recompensado | `ADS.rewarded` | ID de teste |
| Frequência | `ADS.everyRaces` / `ADS.minGapSec` | a cada 3 corridas, no mínimo 90 s entre eles |
| Modo de teste | `ADS.test` | `true` |

Antes de publicar:

1. Crie uma conta em [admob.google.com](https://admob.google.com), adicione o app (Android) e crie dois blocos: **Intersticial** e **Premiado**.
2. Troque os três IDs acima pelos seus e mude `ADS.test` para `false`.
3. Nunca clique nos seus próprios anúncios reais: isso pode bloquear a conta. Para testar no seu celular, cadastre-o como dispositivo de teste no AdMob.
4. Configure a mensagem de consentimento (GDPR) em AdMob → Privacidade e mensagens. O jogo já pede o consentimento antes de carregar anúncios.

Regras seguidas: o intersticial só aparece na pausa entre o fim da corrida e a tela de resultado, nunca ao abrir ou sair do app, nem durante o desenho ou a corrida.

## Publicar na Google Play

1. Conta de desenvolvedor (taxa única de US$ 25). Contas pessoais novas precisam de um **teste fechado com 12 testadores por 14 dias seguidos** antes de liberar a produção.
2. Ícone e tela de abertura: `npx @capacitor/assets generate` (coloque `assets/icon.png` 1024×1024 e `assets/splash.png`).
3. Gere o pacote assinado: Android Studio → Build → Generate Signed App Bundle (.aab). **Guarde a chave (.jks) fora do repositório**: sem ela, não dá para atualizar o app.
4. Na Play Console: ficha da loja (título sugerido: "Line Rush: Draw & Race", porque já existe outro "Line Rush"), classificação de conteúdo, formulário de Segurança dos dados (o AdMob coleta o ID de publicidade), declaração de anúncios = **sim**, link da política de privacidade.
5. Publique o `app-ads.txt` no site do desenvolvedor, conforme o AdMob mostrar.

## Próximos passos

- Ícone e identidade visual próprios
- Compra "Remover anúncios" (Google Play Billing)
- Fantasma do melhor traçado e modo 2 jogadores
- Botão voltar do Android (`@capacitor/app`)
