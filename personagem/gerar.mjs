// Gera o personagem no estilo "bonecos recortados" do vídeo de referência.
// Saída: saida/personagem.svg e saida/quadro.html (quadro 1080x1920 com fundo, legenda e etiqueta).
// Cada parte do corpo fica num <g id="..."> separado para virar rig de animação depois.
import { writeFileSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const AQUI = dirname(fileURLToPath(import.meta.url));

// ---------- paleta ----------
const C = {
  linha: '#231a2c',      // contorno (quase preto, puxado pro roxo como no ref)
  pelo: '#F1EDF5',       // pelo branco-lilás
  peloSombra: '#CEC4DD',
  peloEscuro: '#B3A6C6',
  cabelo: '#F7F4FA',
  cabeloSombra: '#D9CFE6',
  cabeloBrilho: '#FFFFFF',
  chifre: '#B9AEC8',
  chifreSombra: '#8F82A3',
  camisa: '#2C2635',
  camisaSombra: '#1B1722',
  camisaLuz: '#4A3F5C',
  calca: '#2A2431',
  calcaSombra: '#19151E',
  calcaLuz: '#463C52',
  rebite: '#9C93AA',
  olhoIris: '#F4C33A',
  olhoIrisEscuro: '#C9881A',
  marca: '#17121C',
  nariz: '#BBA9CC',
  aura: '#9D3BFF',
  auraClara: '#D49BFF',
  aro: '#B26BFF',
};
const SW = 6; // espessura do contorno em 1080p (o ref usa ~2–3 px em 434 px de largura)

// ---------- utilitários ----------
const tubo = (d, w, cor, extra = '') =>
  `<path d="${d}" fill="none" stroke="${C.linha}" stroke-width="${w + SW * 2}" stroke-linecap="round" stroke-linejoin="round"/>` +
  `<path d="${d}" fill="none" stroke="${cor}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${extra}/>`;

const forma = (d, cor, extra = '') =>
  `<path d="${d}" fill="${cor}" stroke="${C.linha}" stroke-width="${SW}" stroke-linejoin="round" stroke-linecap="round" ${extra}/>`;

const sombra = (d, cor, clip) => `<path d="${d}" fill="${cor}" clip-path="url(#${clip})"/>`;

function estrela(cx, cy, r, rot = 0) {
  const pts = [];
  for (let i = 0; i < 10; i++) {
    const a = (Math.PI / 5) * i - Math.PI / 2 + rot;
    const rr = i % 2 === 0 ? r : r * 0.45;
    pts.push(`${(cx + rr * Math.cos(a)).toFixed(1)},${(cy + rr * Math.sin(a)).toFixed(1)}`);
  }
  return `M${pts.join('L')}Z`;
}

// gerador pseudo-aleatório fixo (o quadro sai igual toda vez)
let semente = 7;
const rnd = () => ((semente = (semente * 16807) % 2147483647) / 2147483647);

// ---------- partes do personagem ----------

// Calça cargo larga (perna esquerda/direita do ponto de vista de quem olha)
const pernaE = 'M388,1118 C430,1110 500,1110 538,1116 L548,1352 C546,1480 540,1600 534,1716 C500,1738 420,1744 352,1734 C350,1600 356,1470 372,1340 Z';
const pernaD = 'M538,1116 C580,1110 650,1110 694,1120 C706,1250 714,1400 726,1520 C734,1610 740,1680 742,1730 C676,1744 600,1740 556,1722 C552,1600 548,1470 548,1352 Z';
const barraE = 'M352,1734 C350,1712 356,1690 366,1676 C400,1690 470,1694 534,1680 C540,1694 538,1712 534,1716 C500,1738 420,1744 352,1734 Z';
const barraD = 'M556,1722 C552,1704 552,1690 556,1680 C610,1694 690,1692 736,1676 C744,1696 744,1716 742,1730 C676,1744 600,1740 556,1722 Z';

const calca = `
<g id="calca">
  <clipPath id="clipPernaE"><path d="${pernaE}"/></clipPath>
  <clipPath id="clipPernaD"><path d="${pernaD}"/></clipPath>
  ${forma(pernaE, C.calca)}
  ${sombra('M470,1110 L560,1110 L560,1760 L470,1760 C500,1600 505,1400 470,1110Z', C.calcaSombra, 'clipPernaE')}
  ${sombra('M330,1110 L395,1110 C380,1300 372,1500 380,1760 L330,1760Z', C.calcaLuz, 'clipPernaE')}
  ${forma(pernaD, C.calca)}
  ${sombra('M540,1110 L600,1110 C590,1300 596,1500 610,1760 L540,1760Z', C.calcaSombra, 'clipPernaD')}
  ${sombra('M690,1110 L760,1110 L760,1760 L728,1760 C726,1500 712,1300 690,1110Z', C.calcaLuz, 'clipPernaD')}
  <!-- dobras -->
  <path d="M470,1380 C490,1400 500,1430 498,1470 M420,1600 C450,1620 490,1625 520,1612 M598,1400 C610,1440 612,1480 606,1520 M620,1630 C660,1645 700,1640 730,1628" fill="none" stroke="${C.linha}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
  <!-- barras amontoadas por cima das patas -->
  ${forma(barraE, C.calca)}
  ${forma(barraD, C.calca)}
  <path d="M400,1700 C420,1712 440,1714 456,1706 M486,1712 C500,1718 516,1716 526,1708 M600,1712 C620,1718 640,1716 652,1708 M680,1706 C700,1712 716,1710 728,1700" fill="none" stroke="${C.linha}" stroke-width="4" stroke-linecap="round" opacity=".8"/>
  <!-- bolsos cargo -->
  ${forma('M360,1436 L446,1440 L442,1568 L366,1572 Z', C.calca)}
  ${forma('M354,1420 L452,1424 L450,1470 L356,1468 Z', C.calcaLuz)}
  <circle cx="368" cy="1446" r="7" fill="${C.rebite}" stroke="${C.linha}" stroke-width="3"/>
  <circle cx="438" cy="1448" r="7" fill="${C.rebite}" stroke="${C.linha}" stroke-width="3"/>
  ${forma('M640,1466 L726,1462 L734,1590 L650,1596 Z', C.calca)}
  ${forma('M634,1448 L730,1444 L736,1492 L638,1496 Z', C.calcaLuz)}
  <circle cx="648" cy="1474" r="7" fill="${C.rebite}" stroke="${C.linha}" stroke-width="3"/>
  <circle cx="720" cy="1470" r="7" fill="${C.rebite}" stroke="${C.linha}" stroke-width="3"/>
  <!-- cós e zíper -->
  <path d="M538,1150 L546,1330" fill="none" stroke="${C.linha}" stroke-width="4" stroke-linecap="round"/>
</g>`;

// Patas (pés de bode, peludos, com dedos marcados)
const pata = (cx, espelho = false) => {
  const s = espelho ? -1 : 1;
  const x = (dx) => cx + dx * s;
  const d = `M${x(-92)},1752 C${x(-100)},1712 ${x(-60)},1690 ${x(-10)},1692 C${x(50)},1690 ${x(96)},1706 ${x(98)},1748 C${x(98)},1772 ${x(-90)},1774 ${x(-92)},1752Z`;
  return `
  ${forma(d, C.pelo)}
  <path d="M${x(-32)},1712 C${x(-36)},1730 ${x(-36)},1752 ${x(-34)},1768 M${x(30)},1712 C${x(34)},1730 ${x(36)},1752 ${x(34)},1768" fill="none" stroke="${C.linha}" stroke-width="5" stroke-linecap="round"/>
  <path d="M${x(-88)},1756 C${x(-40)},1770 ${x(40)},1770 ${x(96)},1752" fill="none" stroke="${C.peloSombra}" stroke-width="8" stroke-linecap="round" opacity=".9"/>`;
};
const patas = `<g id="patas">${pata(440)}${pata(648, true)}</g>`;

// Camiseta preta oversized, mangas rasgadas
const corpoCamisa = 'M360,720 C410,690 470,684 540,686 C610,684 676,690 724,722 C740,860 732,1000 722,1110 C726,1150 716,1196 712,1226 L690,1212 L672,1240 L648,1214 L620,1246 L596,1218 L566,1250 L540,1222 L508,1248 L486,1214 L456,1244 L432,1210 L404,1236 L384,1206 L368,1222 C362,1150 356,1080 358,1000 C350,900 352,800 360,720Z';
const mangaE = 'M372,716 C330,730 300,770 290,840 C284,880 282,910 286,944 L302,930 L314,958 L332,930 L350,962 L366,934 L384,952 L392,900 C392,840 390,780 372,716Z';
const mangaD = 'M708,716 C750,730 780,770 790,840 C796,880 798,910 794,944 L778,930 L766,958 L748,930 L730,962 L714,934 L696,952 L688,900 C688,840 690,780 708,716Z';

const camisa = `
<g id="camisa">
  <clipPath id="clipCamisa"><path d="${corpoCamisa}"/></clipPath>
  <clipPath id="clipMangaE"><path d="${mangaE}"/></clipPath>
  <clipPath id="clipMangaD"><path d="${mangaD}"/></clipPath>
  ${forma(corpoCamisa, C.camisa)}
  ${sombra('M540,690 C600,760 640,900 650,1260 L740,1260 L740,690Z', C.camisaSombra, 'clipCamisa')}
  ${sombra('M330,700 C372,720 392,800 398,1260 L330,1260Z', C.camisaLuz, 'clipCamisa')}
  <!-- dobras da camiseta -->
  <path d="M470,760 C480,820 470,900 452,960 M600,780 C590,850 596,930 620,1000 M430,1060 C470,1090 520,1100 560,1088 M600,1120 C630,1140 660,1150 690,1140 M470,1150 C480,1180 476,1200 470,1214" fill="none" stroke="${C.linha}" stroke-width="4" stroke-linecap="round" opacity=".75"/>
  <!-- rasgo no peito -->
  ${forma('M626,1060 L640,1046 L652,1062 L666,1050 L660,1074 L644,1080 Z', C.peloSombra)}
  ${forma(mangaE, C.camisa)}
  ${sombra('M260,700 C300,720 320,800 318,980 L260,980Z', C.camisaLuz, 'clipMangaE')}
  ${forma(mangaD, C.camisa)}
  ${sombra('M700,700 C730,760 746,850 744,980 L820,980 L820,700Z', C.camisaSombra, 'clipMangaD')}
  <!-- rasgo na manga direita (aparece o pelo) -->
  ${forma('M742,830 L756,816 L770,834 L784,824 L778,852 L758,858 Z', C.peloSombra)}
  <!-- gola -->
  <path d="M472,700 C500,724 580,724 608,700" fill="none" stroke="${C.linha}" stroke-width="${SW}" stroke-linecap="round"/>
  <path d="M478,712 C505,736 575,736 602,712" fill="none" stroke="${C.camisaLuz}" stroke-width="5" stroke-linecap="round"/>
</g>`;

// Braços (tubos de pelo) com as mãos enfiadas no bolso
const bracos = `
<g id="bracoE">${tubo('M330,930 C326,1010 336,1080 366,1140 C384,1180 402,1230 414,1270', 58, C.pelo)}
  <path d="M312,960 C310,1010 318,1060 338,1100" fill="none" stroke="${C.peloSombra}" stroke-width="16" stroke-linecap="round"/></g>
<g id="bracoD">${tubo('M750,930 C754,1010 744,1080 714,1140 C696,1180 678,1230 666,1270', 58, C.pelo)}
  <path d="M766,960 C768,1010 762,1060 744,1100" fill="none" stroke="${C.peloSombra}" stroke-width="16" stroke-linecap="round"/></g>
<!-- boca do bolso por cima do pulso -->
${forma('M374,1262 C398,1250 436,1252 456,1268 C446,1294 400,1298 376,1288 Z', C.calca)}
${forma('M624,1268 C644,1252 682,1250 706,1262 C704,1288 660,1294 626,1288 Z', C.calca)}
`;

// Pescoço
const pescoco = `<g id="pescoco">${forma('M492,606 L588,606 L594,712 C564,728 516,728 486,712 Z', C.pelo)}
  <path d="M500,640 C520,668 560,668 580,640 L582,690 C556,704 524,704 498,690Z" fill="${C.peloSombra}"/></g>`;

// Orelhas compridas e caídas
const orelhaE = 'M412,430 C372,440 340,480 330,540 C320,600 326,660 340,700 C352,728 392,730 404,700 C420,650 426,560 430,470 Z';
const orelhaD = 'M668,430 C708,440 740,480 750,540 C760,600 754,660 740,700 C728,728 688,730 676,700 C660,650 654,560 650,470 Z';
const orelhas = `
<g id="orelhaE">
  <clipPath id="clipOrelhaE"><path d="${orelhaE}"/></clipPath>
  ${forma(orelhaE, C.pelo)}
  ${sombra('M300,430 C345,470 360,560 360,740 L300,740Z', C.peloSombra, 'clipOrelhaE')}
  <path d="M396,500 C386,560 382,620 376,680" fill="none" stroke="${C.peloSombra}" stroke-width="10" stroke-linecap="round"/>
</g>
<g id="orelhaD">
  <clipPath id="clipOrelhaD"><path d="${orelhaD}"/></clipPath>
  ${forma(orelhaD, C.pelo)}
  ${sombra('M780,430 C735,470 720,560 720,740 L780,740Z', C.peloSombra, 'clipOrelhaD')}
  <path d="M684,500 C694,560 698,620 704,680" fill="none" stroke="${C.peloSombra}" stroke-width="10" stroke-linecap="round"/>
</g>`;

// Chifres curvos
const chifreE = 'M430,372 C398,330 374,268 384,204 C390,166 412,140 442,122 C428,166 430,216 452,258 C466,286 484,310 504,330 Z';
const chifreD = 'M650,372 C682,330 706,268 696,204 C690,166 668,140 638,122 C652,166 650,216 628,258 C614,286 596,310 576,330 Z';
const chifres = `
<g id="chifres">
  <clipPath id="clipChifreE"><path d="${chifreE}"/></clipPath>
  <clipPath id="clipChifreD"><path d="${chifreD}"/></clipPath>
  ${forma(chifreE, C.chifre)}
  ${sombra('M370,120 C392,210 420,300 470,372 L370,372Z', C.chifreSombra, 'clipChifreE')}
  <path d="M396,250 C414,256 432,252 444,242 M396,204 C410,210 424,208 432,200 M414,296 C432,302 452,298 466,286" fill="none" stroke="${C.linha}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
  ${forma(chifreD, C.chifre)}
  ${sombra('M710,120 C688,210 660,300 610,372 L710,372Z', C.chifreSombra, 'clipChifreD')}
  <path d="M684,250 C666,256 648,252 636,242 M684,204 C670,210 656,208 648,200 M666,296 C648,302 628,298 614,286" fill="none" stroke="${C.linha}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
</g>`;

// Cabeça redonda (como no ref) com focinho discreto e tufos nas bochechas
const cabecaD = 'M540,316 C626,316 694,384 694,470 C694,520 676,560 646,590 C620,614 584,628 540,628 C496,628 460,614 434,590 C404,560 386,520 386,470 C386,384 454,316 540,316Z';
const cabeca = `
<g id="cabeca">
  <clipPath id="clipCabeca"><path d="${cabecaD}"/></clipPath>
  <!-- tufos das bochechas -->
  ${forma('M396,530 L372,548 L398,556 L380,578 L410,576 L404,598 L432,588 Z', C.pelo)}
  ${forma('M684,530 L708,548 L682,556 L700,578 L670,576 L676,598 L648,588 Z', C.pelo)}
  ${forma(cabecaD, C.pelo)}
  ${sombra('M380,470 C390,560 470,610 560,612 C620,612 660,590 700,540 L700,640 L380,640Z', C.peloSombra, 'clipCabeca')}
  <!-- focinho: área levemente mais clara + nariz -->
  <ellipse cx="540" cy="580" rx="62" ry="40" fill="${C.pelo}" clip-path="url(#clipCabeca)"/>
</g>`;

// Rosto: olhos meio fechados (cara de tédio), marcas pretas embaixo dos olhos, boquinha emburrada
const olho = (cx, cy, espelho = false) => {
  const s = espelho ? -1 : 1;
  const x = (dx) => cx + dx * s;
  return `
  <path d="M${x(-26)},${cy} C${x(-18)},${cy - 18} ${x(18)},${cy - 18} ${x(26)},${cy - 2} C${x(18)},${cy + 14} ${x(-16)},${cy + 16} ${x(-26)},${cy}Z" fill="#fff" stroke="${C.linha}" stroke-width="4"/>
  <circle cx="${x(4)}" cy="${cy + 1}" r="12" fill="${C.olhoIris}" stroke="${C.linha}" stroke-width="3"/>
  <circle cx="${x(4)}" cy="${cy + 1}" r="5.5" fill="${C.linha}"/>
  <circle cx="${x(8)}" cy="${cy - 3}" r="3" fill="#fff"/>
  <!-- pálpebra pesada -->
  <path d="M${x(-30)},${cy - 2} C${x(-20)},${cy - 22} ${x(20)},${cy - 22} ${x(30)},${cy - 4} L${x(30)},${cy - 30} L${x(-30)},${cy - 30}Z" fill="${C.pelo}"/>
  <path d="M${x(-30)},${cy - 1} C${x(-18)},${cy - 9} ${x(16)},${cy - 9} ${x(30)},${cy - 4}" fill="none" stroke="${C.linha}" stroke-width="6" stroke-linecap="round"/>
  <!-- marcas pretas -->
  <path d="M${x(-12)},${cy + 16} L${x(-4)},${cy + 16} L${x(-14)},${cy + 62} Z" fill="${C.marca}"/>
  <path d="M${x(4)},${cy + 15} L${x(10)},${cy + 15} L${x(6)},${cy + 44} Z" fill="${C.marca}"/>
  <path d="M${x(-24)},${cy + 12} L${x(-19)},${cy + 15} L${x(-30)},${cy + 40} Z" fill="${C.marca}"/>`;
};
const rosto = `
<g id="rosto">
  ${olho(480, 506)}
  ${olho(600, 506, true)}
  <!-- nariz -->
  <path d="M524,556 C532,550 548,550 556,556 C556,566 546,574 540,576 C534,574 524,566 524,556Z" fill="${C.nariz}" stroke="${C.linha}" stroke-width="4" stroke-linejoin="round"/>
  <path d="M540,576 L540,590" stroke="${C.linha}" stroke-width="4" stroke-linecap="round"/>
  <!-- boca emburrada com presinha -->
  <path d="M514,600 C522,592 530,592 540,598 C550,592 558,592 566,600" fill="none" stroke="${C.linha}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M552,596 L556,608 L560,596" fill="#fff" stroke="${C.linha}" stroke-width="3" stroke-linejoin="round"/>
</g>`;

// Cabelo branco bagunçado e fofo (prioridade: ficar bonitinho).
// Feito de mechas pontudas separadas, como cabelo de anime: cada mecha = base + ponta + largura + curva.
function mecha(bx, by, tx, ty, w, curva, cor = C.cabelo, sombraLinha = true) {
  const dx = tx - bx, dy = ty - by, L = Math.hypot(dx, dy);
  const nx = -dy / L, ny = dx / L; // perpendicular
  const bLx = bx + nx * w, bLy = by + ny * w, bRx = bx - nx * w, bRy = by - ny * w;
  const mx = bx + dx * 0.55 + nx * curva, my = by + dy * 0.55 + ny * curva;
  const cLx = mx + nx * w * 0.75, cLy = my + ny * w * 0.75, cRx = mx - nx * w * 0.75, cRy = my - ny * w * 0.75;
  const f = (n) => n.toFixed(1);
  const lados = `M${f(bLx)},${f(bLy)} Q${f(cLx)},${f(cLy)} ${f(tx)},${f(ty)} Q${f(cRx)},${f(cRy)} ${f(bRx)},${f(bRy)}`;
  // linha de volume dentro da mecha (sai da base e some antes da ponta)
  const vx1 = bx + dx * 0.15 + nx * (curva * 0.3 + w * 0.25), vy1 = by + dy * 0.15 + ny * (curva * 0.3 + w * 0.25);
  const vx2 = bx + dx * 0.7 + nx * (curva * 0.6), vy2 = by + dy * 0.7 + ny * (curva * 0.6);
  const vol = sombraLinha ? `<path d="M${f(vx1)},${f(vy1)} Q${f(mx)},${f(my)} ${f(vx2)},${f(vy2)}" fill="none" stroke="${C.cabeloSombra}" stroke-width="${Math.max(3.5, w * 0.14).toFixed(1)}" opacity=".9" stroke-linecap="round"/>` : '';
  return `<path d="${lados} Z" fill="${cor}"/>${vol}<path d="${lados}" fill="none" stroke="${C.linha}" stroke-width="${SW}" stroke-linejoin="round" stroke-linecap="round"/>`;
}
function coroa() {
  // ângulo (graus, 0 = pra cima), comprimento, largura, curva — da lateral esquerda pra direita
  const m = [[-112, 170, 54, 22], [-84, 176, 60, 14], [-54, 172, 64, -30], [-22, 166, 62, -26],
             [10, 170, 60, 24], [42, 172, 64, 30], [76, 176, 60, -14], [112, 170, 54, -22]];
  const cx = 540, cy = 412;
  // desenha de fora pra dentro, pra as do meio ficarem por cima
  const ordem = [0, 7, 1, 6, 2, 5, 3, 4];
  return ordem.map((i) => {
    const [ang, comp, w, curva] = m[i];
    const r = (ang * Math.PI) / 180;
    const bx = cx + Math.sin(r) * 70, by = cy - Math.cos(r) * 70;
    const tx = cx + Math.sin(r) * comp, ty = cy - Math.cos(r) * comp * 0.92;
    return mecha(bx, by, tx, ty, w, curva, Math.abs(ang) > 100 ? C.cabeloSombra : C.cabelo);
  }).join('');
}
const cabelo = `
<g id="cabelo">
  <!-- mechas laterais compridas (caem por cima das orelhas) -->
  ${mecha(404, 410, 366, 604, 30, -14)}
  ${mecha(676, 410, 714, 604, 30, 14)}
  ${mecha(418, 420, 404, 560, 24, -6)}
  ${mecha(662, 420, 676, 560, 24, 6)}
  <!-- coroa: mechas gordas em leque formando a silhueta fofa -->
  ${coroa()}
  <!-- miolo (sem contorno) costura as bases -->
  <ellipse cx="540" cy="392" rx="128" ry="66" fill="${C.cabelo}"/>
  <path d="M446,346 C484,318 522,310 556,312 M592,326 C622,336 646,354 660,376" fill="none" stroke="${C.cabeloSombra}" stroke-width="7" stroke-linecap="round"/>
  <!-- brilho -->
  <path d="M488,322 C506,310 526,304 546,304" fill="none" stroke="${C.cabeloBrilho}" stroke-width="10" stroke-linecap="round"/><path d="M566,306 L580,308" stroke="${C.cabeloBrilho}" stroke-width="10" stroke-linecap="round"/>
  <!-- antena (ahoge) -->
  <path d="M542,262 C548,214 590,196 604,214 C614,230 594,242 582,228" fill="none" stroke="${C.linha}" stroke-width="${12 + SW}" stroke-linecap="round"/>
  <path d="M542,262 C548,214 590,196 604,214 C614,230 594,242 582,228" fill="none" stroke="${C.cabelo}" stroke-width="12" stroke-linecap="round"/>
  <!-- franja: mechas soltas, os olhos espiam entre elas -->
  ${mecha(424, 392, 392, 522, 30, -10)}
  ${mecha(458, 382, 446, 486, 30, -6)}
  ${mecha(498, 372, 516, 494, 32, 6)}
  ${mecha(626, 382, 638, 486, 30, 8)}
  ${mecha(582, 372, 566, 494, 32, -6)}
  ${mecha(658, 392, 690, 522, 30, 10)}
  ${mecha(540, 368, 538, 520, 30, -8)}
</g>`;

// Sobrancelhas por cima da franja (no ref, a expressão depende delas)
const sobrancelhas = `<g id="sobrancelhas">
  <path d="M460,478 C472,480 484,482 496,487" fill="none" stroke="${C.linha}" stroke-width="8" stroke-linecap="round" opacity=".9"/>
  <path d="M620,478 C608,480 596,482 584,487" fill="none" stroke="${C.linha}" stroke-width="8" stroke-linecap="round" opacity=".9"/>
</g>`;

// Borda de luz roxa (rim light vindo da aura, como os contornos brilhantes do ref)
const rimLight = `<g id="luz" opacity=".85" style="mix-blend-mode:screen">
  <path d="M290,846 C286,880 284,910 286,940" fill="none" stroke="${C.auraClara}" stroke-width="5" stroke-linecap="round"/>
  <path d="M790,846 C794,880 796,910 794,940" fill="none" stroke="${C.auraClara}" stroke-width="5" stroke-linecap="round"/>
  <path d="M352,1730 C350,1600 356,1470 372,1340 M742,1726 C740,1680 734,1610 726,1520" fill="none" stroke="${C.auraClara}" stroke-width="5" stroke-linecap="round"/>
  <path d="M336,540 C328,600 330,660 342,700 M744,540 C752,600 750,660 738,700" fill="none" stroke="${C.auraClara}" stroke-width="5" stroke-linecap="round"/>
</g>`;

const personagem = `
<g id="personagem">
  <ellipse cx="545" cy="1756" rx="250" ry="34" fill="#000" opacity=".45"/>
  ${patas}
  ${calca}
  ${camisa}
  ${bracos}
  ${pescoco}
  ${orelhas}
  ${chifres}
  ${cabeca}
  ${rosto}
  ${cabelo}
  ${sobrancelhas}
  ${rimLight}
</g>`;

// ---------- cenário (estilo dos quadros "sombra" do ref: roxo escuro + aura + estrelas) ----------
semente = 7;
let estrelas = '';
for (let i = 0; i < 26; i++) {
  const lado = i % 2 === 0 ? -1 : 1;
  const x = 540 + lado * (330 + rnd() * 200);
  const y = 80 + rnd() * 1700;
  const r = 14 + rnd() * 30;
  estrelas += `<path d="${estrela(x, y, r, rnd() * 0.6)}" fill="#fff" filter="url(#brilho)"/>`;
}
let poeira = '';
for (let i = 0; i < 90; i++) {
  const x = rnd() * 1080, y = rnd() * 1920, r = 1 + rnd() * 3.5;
  poeira += `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${r.toFixed(1)}" fill="${rnd() > 0.5 ? C.auraClara : '#7b3cff'}" opacity="${(0.3 + rnd() * 0.6).toFixed(2)}"/>`;
}
let runas = '';
for (let i = 0; i < 36; i++) {
  const a = (Math.PI * 2 * i) / 36;
  const x = 545 + Math.cos(a) * 330, y = 1762 + Math.sin(a) * 62;
  runas += `<rect x="${(x - 5).toFixed(0)}" y="${(y - 3).toFixed(0)}" width="10" height="6" rx="2" fill="${C.auraClara}" opacity=".8"/>`;
}

const fundo = `
<defs>
  <radialGradient id="gFundo" cx="50%" cy="52%" r="70%">
    <stop offset="0" stop-color="#3a1466"/>
    <stop offset=".55" stop-color="#170a2c"/>
    <stop offset="1" stop-color="#07040d"/>
  </radialGradient>
  <filter id="desfoque" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="50"/></filter>
  <filter id="desfoqueM" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
  <filter id="brilho" x="-100%" y="-100%" width="300%" height="300%">
    <feGaussianBlur stdDeviation="6" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>
<rect width="1080" height="1920" fill="url(#gFundo)"/>
<path d="M120,200 C200,500 90,800 180,1100 C240,1300 150,1500 220,1800 M960,160 C880,460 990,760 900,1060 C840,1280 930,1480 860,1820" fill="none" stroke="#6b2bbf" stroke-width="3" opacity=".35"/>
${poeira}
<ellipse cx="540" cy="1020" rx="300" ry="820" fill="${C.aura}" opacity=".55" filter="url(#desfoque)"/>
<ellipse cx="540" cy="1050" rx="210" ry="700" fill="${C.auraClara}" opacity=".35" filter="url(#desfoqueM)"/>
<ellipse cx="545" cy="1762" rx="340" ry="66" fill="none" stroke="${C.aro}" stroke-width="5" filter="url(#brilho)"/>
<ellipse cx="545" cy="1762" rx="290" ry="52" fill="none" stroke="${C.aro}" stroke-width="3" opacity=".8"/>
${runas}
${estrelas}`;

const svg = (conteudo, w = 1080, h = 1920, vb = `0 0 1080 1920`) =>
  `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="${vb}">${conteudo}</svg>`;

writeFileSync(join(AQUI, 'saida/personagem.svg'), svg(personagem, 1080, 1920));

// Quadro de estilo completo, com etiqueta "Lv" sobre a cabeça e legenda no padrão do ref
const fonte = readFileSync(join(AQUI, 'fonts/roboto-condensed-latin-800-normal.woff2')).toString('base64');
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:RC;src:url(data:font/woff2;base64,${fonte}) format('woff2');font-weight:800}
html,body{margin:0;background:#000}
.quadro{position:relative;width:1080px;height:1920px;overflow:hidden}
.etq{position:absolute;left:50%;top:46px;transform:translateX(-50%);background:rgba(20,14,26,.82);border:2px solid rgba(255,255,255,.18);border-radius:30px;padding:8px 22px;font:800 30px RC;color:#fff;white-space:nowrap}
.etq b{color:#F5C542;margin-right:12px}
.leg{position:absolute;left:0;right:0;top:960px;text-align:center;font:800 76px/1 RC;color:#fff;letter-spacing:.5px;
  text-shadow:0 0 3px #000,0 4px 0 #000,0 6px 14px rgba(0,0,0,.8),3px 0 0 #000,-3px 0 0 #000,0 -3px 0 #000}
.leg em{font-style:normal;color:#F5B731}
</style></head><body><div class="quadro">
${svg(fundo + personagem)}
<div class="etq"><b>Lv 1</b>???</div>
<div class="leg">A <em>SOMBRA</em> ACORDOU.</div>
</div></body></html>`;
writeFileSync(join(AQUI, 'saida/quadro.html'), html);
console.log('ok');
