import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ed import *
import subprocess, os
O = sys.argv[1] if len(sys.argv) > 1 else "sortie"; os.makedirs(O, exist_ok=True)
NUM, DATE, T = "009", "DÉC. 2026", 7
SLUG = "credit-conso-retractation"
def nb(t): return f'<span style="white-space:nowrap;font:inherit;color:inherit">{t}</span>'
ER = '<sup class="o">er</sup>'
def j(n): return nb(f"{n}{S}jours")
VU = f"consultés le {nb(f'1{ER} décembre 2026')}"
CC = "Code de la consommation"
EV = f"en vigueur depuis le {nb('20 novembre 2026')}"
LAB = "font:700 22px/1.3 var(--font-texte);letter-spacing:.12em;text-transform:uppercase;color:var(--texte-doux)"

def quatorze():
    # Les 14 jours calendaires du délai, le dernier en sapin.
    cells = "".join(f"<span class='{'b k' if d == 14 else ''}'>{d}</span>" for d in range(1, 15))
    return f'<style>.cal14 span{{height:150px;font-size:40px;padding:18px 20px}}</style><div class="ed-cal cal14">{cells}</div>'

def siAlors(rows):
    # Une ligne = un filet sur toute la largeur : la situation à gauche, l'effet en serif à droite.
    out = ''
    for i, (q, eff) in enumerate(rows):
        bord = "2px solid var(--texte)" if i == 0 else "1px solid var(--filet)"
        out += (f'<div style="display:grid;grid-template-columns:360px 1fr;column-gap:32px;align-items:baseline;border-top:{bord};padding:28px 0 24px">'
                f'<div style="font:700 31px/1.25 var(--font-texte)">{q}</div>'
                f'<div style="font-family:var(--font-titre);font-size:60px;line-height:1.02">{eff}</div></div>')
    return out + '<div style="border-top:1px solid var(--filet)"></div>'

pages = []
# 1 - Une : l'idée reçue, barrée
pages.append(page("papier",
  tete("papier", NUM, DATE)
  + f'<div class="ed-corps"><p class="ed-rubrique">Les bases</p><div class="ed-g1"></div>'
    f'<h1 class="ed-titre" style="font-size:112px">Crédit conso{S}: tu as <em>{j(14)} pour changer d’avis.</em></h1><div class="ed-g1"></div>'
    f'<p class="ed-chapo ed-doux">Prêt personnel, crédit renouvelable, achat à crédit en magasin{S}: une fois l’offre acceptée, la loi te laisse encore {j(14)} pour te rétracter.</p>'
    f'<div style="flex:1"></div><p style="margin:0 0 22px;{LAB}">L’idée reçue</p>'
    f'<div class="ed-barres"><p class="ed-barre">«{S}Une fois signé,</p><p class="ed-barre">c’est trop tard.{S}»</p></div></div>'
  + pied(f"Sources{S}: {CC} (legifrance.gouv.fr), service-public.gouv.fr, {VU}.", 1, T)))
# 2 - La règle : 14 jours calendaires
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">La règle</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">{j(14)} calendaires, <em>sans te justifier.</em><span class="ed-sup">1</span></h2><div class="ed-g3"></div>'
    + quatorze()
    + f'<div class="ed-g1"></div><div class="ed-cal-l"><span><i style="background:var(--fond-2)"></i>un jour du délai</span>'
      f'<span><i style="background:var(--sapin);box-shadow:inset 0 0 0 4px var(--lime)"></i>le 14<sup class="o">e</sup> et dernier jour</span></div>'
    f'<div style="flex:1"></div>'
    f'<p class="ed-texte">Calendaires{S}: tous les jours comptent, week-ends compris. Le délai part de l’acceptation de l’offre, ou de la réception des conditions du contrat si elle arrive plus tard.</p></div>'
  + pied(f"1. {CC}, article L312-19, I et II, {EV} (legifrance.gouv.fr). Le texte dit «{S}sans motifs{S}»{S}: tu n’as pas à expliquer pourquoi.", 2, T)))
# 3 - Comment faire
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Comment faire</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">Le formulaire est <em>joint au contrat.</em><span class="ed-sup">2</span></h2><div class="ed-g3"></div>'
    f'<div class="ed-fleche"><div class="quand">Le formulaire détachable</div><div class="effet">joint à ton exemplaire du contrat de crédit.</div>'
    f'<div class="quand">Ou une lettre</div><div class="effet">le modèle de {nb("service-public.gouv.fr")}, en recommandé avec accusé de réception.</div></div>'
    f'<div style="flex:1"></div><p class="ed-texte ed-doux">Ce qui compte, c’est la date d’envoi{S}: ta rétractation doit partir avant la fin des {j(14)}.</p></div>'
  + pied(f"2. {CC}, articles {nb('L312-21')} (formulaire) et {nb('L312-19')}, IV (date d’envoi){N}; service-public.gouv.fr, modèle de lettre «{S}Rétractation d’un crédit à la consommation{S}», vérifié le {nb('11 mai 2026')}.", 3, T)))
# 4 - Le chiffre
pages.append(page("sapin",
  tete("sapin", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Le chiffre</p><div style="flex:1"></div>'
    f'<p class="ed-chiffre" style="color:var(--lime);font-size:300px">30<small>{S}jours</small></p><div class="ed-g2"></div>'
    f'<p class="ed-inter" style="font-size:58px">C’est le délai maximum pour rendre l’argent déjà versé, après l’envoi de ta rétractation.<span class="ed-sup">3</span></p><div class="ed-g2"></div>'
    f'<p class="ed-texte ed-doux">Tu rends le capital et les intérêts courus depuis le versement, au taux du contrat. Pas de pénalité, sauf des frais non récupérables payés par le prêteur à une administration.</p></div>'
  + pied(f"3. {CC}, article L312-26, {EV}{N}: «{S}au plus tard trente jours après avoir envoyé la notification de la rétractation au prêteur{S}».", 4, T)))
# 5 - Cas particuliers (si / alors)
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Cas particuliers</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">Trois situations <em>à connaître.</em></h2><div class="ed-g2"></div>'
    + siAlors([("Ton crédit finance un achat (crédit affecté)", f'la vente est annulée aussi.<span class="ed-sup">4</span>'),
               ("Tu n’as reçu ni l’offre ni les informations obligatoires", f'le délai court jusqu’à {nb(f"12{S}mois")} et {j(14)}.<span class="ed-sup">5</span>'),
               ("Le prêteur ne t’a pas informé de ce droit", f'le délai <em style="color:var(--accent)">n’expire pas.</em><span class="ed-sup">5</span>')])
    + f'<div style="flex:1"></div>'
    f'<p class="ed-texte ed-doux">Cas 2 et 3{S}: offres de crédit émises depuis le {nb("20 novembre 2026")}, date d’entrée en vigueur de la réforme.</p></div>'
  + pied(f"4. {nb('service-public.gouv.fr')}, modèle de lettre «{S}Rétractation d’un crédit affecté{S}», vérifié le {nb('11 mai 2026')}. 5. {CC}, article L312-19, III{N}; réforme{S}: {nb('service-public.gouv.fr')}, fiche F2440, vérifiée le {nb(f'1{ER} juillet 2026')}.", 5, T)))
# 6 - Le texte + à retenir
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Le texte</p><div class="ed-g1"></div>'
    f'<div class="ed-coupure"><div class="src">legifrance.gouv.fr · {CC}</div><div class="date">Article L312-19, {EV}</div>'
    f'<p class="titre" style="font-size:58px">«{S}L’emprunteur peut se rétracter sans motifs d’un contrat de crédit dans un délai de quatorze jours calendaires.{S}»</p>'
    f'<div class="url" style="word-break:normal">legifrance.gouv.fr/codes/id/LEGISCTA000032226214</div></div>'
    f'<div style="flex:1"></div><p style="margin:0 0 6px;{LAB}">À retenir</p>'
    f'<ol class="ed-liste"><li><div><b>{j(14)} calendaires, sans motif</b><span>À partir de l’acceptation de l’offre.</span></div></li>'
    f'<li><div><b>Un formulaire est joint au contrat</b><span>Ou une lettre recommandée.</span></div></li>'
    f'<li><div><b>{j(30)} pour rendre l’argent</b><span>S’il a déjà été versé, intérêts compris.</span></div></li></ol></div>'
  + pied("Texte cité tel que publié sur legifrance.gouv.fr. Lien complet en légende.", 6, T)))
# 7 - Parlons-en + colophon
pages.append(page("sapin",
  tete("sapin", NUM, DATE, True)
  + f'<div class="ed-corps"><h2 class="ed-titre">Une question{S}? <em>Parlons-en.</em></h2><div class="ed-g1"></div>'
    f'<p class="ed-chapo ed-doux">Envoie ce post à quelqu’un qui vient de signer un crédit.</p><div style="flex:1"></div>'
    f'<div class="ed-colo"><div><h4>Sources</h4>'
    f'<p><b>legifrance.gouv.fr</b>, {CC}, articles {nb('L312-19')}, {nb('L312-21')} et {nb('L312-26')}, version {EV}.</p>'
    f'<p><b>service-public.gouv.fr</b>, modèles de lettre «{S}Rétractation d’un crédit à la consommation{S}» et «{S}Rétractation d’un crédit affecté{S}», vérifiés le {nb("11 mai 2026")}{N}; fiche F2440, vérifiée le {nb(f"1{ER} juillet 2026")}.</p></div>'
    f'<div><h4>Ce post</h4><p>Rédaction{S}: Parlons Placement, décembre 2026. Sources {VU}.</p>'
    f'<p>Ce post décrit un droit prévu par la loi{S}; il ne présente aucun crédit ni aucun prêteur.</p>'
    f'<p>Contenu pédagogique. Ne constitue pas un conseil en investissement personnalisé.</p></div></div></div>'
  + pied("@parlonsplacement", 7, T, suite=False)))
if __name__ == '__main__':
  for i, pg in enumerate(pages, 1):
    h = os.path.abspath(f"{O}/page_{i}.html"); open(h, "w").write(doc(pg))
    subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render.py"), h, f"{O}/{SLUG}-{i:02d}.png", "1080", "1350"], check=True)
print("ok")
