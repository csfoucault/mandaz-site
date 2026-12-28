// Écrit le texte français dans forfaits.html et essai.html pour les robots qui ne lisent pas le JavaScript.
// À relancer après chaque changement de prix, de texte ou de version : node outils/preremplir.js
const fs=require('fs'),path=require('path'),R=path.resolve(__dirname,'..');
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 for(const [f,ids] of Object.entries({
  'forfaits.html':['t-retour','t-titre','t-slogan','t-intro','sel-edition','forfaits','t-notes','t-gerer','t-cond','t-cond2','t-fonctions-titre','t-fonctions-lead','fonctions','t-faq-titre','faq','t-final-titre','t-final-texte','lien-final','t-pied'],
  'essai.html':['retour','titre','intro','dl-titre','dl-texte','boutons','aide','cond']})){
  const p=await b.newPage(); await p.route(/^https?:/,r=>r.abort()); await p.goto('file://'+R+'/'+f);
  const v=await p.evaluate(l=>l.map(i=>document.getElementById(i).innerHTML),ids);
  const faq=f==='forfaits.html'?await p.evaluate(()=>TXT.fr.faq):null;
  let s=fs.readFileSync(R+'/'+f,'utf8'); const k=s.indexOf('<body'),j=s.lastIndexOf('<script>'); let t=s.slice(0,k),m=s.slice(k,j),z=s.slice(j);
  ids.forEach((id,i)=>{ const re=new RegExp('(<(\\w+)[^>]*\\sid="'+id+'"[^>]*>)(?:<!--p-->[\\s\\S]*?<!--/p-->)?(</\\2>)'); if(!re.test(m)) throw id; m=m.replace(re,(_,a,g,c)=>a+'<!--p-->'+v[i]+'<!--/p-->'+c); });
  m=m.replace('id="lien-final" href="#"','id="lien-final" href="essai.html"');
  if(faq){ const ld=JSON.stringify({"@context":"https://schema.org","@type":"FAQPage","inLanguage":"fr-CA","mainEntity":faq.map(([q,r])=>({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}}))});
   t=t.replace(/<script type="application\/ld\+json" id="ld-faq">[\s\S]*?<\/script>\n?/,'').replace('</head>',()=>'<script type="application/ld+json" id="ld-faq">'+ld+'</script>\n</head>'); }
  fs.writeFileSync(R+'/'+f,t+m+z); await p.close(); }
 await b.close();})().catch(e=>{console.error('ERREUR',e);process.exit(1)});
