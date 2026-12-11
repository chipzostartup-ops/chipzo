#!/usr/bin/env node
// Builds the re-skinned Blogger theme from the original template.
// Every section and widget of the original stays in place (so Blogger keeps
// rendering them); only CSS, scripts and the visible chrome are replaced.
//
//   node build-reskin.js [original.xml] [output.xml]
const fs = require('fs');
const path = require('path');

const here = __dirname;
const input = process.argv[2] || path.join(here, '..', 'backup-original-theme-2026-12-03.xml');
const output = process.argv[3] || path.join(here, '..', 'chipzo-premium-theme.xml');
const part = f => fs.readFileSync(path.join(here, f), 'utf8').replace(/\r\n/g, '\n');

let t = fs.readFileSync(input, 'utf8').replace(/\r\n/g, '\n');

function once(label, find) {
  const i = t.indexOf(find);
  if (i < 0) throw new Error(`${label}: marker not found`);
  if (t.indexOf(find, i + 1) >= 0) throw new Error(`${label}: marker found more than once`);
  return i;
}
function insertBefore(label, marker, text) {
  const i = once(label, marker);
  t = t.slice(0, i) + text + t.slice(i);
}
function replaceBetween(label, start, end, replacement, { keepEnd = false } = {}) {
  const s = once(label + ' start', start);
  const e = t.indexOf(end, s + start.length);
  if (e < 0) throw new Error(`${label}: end marker not found`);
  t = t.slice(0, s) + replacement + t.slice(keepEnd ? e : e + end.length);
}

// 1. Google Analytics was included twice: keep the first copy only.
const ga = /\s*<!-- Google tag \(gtag\.js\) -->\s*<script async='async' src='https:\/\/www\.googletagmanager\.com\/gtag\/js\?id=G-NVD5ZQE6D9'\/>\s*<script>[\s\S]*?<\/script>/g;
const gaBlocks = t.match(ga) || [];
if (gaBlocks.length < 1) throw new Error('GA block not found');
let seen = 0;
t = t.replace(ga, m => (seen++ === 0 ? m : ''));

// 2. Viewport: allow pinch zoom.
t = t.replace("<meta content='width=device-width, initial-scale=1, minimum-scale=1, maximum-scale=1' name='viewport'/>",
  "<meta content='width=device-width, initial-scale=1' name='viewport'/>\n    <meta content='#07549B' name='theme-color'/>");

// 3. Fonts: drop Space Grotesk / Open Sans / Font Awesome, load Fira Sans.
replaceBetween('fonts', "<link href='https://fonts.googleapis.com/css2?family=Inter:wght@400;600&amp;family=Space+Grotesk", "/>",
  "<link href='https://fonts.googleapis.com' rel='preconnect'/>\n<link crossorigin='anonymous' href='https://fonts.gstatic.com' rel='preconnect'/>\n" +
  // Non-blocking: media=print until loaded (display=swap keeps text visible); noscript fallback.
  "<link href='https://fonts.googleapis.com/css2?family=Fira+Sans:wght@400;500;600;700;800&amp;display=swap' media='print' onload=\"this.media='all'\" rel='stylesheet'/>\n" +
  "<noscript><link href='https://fonts.googleapis.com/css2?family=Fira+Sans:wght@400;500;600;700;800&amp;display=swap' rel='stylesheet'/></noscript>");
const openSans = /\s*<!-- Google Fonts -->\s*<link href='\/\/fonts\.googleapis\.com\/css\?family=Open\+Sans[^>]*\/>/;
if (!openSans.test(t)) throw new Error('Open Sans link not found');
t = t.replace(openSans, '');
t = t.replace(/\s*<link href='https:\/\/stackpath\.bootstrapcdn\.com\/font-awesome\/4\.7\.0\/css\/font-awesome\.min\.css' rel='stylesheet'\/>/, '');

// 4. Skin: keep the header + Theme Designer variable definitions, replace all CSS rules.
const skinS = once('skin', '<b:skin');
const cdataS = t.indexOf('<![CDATA[', skinS) + 9;
const skinE = t.indexOf('</b:skin>', skinS);
const cdataE = t.lastIndexOf(']]>', skinE);
const skinBody = t.slice(cdataS, cdataE);
const lastVar = Math.max(skinBody.lastIndexOf('<Variable'), skinBody.lastIndexOf('</Group>'));
const varsEnd = skinBody.indexOf('*/', lastVar) + 2;
if (lastVar < 0 || varsEnd < 2) throw new Error('variable definitions not found in skin');
const kept = skinBody.slice(0, varsEnd);
t = t.slice(0, cdataS) + kept + '\n\n' + part('chipzo.css') + '\n' + t.slice(cdataE);

// 5. Old extra stylesheet right after the skin (inside the !isLayoutMode block).
{
  const after = t.indexOf('</b:skin>');
  const s = t.indexOf('<style>', after);
  const e = t.indexOf('</style>', s);
  const block = t.slice(s, e);
  if (!block.includes('.firstcharacter')) throw new Error('unexpected style block after skin');
  t = t.slice(0, s) + t.slice(e + '</style>'.length);
}

// 6. Theme "Global Variables" script (only used by the removed theme JS).
replaceBetween('global vars', '<!-- Global Variables -->', '</script>', '');

// 7. Body: our header/hero before the old markup.
insertBefore('top chrome', '<!-- Theme Options -->', part('chrome-top.xml') + '\n');

// 8. Blog1 main includable -> Chipzo cards / post view (other includables stay for comments).
{
  const w = once('Blog1', "<b:widget id='Blog1'");
  const s = t.indexOf("<b:includable id='main' var='this'>", w);
  const e = t.indexOf('</b:includable>', s) + '</b:includable>'.length;
  if (s < 0 || s > t.indexOf('</b:widget>', w)) throw new Error('Blog1 main includable not found');
  t = t.slice(0, s) + part('blog-main.xml').trim() + t.slice(e);
}

// 8b. Sidebar: Popular Posts and Categories widgets move into the visible sidebar.
{
  const take = id => {
    const s = once(id, `<b:widget id='${id}'`);
    const e = t.indexOf('</b:widget>', s) + '</b:widget>'.length;
    const block = t.slice(s, e);
    t = t.slice(0, s) + t.slice(e);
    return block;
  };
  // The original template limited Categories to its demo labels, so it listed nothing.
  const only = "<b:widget-setting name='showType'>USER_SELECTED</b:widget-setting>";
  const all = "<b:widget-setting name='showType'>ALL</b:widget-setting>";
  const l = once('Label3 settings', "<b:widget id='Label3'");
  const k = t.indexOf(only, l);
  if (k < 0 || k > t.indexOf('</b:widget>', l)) throw new Error('Label3 showType not found');
  t = t.slice(0, k) + all + t.slice(k + only.length);
  const side = part('sidebar.xml').replace('%%POPULAR%%', () => take('PopularPosts2')).replace('%%LABELS%%', () => take('Label3'));
  insertBefore('sidebar', '<!-- Sidebar Wrapper -->', side);
}

// 8c. Homepage meta description, only when Blogger's own setting is empty.
{
  const marker = "<b:include data='blog' name='all-head-content'/>";
  const i = once('head', marker) + marker.length;
  t = t.slice(0, i) + "\n    <b:if cond='data:view.isHomepage and !data:view.description'><meta content='Chipzo: VLSI interview questions, design guides and career resources for ECE students and freshers.' name='description'/></b:if>" + t.slice(i);
}

// 9. CTA band + footer before the old footer strip (kept: menu links + template credit).
insertBefore('bottom chrome', '<!-- Footer Wrapper -->', part('chrome-bottom.xml') + '\n');

// 10. Old scripts (jQuery, sticky sidebar, obfuscated theme JS, pagination, Facebook SDK) -> Chipzo JS.
replaceBetween('scripts', '<!-- Main Scripts -->', '<!-- Overlay and Back To Top -->',
  "<!-- Chipzo scripts -->\n<button aria-label='Back to top' id='cz-top' type='button'>&#8593;</button>\n" +
  '<script>\n//<![CDATA[\n' + part('chipzo.js') + '\n//]]>\n</script>\n', { keepEnd: true });

// 11. Dead Google+ button: its undeclared namespace makes the file invalid XML.
t = t.replace(/ *<g:plusone [^>]*>/g, '');

// 12. AdSense readiness: empty the old template's third-party ad stubs and demo text.
for (const id of ['HTML1', 'HTML2', 'HTML5', 'HTML16', 'HTML17']) {
  const s = once(id, `<b:widget id='${id}'`);
  const e = t.indexOf('</b:widget>', s);
  const content = /(<b:widget-setting name='content'><!\[CDATA\[)[\s\S]*?(\]\]><\/b:widget-setting>)/;
  const block = t.slice(s, e);
  if (!content.test(block)) throw new Error(`${id}: content setting not found`);
  t = t.slice(0, s) + block.replace(content, '$1$2').replace("visible='true'", "visible='false'") + t.slice(e);
}

// 13. Policy pages now live on this blog; update the old template menus too.
t = t.replace(/https:\/\/chipzostartup\.blogspot\.com(\/p\/(?:disclaimer|terms-and-conditions)\.html)/g, 'https://chipzovlsi.blogspot.com$1');

// 14. Accessibility: page language, main landmark, names for icon-only links, iframe title.
t = t.replace(/<html b:css='false'/, "<html lang='en' b:css='false'");
t = t.replace("<div class='row' id='content-wrapper'>", "<div class='row' id='content-wrapper' role='main'>");
t = t.replace(/expr:title='data:link\.name' target='_blank'\/>/g, "expr:aria-label='data:link.name' expr:title='data:link.name' target='_blank'/>");
t = t.replace(/(<iframe allowtransparency='allowtransparency' class='blogger-iframe-colorize blogger-comment-from-post')/g, "$1 title='Comment form'");

// 15. Homepage title, and link preview tags (Blogger already writes og:url, og:title, og:description).
{
  const img = 'https://cdn.jsdelivr.net/gh/chipzostartup-ops/chipzo@main/brand/share-image.png';
  const title = '<title><data:view.title.escaped/></title>';
  if (!t.includes(title)) throw new Error('title tag not found');
  t = t.replace(title, "<b:if cond='data:view.isHomepage'><title>Chipzo – VLSI Interview Prep &amp; Career Guides for Freshers</title><b:else/>" + title + '</b:if>' +
    "<meta content='Chipzo' property='og:site_name'/>" +
    "<b:if cond='data:view.isPost'><meta content='article' property='og:type'/><b:else/><meta content='website' property='og:type'/></b:if>" +
    "<meta content='summary_large_image' name='twitter:card'/>" +
    "<b:if cond='!data:view.featuredImage'><meta content='" + img + "' property='og:image'/><meta content='1200' property='og:image:width'/><meta content='630' property='og:image:height'/><meta content='" + img + "' name='twitter:image'/></b:if>");
}

// 16. Accessibility: the old post widgets' image links need a name.
t = t.replace(/<a class='post-image-link' expr:href='data:post\.url'>/g,
  "<a class='post-image-link' expr:aria-label='data:post.title' expr:href='data:post.url'>");

fs.writeFileSync(output, t, 'utf8');

// Report
let h = 0; for (const c of t) h = (h * 31 + c.codePointAt(0)) >>> 0;
const count = re => (t.match(re) || []).length;
console.log('wrote', output);
console.log('chars', t.length, 'hash', h);
console.log('sections', count(/<b:section /g), 'widgets', count(/<b:widget /g));
console.log('GA loaders', count(/gtag\/js\?id=G-NVD5ZQE6D9/g), '| obfuscated JS left', t.includes('_0xfc16'), '| jQuery left', t.includes('jquery.min.js'));
