import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ed import *
import subprocess, os
O = sys.argv[1] if len(sys.argv) > 1 else "sortie"; os.makedirs(O, exist_ok=True)
NUM, DATE, T = "011", "DÉC. 2026", 7
SLUG = "frais-bancaires-plafonds"
def nb(t): return f'<span style="white-space:nowrap;font:inherit;color:inherit">{t}</span>'
ER = '<sup class="o">er</sup>'
def e(n): return nb(f"{n}{S}€")
VU = f"consultées le {nb('3 décembre 2026')}"
F = f"{nb('service-public.gouv.fr')}, fiche F18777 «{S}Incidents de paiement{S}», vérifiée le {nb('30 septembre 2024')}"
CMF = "code monétaire et financier"
D6 = f"{nb('legifrance.gouv.fr')}, {CMF}, art. {nb('D133-6')} (en vigueur depuis le {nb(f'1{ER} novembre 2009')})"
R41 = f"{nb('legifrance.gouv.fr')}, {CMF}, art. {nb('R312-4-1')} (en vigueur depuis le {nb(f'1{ER} janvier 2014')})"
LAB = "font:700 22px/1.3 var(--font-texte);letter-spacing:.12em;text-transform:uppercase;color:var(--texte-doux)"

def bareme(rows):
    # Le tableau des plafonds : l'incident à gauche, le plafond en serif à droite, filets de journal.
    out = (f'<div style="display:flex;justify-content:space-between;padding:0 0 12px"><span style="{LAB}">L’incident</span>'
           f'<span style="{LAB}">Frais maximum</span></div><div style="border-top:2px solid var(--texte)">')
    for k, d, v in rows:
        out += (f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:32px;padding:18px 0 14px;border-bottom:1px solid var(--filet)">'
                f'<span style="font:700 34px/1.2 var(--font-texte)">{k}<span style="display:block;font-weight:400;font-size:26px;color:var(--texte-doux)">{d}</span></span>'
                f'<span style="font-family:var(--font-titre);font-size:70px;line-height:.9;color:var(--accent);font-style:italic;white-space:nowrap;padding-right:4px">{v}</span></div>')
    return out + '</div>'

def siAlors(rows):
    # Une ligne = un filet sur toute la largeur : la situation à gauche, l'effet en serif à droite.
    out = ''
    for i, (q, eff) in enumerate(rows):
        bord = "2px solid var(--texte)" if i == 0 else "1px solid var(--filet)"
        out += (f'<div style="display:grid;grid-template-columns:400px 1fr;column-gap:32px;align-items:baseline;border-top:{bord};padding:30px 0 26px">'
                f'<div style="font:700 31px/1.25 var(--font-texte)">{q}</div>'
                f'<div style="font-family:var(--font-titre);font-size:58px;line-height:1.02">{eff}</div></div>')
    return out + '<div style="border-top:1px solid var(--filet)"></div>'

def marge(m, t):
    return f'<div class="ed-marge"><div class="m">{m}</div><div class="t">{t}</div></div>'

pages = []
# 1 - Une : la promesse du titre, les trois plafonds en marge
pages.append(page("papier",
  tete("papier", NUM, DATE)
  + f'<div class="ed-corps"><p class="ed-rubrique">Les bases</p><div class="ed-g1"></div>'
    f'<h1 class="ed-titre" style="font-size:112px">Frais bancaires{S}: ce que la loi <em>plafonne.</em></h1><div class="ed-g1"></div>'
    f'<p class="ed-chapo ed-doux">Prélèvement rejeté, chèque sans provision, découvert dépassé{S}: ta banque peut facturer des frais, mais pas n’importe quel montant.</p>'
    f'<div style="flex:1"></div><p style="margin:0 0 18px;{LAB}">Trois plafonds</p>'
    + marge("Prélèvement", f'<p class="ed-texte">{e("20")} au plus par rejet.</p>') + '<div class="ed-g1"></div>'
    + marge("Chèque", f'<p class="ed-texte">{e("30")} ou {e("50")} selon son montant.</p>') + '<div class="ed-g1"></div>'
    + marge("Découvert", f'<p class="ed-texte">{e("8")} par opération, {e("80")} par mois.</p>')
    + '</div>'
  + pied(f"Sources{S}: {nb('service-public.gouv.fr')} (fiche F18777) et {nb('legifrance.gouv.fr')} ({CMF}), {VU}.", 1, T)))
# 2 - Le chiffre
pages.append(page("sapin",
  tete("sapin", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Le chiffre</p><div style="flex:1"></div>'
    f'<p class="ed-chiffre" style="color:var(--lime);font-size:300px">20<small>{S}€</small></p><div class="ed-g2"></div>'
    f'<p class="ed-inter" style="font-size:58px">C’est le maximum de frais pour un prélèvement ou un virement rejeté.<span class="ed-sup">1</span></p><div class="ed-g2"></div>'
    f'<p class="ed-texte ed-doux">Et jamais plus que le montant rejeté{S}: pour un prélèvement de <b>{e("12")}</b>, <b>{e("12")}</b> de frais au plus.</p></div>'
  + pied(f"1. {D6}{S}: les frais «{S}ne peuvent excéder le montant de l’ordre de paiement rejeté, dans la limite d’un plafond de 20{S}€{S}»{N}; {F}.", 2, T)))
# 3 - Le tableau des plafonds
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Les plafonds</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">Un incident, <em>un plafond.</em><span class="ed-sup">2</span></h2><div class="ed-g3"></div>'
    + bareme([("Prélèvement ou virement rejeté", "au plus le montant rejeté", e("20")),
              ("Chèque sans provision", f"d’un montant de {e('50')} ou moins", e("30")),
              ("Chèque sans provision", f"de plus de {e('50')}", e("50")),
              ("Commission d’intervention", "par opération", e("8")),
              ("Commission d’intervention", "par mois", e("80"))])
    + f'<div style="flex:1;min-height:36px"></div>'
    f'<p class="ed-texte ed-doux">Pour un rejet de prélèvement, le plafond couvre tous les frais, quel que soit leur nom.</p></div>'
  + pied(f"2. {F}{N}; {D6}, tous frais confondus{N}; {R41}.", 3, T)))
# 4 - Le texte de loi (source)
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Le texte</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre s">La commission d’intervention, <em>c’est quoi{S}?</em><span class="ed-sup" style="margin-left:.18em">3</span></h2><div class="ed-g1"></div>'
    f'<p class="ed-texte">Des frais pour traiter une opération qui sort des règles de ton compte, par exemple quand elle dépasse ton découvert autorisé.</p><div class="ed-g3"></div>'
    f'<div class="ed-coupure"><div class="src">Code monétaire et financier · Article R312-4-1</div><div class="date">En vigueur depuis le {nb(f"1{ER} janvier 2014")}</div>'
    f'<p class="titre" style="font-size:54px">«{S}[…] ne peuvent dépasser par compte bancaire un montant de 8{S}euros par opération et de 80{S}euros par mois.{S}»</p>'
    f'<div class="url" style="word-break:normal">legifrance.gouv.fr</div></div>'
    f'<div style="flex:1;min-height:48px"></div><p class="ed-texte ed-doux">Au-delà de {e("80")} dans le mois, la banque ne peut plus en facturer.</p></div>'
  + pied(f"3. {R41}, qui plafonne les commissions de l’article {nb('L312-1-3')}{N}; {F}, rubrique «{S}Découvert{S}». Texte cité tel que publié.", 4, T)))
# 5 - Si / alors : les rejets répétés
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Rejets répétés</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">Rejeté deux fois, <em>facturé une fois.</em><span class="ed-sup">4</span></h2><div class="ed-g2"></div>'
    + siAlors([("Ton prélèvement est présenté de nouveau et rejeté encore", "pas de nouveaux frais."),
               ("La banque les facture quand même", f'<em style="color:var(--accent)">elle doit te les rembourser.</em>'),
               ("Ton chèque est présenté plusieurs fois en 30 jours", "un seul incident de paiement.")])
    + f'<div style="flex:1"></div>'
    f'<p class="ed-texte ed-doux">Pour un chèque, les 30 jours partent du premier rejet.</p></div>'
  + pied(f"4. {F}{S}: «{S}Si le virement ou le prélèvement est de nouveau rejeté, la banque ne doit pas vous facturer de nouveaux frais. Si elle le fait, elle doit vous rembourser.{S}»{N}; {D6}.", 5, T)))
# 6 - Situation de fragilité financière
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Situation fragile</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">Un plafond de plus <em>pour tous les frais.</em><span class="ed-sup">5</span></h2><div class="ed-g3"></div>'
    + marge("Client fragile", f'<p class="ed-inter" style="font-size:88px">{e("25")} <span style="font-size:52px">par mois</span></p><p class="ed-texte ed-doux">Pour l’ensemble de tes frais d’incidents.</p>') + '<div class="ed-g2"></div>'
    + marge("Avec l’offre spécifique", f'<p class="ed-inter" style="font-size:88px">{e("20")} <span style="font-size:52px">par mois</span></p><p class="ed-texte ed-doux">Et {e("200")} par an. La commission d’intervention{S}: {e("4")} par opération.</p>') + '<div class="ed-g2"></div>'
    + f'<div style="flex:1"></div>'
    f'<p class="ed-texte ed-doux">L’offre spécifique est un compte prévu pour les clients fragiles. Les personnes reconnues surendettées sont considérées comme fragiles.</p></div>'
  + pied(f"5. {F}{S}: «{S}les personnes reconnues surendettées sont considérées comme étant en situation de fragilité financière{S}». Les autres critères sont fixés par l’art. {nb('R312-4-3')} du {CMF}.", 6, T)))
# 7 - Parlons-en + colophon
pages.append(page("sapin",
  tete("sapin", NUM, DATE, True)
  + f'<div class="ed-corps"><h2 class="ed-titre">Une question{S}? <em>Parlons-en.</em></h2><div class="ed-g1"></div>'
    f'<p class="ed-chapo ed-doux">Envoie ce post à quelqu’un qui vient d’avoir un prélèvement rejeté.</p><div style="flex:1"></div>'
    f'<div class="ed-colo"><div><h4>Sources</h4>'
    f'<p><b>service-public.gouv.fr</b>, fiche F18777 «{S}Incidents de paiement{S}», vérifiée le {nb("30 septembre 2024")}.</p>'
    f'<p><b>legifrance.gouv.fr</b>, {CMF}, articles {nb('D133-6')} (en vigueur depuis le {nb(f"1{ER} novembre 2009")}) et {nb('R312-4-1')} (en vigueur depuis le {nb(f"1{ER} janvier 2014")}).</p></div>'
    f'<div><h4>Ce post</h4><p>Rédaction{S}: Parlons Placement, décembre 2026. Sources {VU}.</p>'
    f'<p>Ce post décrit les plafonds fixés par la réglementation{S}; il ne met en avant aucune banque.</p>'
    f'<p>Contenu pédagogique. Ne constitue pas un conseil en investissement personnalisé.</p></div></div></div>'
  + pied("@parlonsplacement", 7, T, suite=False)))
if __name__ == '__main__':
  for i, pg in enumerate(pages, 1):
    h = os.path.abspath(f"{O}/page_{i}.html"); open(h, "w").write(doc(pg))
    subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render.py"), h, f"{O}/{SLUG}-{i:02d}.png", "1080", "1350"], check=True)
print("ok")
