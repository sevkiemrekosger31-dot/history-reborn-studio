// Select a frame from THIS master and typeset its real title. No web services.
'use strict';
const fs = require('node:fs'), os = require('node:os'), path = require('node:path');
const {execFileSync} = require('node:child_process');
const profiles = {
  h:['History Reborn','#ffca76','#130f0c','M4 29H56L30 9Z M9 34H16V53H9Z M26 34H33V53H26Z M43 34H50V53H43Z M4 56H56V62H4Z'],
  k:['KarmaVibe','#ff9947','#081824','M6 14H17V52H6Z M22 26L41 7H56L32 31L56 56H40L22 37Z'],
  d:['Dark Psychology','#ff879c','#1a0f21','M30 56L6 30C-6 11 18 -2 30 15C42 -2 66 11 54 30Z'],
  m:['Mystery Loop','#65edcf','#081723','M31 2A28 28 0 1 0 32 2ZM30 14A16 16 0 1 0 31 14ZM27 35H34L41 60H20Z'],
  f:['FactShock AI','#ffdf36','#0a1422','M29 1H56L36 26H52L9 64L23 34H6Z']
};
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const clean = s => s.replace(/#shorts\b/gi,'').replace(/[\x00-\x1f\x7f]/g,' ').replace(/\s+/g,' ').trim();
function caption(title) {
  let text = clean(title);
  if (!text || text.length > 110) throw Error('Invalid title');
  const parts = text.split(/(?<=[.!?])\s+|:\s+|\s+[|—]\s+/);
  // Never splice unrelated fragments or invent a new claim.
  if (parts.length > 1) {
    const enough = s => s.length >= 21 && s.split(' ').length >= 4;
    text = parts.find(s => s.endsWith('?') && enough(s)) || parts.find(enough) || text;
  }
  return text.replace(/\.$/,'').toUpperCase();
}
// Conservative advances for DejaVu Sans Bold. Balance complete words across lines.
const widths = [.774,.762,.734,.83,.683,.683,.821,.837,.372,.372,.775,.638,.995,.837,.85,.734,.85,.771,.72,.682,.812,.774,1.104,.771,.724,.726];
function advance(word,serif) {
  return Array.from(word).reduce((v,c) => v + (widths[c.charCodeAt(0)-65] ||
    (c===' '? .35 : /[.,!'’"]/u.test(c)? .4 : /[0-9?]/.test(c)? .71 : 1.05)),0) * (serif?1.12:1.01);
}
function layout(title,serif) {
  const words = caption(title).split(' ');
  const w = s => advance(s,serif);
  let best={score:-Infinity};
  // Enumerate up to four rows. Penalize orphan words and weak line endings.
  function split(start,lines) {
    if (start===words.length) {
      const sizes = lines.map(w), max = Math.max(...sizes);
      const px = Math.floor(Math.min(156,928/max,510/lines.length));
      let penalty = sizes.reduce((a,b)=>a+(1-b/max)**2,0)*18;
      for (const s of lines.slice(0,-1)) if (/(^| )(THE|A|AN|TO|WITH|ON|AT|IN|FOR|OF|BY|AND|MY|OUR|YOUR|HIS|HER|BOTH)$/.test(s)) penalty+=15;
      if (lines.length>2 && lines.slice(0,-1).some(s=>s.length<6)) penalty+=26;
      const score = px-penalty-(lines.length-1)*3;
      if (score > best.score) best={score,lines,px};
      return;
    }
    if (lines.length===4) return;
    for (let i=start+1;i<=words.length;i++) {
      if(lines.length===3 && i!==words.length) continue;
      split(i,lines.concat(words.slice(start,i).join(' ')));
    }
  }
  split(0,[]);
  return best;
}
function ff(args) {
  return execFileSync('ffmpeg',['-hide_banner','-loglevel','error','-nostdin','-threads','2',...args],
                      {timeout:22000,maxBuffer:12*1024*1024,stdio:['ignore','pipe','pipe']});
}
function pick(movie,profile) {
  // Score useful local detail and tonal separation in the picture above captions.
  const samples = ff(['-t','10','-i',movie,'-an','-vf','fps=1,scale=90:160,format=gray','-f','rawvideo','-']);
  let best=-Infinity, at=0;
  for (let n=0;n<Math.floor(samples.length/14400);n++) {
    let sum=0,sq=0,edges=0,count=0;
    for(let y=22;y<98;y++) for(let x=10;x<80;x++) {
      const i=n*14400+y*90+x,v=samples[i];
      sum+=v; sq+=v*v; edges+=Math.min(70,Math.abs(v-samples[i-1])+Math.abs(v-samples[i-90])); count++;
    }
    const mean=sum/count;
    const score=Math.sqrt(Math.max(0,sq/count-mean*mean)) + 1.45*edges/count - Math.abs(mean-128)*.21 - (profile==="k"?9:3)*n;
    if(score>best) {best=score; at=n+.5;}
  }
  if (!at) throw Error('No usable frame');
  return at;
}
function overlay(profile,title) {
  const [brand,accent,ink,symbol] = profiles[profile], serif=profile==='h';
  const {lines,px}=layout(title,serif);
  const first=1210 + (510 - lines.length*px)/2 + .82*px;
  const text=lines.map((s,i)=> {
    const focus = i===lines.length-1;
    return `<text x="68" y="${first+px*i}" fill="${focus?accent:'#fffdf8'}" font-size="${px}" font-weight="bold">${esc(s)}</text>`;
  }).join('');
  const family=serif?'DejaVu Serif':'DejaVu Sans';
  return `<svg xmlns="http://www.w3.org/2000/svg" width="2160" height="3840" viewBox="0 0 1080 1920">
    <defs>
      <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="${ink}" stop-opacity=".69"/><stop offset=".19" stop-color="${ink}" stop-opacity="0"/>
        <stop offset=".44" stop-color="${ink}" stop-opacity="0"/><stop offset=".54" stop-color="${ink}" stop-opacity=".38"/>
        <stop offset=".632" stop-color="${ink}"/><stop offset="1" stop-color="${ink}"/>
      </linearGradient>
    </defs>
    <rect width="1080" height="1920" fill="url(#fade)"/>
    <g transform="translate(66,92)">
      <path d="${symbol}" fill="${accent}" fill-rule="evenodd"/>
      <text x="78" y="46" font-family="DejaVu Sans" font-weight="bold" font-size="41" fill="#fff">${esc(brand)}</text>
    </g>
    <g fill="${accent}">
      <rect x="68" y="1150" width="125" height="12"/>
      <rect x="201" y="1150" width="15" height="12" opacity=".65"/>
      <rect x="224" y="1150" width="15" height="12" opacity=".35"/>
    </g>
    <g font-family="${family}">${text}</g>
  </svg>`;
}
function render(profile,movie,title,dest) {
  if(!Object.hasOwn(profiles,profile)) throw Error('Unknown profile');
  const dir=fs.mkdtempSync(path.join(os.tmpdir(),'short-cover-'));
  try {
    const file=path.join(dir,'type.svg');
    fs.writeFileSync(file,overlay(profile,title));
    const at=pick(movie,profile);
    const graph='[0:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,setsar=1,eq=contrast=1.04:saturation=1.09[frame];[frame][1:v]overlay=0:0:format=auto,format=yuvj420p';
    ff(['-ss',String(at),'-i',movie,'-i',file,'-filter_complex_threads','2','-filter_complex',graph,
        '-frames:v','1','-an','-q:v','3','-y',dest]);
    console.log('Shorts cover ready at '+at+'s');
  } finally {fs.rmSync(dir,{recursive:true,force:true});}
}
if (require.main === module) render(...process.argv.slice(2));
module.exports={caption,layout};
