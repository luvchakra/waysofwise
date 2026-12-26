#!/usr/bin/env node
/* Draws the app's pictures from the site's own logo and characters: the TV home screen banner (320x180, with the app's
   name, as Google Play asks), the icon, and the 1280x720 banner, 1024x500 feature
   graphic and 512 icon for the Play Store page (store/). The TV screenshots there come from store_shots.js.
   node tv-app/make_art.js   (needs Playwright with Chromium) */
const path = require('path'), {chromium} = require('playwright');
const ROOT = path.join(__dirname, '..'), RES = path.join(__dirname, 'app/src/main/res'), url = p => 'file://' + path.join(ROOT, p);
const face = (n, x, y, s) => `<img src="${url(`img/home/${n}.webp`)}" style="position:absolute;left:${x}px;top:${y}px;width:${s}px;height:${s}px;border-radius:50%;border:2.5px solid #fff;box-sizing:border-box;object-fit:cover">`;
const banner = `<div style="position:relative;width:320px;height:180px;overflow:hidden;background:radial-gradient(90% 120% at 0 0,#6b3a1d,transparent 60%),radial-gradient(90% 120% at 100% 0,#4b3a8c,transparent 60%),#1d1220">
<img src="${url('img/logo/mark.svg')}" style="position:absolute;left:18px;top:20px;width:44px;height:44px">
<div style="position:absolute;left:18px;top:72px;font:800 29px/1.02 'Baloo 2';color:#fff6ea">The Ways<br>of the Wise</div>
<div style="position:absolute;left:18px;top:140px;font:700 12px/1.2 'Baloo 2';color:#ffd166">Little stories. Big wisdom.</div>
${face('vedas', 184, 18, 66)}${face('superstitions', 242, 58, 66)}${face('whisker', 176, 82, 82)}</div>`;
const feature = `<div style="position:relative;width:1024px;height:500px;overflow:hidden;background:radial-gradient(90% 120% at 0 0,#6b3a1d,transparent 60%),radial-gradient(90% 120% at 100% 0,#4b3a8c,transparent 60%),#1d1222">
<img src="${url('img/logo/mark.svg')}" style="position:absolute;left:64px;top:76px;width:104px;height:104px">
<div style="position:absolute;left:64px;top:204px;font:800 76px/1.02 'Baloo 2';color:#fff6ea">The Ways<br>of the Wise</div>
<div style="position:absolute;left:66px;top:380px;font:700 30px/1.2 'Baloo 2';color:#ffd166">Little stories. Big wisdom.</div>
${face('vedas', 560, 50, 190)}${face('superstitions', 758, 140, 190)}${face('whisker', 540, 236, 224)}</div>`;
// the fonts go inside the page: a page opened from disk can't load them from another folder
const fs = require('fs'), FONTS = fs.readFileSync(path.join(ROOT, 'fonts/fonts.css'), 'utf8').replace(/url\(['"]?([^'")]+)['"]?\)/g, (m, f) => `url(data:font/woff2;base64,${fs.readFileSync(path.join(ROOT, 'fonts', path.basename(f))).toString('base64')})`);
(async () => {
  const b = await chromium.launch();
  const draw = async (html, w, h, scale, out) => {
    const p = await b.newPage({viewport: {width: w, height: h}, deviceScaleFactor: scale});
    fs.writeFileSync('/tmp/wotw_art.html', `<style>${FONTS}</style><body style="margin:0">${html}`);
    await p.goto('file:///tmp/wotw_art.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    await p.screenshot({path: path.join(__dirname, out)}); await p.close();
  };
  const icon = s => `<img src="${url('img/app/maskable-512.png')}" style="width:${s}px;height:${s}px;display:block">`;
  await draw(banner, 320, 180, 1, path.relative(__dirname, RES) + '/drawable-xhdpi/banner.png');
  await draw(banner, 320, 180, 2, path.relative(__dirname, RES) + '/drawable-xxxhdpi/banner.png');
  await draw(banner, 320, 180, 4, 'store/tv-banner-1280x720.png');
  await draw(feature, 1024, 500, 1, 'store/feature-graphic-1024x500.png');
  await draw(icon(160), 160, 160, 1, path.relative(__dirname, RES) + '/mipmap-xhdpi/ic_launcher.png');
  await draw(icon(320), 320, 320, 1, path.relative(__dirname, RES) + '/mipmap-xxxhdpi/ic_launcher.png');
  await draw(icon(512), 512, 512, 1, 'store/icon-512.png');
  await b.close();
})();
