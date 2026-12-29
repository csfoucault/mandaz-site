# Génère les pages de conseils. Lancer depuis la racine : python3 outils/articles.py
import json,re
S=open('conditions.html',encoding='utf-8').read()
ICO=re.search(r'<link rel="icon".*?>',S,re.S).group(0)
U='https://mandaz.ca/'
CSS='''<style>
:root{--fond:#F4F6F5;--surface:#fff;--encre:#22302C;--encre2:#5A6B65;--vert:#1F6B4A;--pale:#E4F0EA;--ligne:#DDE4E1}
@media (prefers-color-scheme:dark){:root{--fond:#141A18;--surface:#1D2623;--encre:#E6EDEA;--encre2:#9AADA6;--vert:#4DB886;--pale:#1F3A2F;--ligne:#2F3C37}}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--fond);color:var(--encre);font:17px/1.65 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:760px;margin:0 auto;padding:0 18px 50px}
h1,h2{font-family:Georgia,"Times New Roman",serif;line-height:1.25}
h1{color:var(--vert);font-size:clamp(28px,5vw,38px);margin:14px 0 8px}
h2{font-size:24px;margin:34px 0 8px}h3{font-size:18px;margin:20px 0 4px}
p,ul,ol,.t{margin:0 0 14px}ul,ol{padding-left:24px}li{margin-bottom:6px}
a{color:var(--vert)}.haut{display:flex;align-items:center;justify-content:space-between;padding:18px 0}
.haut a.m{display:flex;align-items:center;gap:10px;color:inherit;text-decoration:none;font:700 24px Georgia,serif}
.petit{color:var(--encre2);font-size:14.5px}.court{background:var(--pale);border-left:4px solid var(--vert);border-radius:10px;padding:16px 18px;margin:18px 0}
.t{overflow-x:auto}table{border-collapse:collapse;width:100%;background:var(--surface);font-size:15.5px}
th,td{border:1px solid var(--ligne);padding:9px 11px;text-align:left;vertical-align:top}th{background:var(--pale)}
.btn{display:inline-block;background:var(--vert);color:var(--fond);font-weight:700;text-decoration:none;border-radius:10px;padding:12px 22px}
.essai{background:var(--surface);border:1px solid var(--ligne);border-radius:14px;padding:20px;margin:34px 0}.essai h2{margin-top:0}
footer{border-top:1px solid var(--ligne);padding-top:16px;margin-top:30px}
</style>'''
RQ='https://www.revenuquebec.ca/fr/entreprises/taxes/tpstvh-et-tvq/'
A=[]
A.append(dict(f='logiciel-facturation-travailleur-autonome-quebec.html',
t="Quel logiciel de facturation choisir quand on est travailleur autonome au Québec ?",
d="Les critères pour choisir un logiciel de facturation au Québec : TPS et TVQ, factures bilingues, suivi du temps, données sur votre ordinateur et prix.",
b='''<p class="court"><b>En bref.</b> Choisissez selon votre besoin principal. Pour tenir des livres complets, prenez un logiciel comptable. Pour envoyer quelques factures par année, un modèle Word ou Excel peut suffire. Pour planifier vos semaines, chronométrer vos mandats, facturer avec TPS et TVQ et suivre vos paiements au même endroit, prenez un logiciel de gestion de mandats comme Mandaz.</p>
<p class="petit">Nous concevons Mandaz : cette page présente donc notre logiciel, mais les critères valent pour tous.</p>
<h2>Trois types d'outils, trois besoins</h2>
<div class="t"><table><tr><th>Type d'outil</th><th>Convient si vous voulez</th><th>À vérifier</th></tr>
<tr><td><b>Modèle Word ou Excel</b></td><td>Envoyer quelques factures simples</td><td>La numérotation, le calcul des taxes et le suivi des impayés se font à la main</td></tr>
<tr><td><b>Logiciel comptable</b></td><td>Tenir des livres complets : dépenses, conciliation bancaire, états financiers</td><td>Le prix selon les modules et le temps d'apprentissage</td></tr>
<tr><td><b>Logiciel de gestion de mandats</b></td><td>Organiser le travail, du premier appel au paiement</td><td>Votre comptable aura encore besoin de vos dépenses et de vos relevés</td></tr></table></div>
<h2>Sept questions à poser avant de choisir</h2>
<ol><li><b>Calcule-t-il la TPS et la TVQ séparément ?</b> Au Québec, la TPS est de 5 % et la TVQ de 9,975 %, chacune calculée sur le prix avant taxes.</li>
<li><b>Affiche-t-il vos numéros d'inscription ?</b> Vos clients inscrits en ont besoin pour récupérer leurs taxes. Voyez <a href="facture-tps-tvq-quebec.html">ce que doit contenir une facture</a>.</li>
<li><b>Peut-il facturer en français et en anglais ?</b> Idéalement, la langue se choisit client par client.</li>
<li><b>Gère-t-il les acomptes et les paiements partiels ?</b> C'est essentiel pour les mandats plus longs.</li>
<li><b>Suit-il votre temps ?</b> Un chronomètre lié au mandat évite d'oublier des heures.</li>
<li><b>Où sont vos données ?</b> Sur les serveurs d'une entreprise, ou sur votre ordinateur. Dans ce dernier cas, faites vos sauvegardes.</li>
<li><b>Combien coûte-t-il sur un an ?</b> Regardez le total annuel, les options payantes et les conditions d'annulation.</li></ol>
<h2>Ce que Mandaz fait</h2>
<ul><li>Planifier la semaine selon un <a href="objectif-revenus-semaine-travailleur-autonome.html">objectif de revenus</a></li>
<li>Chronométrer chaque mandat, à l'heure ou à forfait</li><li>Facturer avec TPS et TVQ, en français ou en anglais</li>
<li>Suivre les acomptes, les paiements partiels et les factures impayées</li><li>Coter les clients de 1 à 5 étoiles selon leur rapidité de paiement</li></ul>
<div class="t"><table><tr><th>Édition</th><th>Par mois</th><th>Par année</th><th>Pour qui</th></tr>
<tr><td>Métiers</td><td>12 $</td><td>99 $</td><td>Tous les travailleurs autonomes et petites entreprises de services</td></tr>
<tr><td>Comptable</td><td>16 $</td><td>173 $</td><td>Comptables et fiscalistes : suivi des déclarations de TPS et de TVQ des clients</td></tr></table></div>
<p class="petit">Prix en dollars canadiens, TPS et TVQ en sus. L'application Windows demande Windows 10 ou 11 (64 bits). Mandaz fonctionne hors ligne et vos dossiers restent sur votre ordinateur.</p>
<h2>Mandaz remplace-t-il un logiciel comptable ?</h2>
<p>Non. Mandaz s'occupe de vos mandats, de vos factures et de vos paiements. Pour la comptabilité complète, vous utilisez un logiciel comptable ou vous confiez vos livres à votre comptable. Les deux se complètent bien.</p>'''))
A.append(dict(f='facture-tps-tvq-quebec.html',
t="Que doit contenir une facture avec TPS et TVQ au Québec ?",
d="Les renseignements exigés sur une facture au Québec selon le montant, le calcul de la TPS (5 %) et de la TVQ (9,975 %) et le seuil de 30 000 $.",
b=f'''<p class="court"><b>En bref.</b> Mettez sur toutes vos factures votre nom, la date, le nom du client, la description du travail, le montant avant taxes, la TPS (5 %), la TVQ (9,975 %), le total, vos deux numéros d'inscription et vos modalités de paiement. Vous couvrez ainsi toutes les tranches de montant.</p>
<h2>Les renseignements exigés selon le montant</h2>
<p>Ces renseignements permettent à un client inscrit de demander ses crédits et ses remboursements de taxes. Le montant comprend les taxes.</p>
<div class="t"><table><tr><th>Renseignement</th><th>Moins de 100 $</th><th>100 $ à 499,99 $</th><th>500 $ ou plus</th></tr>
<tr><td>Votre nom ou nom commercial</td><td>Oui</td><td>Oui</td><td>Oui</td></tr>
<tr><td>Date de la facture</td><td>Oui</td><td>Oui</td><td>Oui</td></tr>
<tr><td>Montant total</td><td>Oui</td><td>Oui</td><td>Oui</td></tr>
<tr><td>Montant des taxes</td><td>TVQ seulement</td><td>Oui</td><td>Oui</td></tr>
<tr><td>Vos numéros de TPS et de TVQ</td><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><td>Description du bien ou du service</td><td>TVQ seulement</td><td>TVQ seulement</td><td>Oui</td></tr>
<tr><td>Nom du client</td><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><td>Modalités de paiement</td><td>Non</td><td>Non</td><td>Oui</td></tr></table></div>
<p class="petit">« TVQ seulement » : exigé pour la TVQ, mais pas pour la TPS. Des règles particulières visent notamment la restauration et le transport de personnes. Source : <a href="{RQ}perception-de-la-tps-et-de-la-tvq/preparation-des-factures/">Revenu Québec, Préparation des factures</a>.</p>
<h2>Comment calculer la TPS et la TVQ</h2>
<p>Les deux taxes se calculent sur le prix avant taxes. On n'ajoute pas la TPS avant de calculer la TVQ.</p>
<div class="t"><table><tr><th>Exemple</th><th>Montant</th></tr><tr><td>Prix avant taxes</td><td>1 000,00 $</td></tr><tr><td>TPS (5 %)</td><td>50,00 $</td></tr><tr><td>TVQ (9,975 %)</td><td>99,75 $</td></tr><tr><td><b>Total</b></td><td><b>1 149,75 $</b></td></tr></table></div>
<p>Pour retrouver le prix avant taxes, divisez le total par 1,14975.</p>
<h2>Dois-je facturer les taxes si je gagne moins de 30 000 $ ?</h2>
<p>En général, non. Vous êtes un petit fournisseur si vos ventes taxables ne dépassent pas 30 000 $ pendant un trimestre civil donné, ni pour l'ensemble des quatre trimestres civils précédents. Les ventes de vos associés peuvent compter. Certaines activités obligent à s'inscrire même sous ce seuil, et vous pouvez aussi choisir de vous inscrire. Tant que vous n'êtes pas inscrit, ne facturez ni TPS ni TVQ.</p>
<p class="petit">Source : <a href="{RQ}inscription-aux-fichiers-de-la-tps-et-de-la-tvq/">Revenu Québec, Inscription aux fichiers de la TPS et de la TVQ</a>.</p>
<h2>Et avec Mandaz ?</h2>
<p>Mandaz calcule la TPS et la TVQ, tient le registre de vos factures et suit les acomptes et les paiements partiels. La facture se fait en français ou en anglais, selon le client.</p>
<p class="petit">Information générale, sources consultées le 28 décembre 2026. Elle ne remplace pas un avis adapté à votre situation : consultez Revenu Québec ou votre comptable.</p>'''))
A.append(dict(f='objectif-revenus-semaine-travailleur-autonome.html',
t="Comment fixer un objectif de revenus par semaine quand on est travailleur autonome ?",
d="Une méthode simple pour fixer votre objectif de revenus par semaine et le transformer en heures et en mandats, avec un exemple chiffré.",
b='''<p class="court"><b>En bref.</b> Additionnez le revenu annuel voulu et vos dépenses d'entreprise, puis divisez par le nombre de semaines où vous travaillez vraiment. Divisez ensuite par votre taux horaire : vous obtenez les heures à facturer chaque semaine.</p>
<h2>Le calcul en trois étapes</h2>
<ol><li><b>Le total à facturer dans l'année :</b> le revenu voulu avant impôt, plus vos dépenses d'entreprise.</li>
<li><b>Vos semaines de travail :</b> 52, moins les vacances, les congés et les semaines tranquilles.</li>
<li><b>Vos heures facturables :</b> l'objectif de la semaine divisé par votre taux horaire.</li></ol>
<h2>Un exemple</h2>
<div class="t"><table><tr><th>Élément</th><th>Montant</th></tr><tr><td>Revenu voulu avant impôt</td><td>60 000 $</td></tr><tr><td>Dépenses d'entreprise</td><td>9 000 $</td></tr><tr><td>Total à facturer</td><td>69 000 $</td></tr><tr><td>Semaines travaillées</td><td>46</td></tr><tr><td><b>Objectif par semaine</b></td><td><b>1 500 $</b></td></tr><tr><td>À 60 $ l'heure</td><td>25 heures facturables</td></tr></table></div>
<p class="petit">Exemple fictif, avant TPS et TVQ. Les taxes perçues ne sont pas un revenu : mettez-les de côté.</p>
<h2>Pourquoi 25 heures et non 40 ?</h2>
<p>Les soumissions, les appels, les déplacements et l'administration prennent du temps que vous ne facturez pas toujours. Si l'objectif demande plus d'heures facturables que vous n'en avez, revoyez votre taux ou vos dépenses.</p>
<h2>Remplir la semaine dans le bon ordre</h2>
<ol><li>Placez d'abord les mandats qui ont une date limite.</li><li>Ajoutez ceux qui rapportent le plus pour le temps demandé.</li><li>À valeur égale, choisissez le client qui paie rapidement.</li><li>Arrêtez quand l'objectif est atteint et gardez une marge pour les imprévus.</li></ol>
<h2>Le faire avec Mandaz</h2>
<p>Vous inscrivez votre objectif et une jauge montre ce qui est déjà planifié. Mandaz suggère ensuite des mandats classés par rentabilité et tient compte de la rapidité de paiement de chaque client.</p>'''))
logo=re.search(r'<svg.*?</svg>',open('essai.html',encoding='utf-8').read().split('<body>')[1],re.S).group(0)
def typo(s):
    s=re.sub(r'(?<=[\d]) (?=[$%])','\u00a0',s); s=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',s)
    return re.sub(r' (?=[?!:;»](?:\s|<|$))','\u00a0',s).replace('« ','«\u00a0')
# Lien partenaire Jotform (programme Agence) : ne jamais afficher le taux ou le montant des commissions
JOTFORM=typo('''
<section><h2>Besoin d'un formulaire en ligne ?</h2><p>Pour recevoir des demandes de soumission ou des inscriptions, j'utilise Jotform. C'est d'ailleurs l'outil derrière le formulaire d'essai de Mandaz.</p><p><a href="https://www.jotform.com/?partner=csfoucault" target="_blank" rel="sponsored noopener">Découvrir Jotform</a></p><p class="petit">Je suis partenaire de Jotform et je peux être rémunéré si vous vous abonnez à partir de ce lien.</p></section>''')
for a in A:
    u=U+a['f']; img=U+'img/vente3-8eac89.jpg'
    ld={"@context":"https://schema.org","@type":"Article","headline":a['t'],"description":a['d'],"inLanguage":"fr-CA","datePublished":"2026-12-28","dateModified":"2026-12-28","mainEntityOfPage":u,"image":img,
        "author":{"@type":"Person","name":"Stéphane Foucault","jobTitle":"Comptable"},"publisher":{"@type":"Organization","name":"CS Foucault","url":U}}
    autres=''.join(f'<li><a href="{x["f"]}">{typo(x["t"])}</a></li>' for x in A if x is not a)
    h=f'''<!DOCTYPE html>
<html lang="fr-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{a['t']} | Mandaz</title>
{ICO}
<meta name="description" content="{a['d']}">
<link rel="canonical" href="{u}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Mandaz"><meta property="og:locale" content="fr_CA">
<meta property="og:title" content="{a['t']}"><meta property="og:description" content="{a['d']}"><meta property="og:url" content="{u}"><meta property="og:image" content="{img}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
{CSS}</head><body><main>
<div class="haut"><a class="m" href="index.html">{logo}Mandaz</a><a href="forfaits.html">Forfaits</a></div>
<article><h1>{typo(a['t'])}</h1>
<p class="petit">Par Stéphane Foucault, comptable en pratique depuis 2006 et concepteur de Mandaz · 28 décembre 2026</p>
{typo(a['b'])}</article>
<section class="essai"><h2>Essayez Mandaz gratuitement</h2><p>30 jours, sans carte de crédit. Vos données restent sur votre ordinateur.</p><a class="btn" href="essai.html">Commencer l'essai gratuit</a></section>
<section><h2>À lire aussi</h2><ul>{autres}</ul></section>{JOTFORM if a['f'].startswith('logiciel-facturation') else ''}
<footer class="petit">Mandaz, un produit de CS Foucault, Saint-Sixte (Québec) · <a href="mailto:info@mandaz.ca">info@mandaz.ca</a> · <a href="conditions.html">Conditions et confidentialité</a></footer>
</main></body></html>
'''
    open(a['f'],'w',encoding='utf-8').write(h)
