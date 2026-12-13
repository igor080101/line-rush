# Como publicar o Line Rush na Google Play

O app é compilado pelo **GitHub Actions** (workflow `Build Android`). Você não precisa instalar o Android Studio para gerar o arquivo da loja. Ele gera:

- `line-rush-teste.apk`: para instalar direto no seu celular e testar.
- `line-rush.aab`: o App Bundle assinado que vai para a Google Play (só aparece depois do passo 2).

## 1. Criar a chave de assinatura (uma vez só)

A Google Play exige que o `.aab` seja assinado. Crie a chave **no seu computador**: ela é sua e nunca deve ir para o repositório nem para um chat.

O `keytool` vem com qualquer Java (JDK 17 ou mais novo) e com o Android Studio.

```bash
keytool -genkeypair -v -keystore line-rush-upload.jks -alias line-rush \
  -keyalg RSA -keysize 2048 -validity 10000
```

No Windows, sem Java instalado, use o que vem no Android Studio:
`"C:\Program Files\Android\Android Studio\jbr\bin\keytool.exe" -genkeypair ...` (mesmos parâmetros).

Ele pede uma senha e alguns dados (nome, cidade, país). Guarde **o arquivo `.jks`, a senha e o alias (`line-rush`)** num gerenciador de senhas e num backup fora do computador.

> Com o **Play App Signing** (padrão para apps novos), essa é a sua *chave de upload*. Se um dia você perdê-la, dá para pedir a troca na Play Console, mas é um processo manual e demorado. Não perca.

## 2. Cadastrar os secrets no GitHub

No repositório: **Settings → Secrets and variables → Actions → New repository secret**.

Primeiro, converta a chave em texto (base64):

- macOS / Linux: `base64 -i line-rush-upload.jks | tr -d '\n'`
- Windows (PowerShell): `[Convert]::ToBase64String([IO.File]::ReadAllBytes("line-rush-upload.jks"))`

| Secret | Valor |
|---|---|
| `ANDROID_KEYSTORE_BASE64` | O texto base64 gerado acima |
| `ANDROID_KEYSTORE_PASSWORD` | A senha da chave |
| `ANDROID_KEY_ALIAS` | `line-rush` |
| `ANDROID_KEY_PASSWORD` | A senha da chave (a mesma, se você não definiu outra) |

Opcionais, só quando tiver a conta do AdMob (passo 5). Sem eles, o app usa os anúncios de teste do Google:

| Secret | Valor |
|---|---|
| `ADMOB_APP_ID` | ID do app no AdMob (`ca-app-pub-XXXX~YYYY`) |
| `ADMOB_INTERSTITIAL` | ID do bloco intersticial (`ca-app-pub-XXXX/YYYY`) |
| `ADMOB_REWARDED` | ID do bloco premiado (`ca-app-pub-XXXX/YYYY`) |

## 3. Gerar o app

1. Aba **Actions** → **Build Android** → **Run workflow**.
2. Escolha a branch `main`, digite a versão (ex.: `1.0.0`) e confirme.
3. Em uns 10 minutos, abra a execução e baixe o arquivo em **Artifacts**. Dentro do `.zip` estão o `.apk` de teste e o `.aab`.

Cada execução aumenta o `versionCode` sozinho, o que a Google Play exige a cada envio. Para uma atualização, basta rodar de novo com a versão nova (ex.: `1.0.1`).

Também dá para gerar criando uma tag: `git tag v1.0.0 && git push origin v1.0.0`.

## 4. Testar no celular

Envie o `line-rush-teste.apk` para o celular, abra e permita a instalação de fontes desconhecidas. Jogue algumas corridas: com os IDs de teste, os anúncios aparecem marcados como "Test Ad".

## 5. Anúncios reais (AdMob)

1. Crie a conta em [admob.google.com](https://admob.google.com) e adicione o app Android.
2. Crie dois blocos de anúncio: **Intersticial** e **Premiado**.
3. Cadastre os três secrets `ADMOB_*` (passo 2) e gere o app de novo.
4. Em **Privacidade e mensagens**, configure a mensagem de consentimento (GDPR). O jogo já pede o consentimento antes de carregar anúncios.
5. Publique o `app-ads.txt` no site informado na ficha da loja, como o AdMob indicar.

Nunca clique nos seus próprios anúncios reais. Para testar com IDs reais, cadastre seu celular como dispositivo de teste no AdMob.

## 6. Publicar na Play Console

1. Crie a conta de desenvolvedor em [play.google.com/console](https://play.google.com/console) (taxa única de US$ 25 e verificação de identidade).
2. **Criar app**: nome sugerido **Line Rush: Draw & Race** (já existe outro "Line Rush"), tipo **Jogo**, **Gratuito**.
3. **Ficha da loja principal**, com os arquivos da pasta `store/`:

   | Campo | Arquivo |
   |---|---|
   | Ícone do app (512×512) | `store/icone-512.png` |
   | Gráfico de recursos (1024×500) | `store/banner-1024x500.png` |
   | Capturas de tela do telefone | `store/capturas/*.png` (1080×1920) |

4. **Política de privacidade**: complete o `PRIVACY.md` e publique numa página pública (Google Sites, um Gist público ou o GitHub Pages de um repositório público). Cole o link na Play Console.
5. **Conteúdo do app**: anúncios = **Sim**; classificação indicativa (questionário); público-alvo (sugestão: 13 anos ou mais); **Segurança dos dados**: o SDK do AdMob coleta o ID de publicidade e dados de uso e diagnóstico para publicidade e análise.
6. **Teste fechado**: suba o `line-rush.aab` numa faixa de teste fechado e convide pelo menos **12 testadores**, que precisam continuar inscritos por **14 dias seguidos**. Essa regra vale para contas pessoais criadas depois de novembro de 2023.
7. Depois dos 14 dias, peça o acesso à **Produção** e envie o mesmo `.aab` (ou um mais novo).

## Problemas comuns

- **O workflow gerou só o APK**: falta algum dos quatro secrets `ANDROID_*`.
- **"Version code X has already been used"**: rode o workflow de novo; o número sobe sozinho.
- **Assinatura com erro**: confira se o alias é `line-rush` e se a senha está certa nos dois secrets de senha.
