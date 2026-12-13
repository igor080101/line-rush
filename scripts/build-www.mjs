// Gera a pasta www/ (usada pelo app Android) a partir de src/index.html.
// Troca o Three.js e as fontes da internet por cópias locais, para o jogo funcionar offline.
import { readFileSync, writeFileSync, mkdirSync, copyFileSync, rmSync } from 'node:fs';
import { dirname, join } from 'node:path';

const root = new URL('..', import.meta.url).pathname;
const www = join(root, 'www');
const nm = join(root, 'node_modules');
rmSync(www, { recursive: true, force: true });
mkdirSync(join(www, 'vendor', 'fonts'), { recursive: true });

let html = readFileSync(join(root, 'src', 'index.html'), 'utf8');

// Three.js local
copyFileSync(join(nm, 'three/build/three.min.js'), join(www, 'vendor/three.min.js'));
html = html.replace(
  /<script src="https:\/\/cdnjs\.cloudflare\.com\/ajax\/libs\/three\.js\/r128\/three\.min\.js"><\/script>/,
  '<script src="vendor/three.min.js"></script>'
);

// Fontes locais (Fontsource)
const fonts = [
  ['@fontsource/russo-one', '400.css'],
  ['@fontsource/barlow', '500.css'],
  ['@fontsource/barlow', '600.css'],
  ['@fontsource/barlow', '700.css'],
];
let css = '';
for (const [pkg, file] of fonts) {
  const src = readFileSync(join(nm, pkg, file), 'utf8');
  for (const m of src.matchAll(/url\(\.\/files\/([^)]+)\)/g)) {
    copyFileSync(join(nm, pkg, 'files', m[1]), join(www, 'vendor/fonts', m[1]));
  }
  css += src.replaceAll('./files/', './') + '\n';
}
writeFileSync(join(www, 'vendor/fonts/fonts.css'), css);
html = html
  .replace(/<link rel="preconnect"[^>]*>\n?/g, '')
  .replace(/<link href="https:\/\/fonts\.googleapis\.com[^>]*>/, '<link rel="stylesheet" href="vendor/fonts/fonts.css">');

if (/cdnjs|googleapis/.test(html)) throw new Error('Ainda há links externos no HTML');

// IDs reais do AdMob (opcional): vêm de variáveis de ambiente, como os secrets do GitHub Actions.
// Sem elas, o app usa os IDs de teste do Google.
const { ADMOB_APP_ID, ADMOB_INTERSTITIAL, ADMOB_REWARDED } = process.env;
if (ADMOB_INTERSTITIAL && ADMOB_REWARDED) {
  const ids = /^ca-app-pub-\d+\/\d+$/;
  if (!ids.test(ADMOB_INTERSTITIAL) || !ids.test(ADMOB_REWARDED)) throw new Error('IDs de bloco do AdMob inválidos');
  html = html
    .replace("interstitial:'ca-app-pub-3940256099942544/1033173712'", `interstitial:'${ADMOB_INTERSTITIAL}'`)
    .replace("rewarded:'ca-app-pub-3940256099942544/5224354917'", `rewarded:'${ADMOB_REWARDED}'`)
    .replace(/ test:true,/, ' test:false,');
  console.log('AdMob: usando os blocos de anúncio reais');
}
if (ADMOB_APP_ID) {
  if (!/^ca-app-pub-\d+~\d+$/.test(ADMOB_APP_ID)) throw new Error('ID do app AdMob inválido');
  const strings = join(root, 'android/app/src/main/res/values/strings.xml');
  const xml = readFileSync(strings, 'utf8').replace(/(<string name="admob_app_id">)[^<]*(<\/string>)/, `$1${ADMOB_APP_ID}$2`);
  writeFileSync(strings, xml);
  console.log('AdMob: ID do app real aplicado');
}
writeFileSync(join(www, 'index.html'), html);
console.log('www/ gerado');
