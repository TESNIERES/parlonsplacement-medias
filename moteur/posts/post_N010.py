import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ed import *
import subprocess, os
O = sys.argv[1] if len(sys.argv) > 1 else "sortie"; os.makedirs(O, exist_ok=True)
NUM, DATE, T = "010", "DÉC. 2026", 8
SLUG = "lep-qui-y-a-droit"
def nb(t): return f'<span style="white-space:nowrap;font:inherit;color:inherit">{t}</span>'
ER = '<sup class="o">er</sup>'
# Espace fine insécable des milliers, élargie : seule, elle disparaît presque en Instrument Serif.
TH = f'<span style="font:inherit;color:inherit;margin-left:.12em">{N}</span>'
def e(n): return nb(n.replace(" ", TH) + f"{S}€")
def p(t): return nb(f"{t}{S}%")
VU = f"consultées le {nb('2 décembre 2026')}"
F = f"{nb('service-public.gouv.fr')}, fiche F2367 «{S}Livret d’épargne populaire (LEP){S}», vérifiée le {nb(f'1{ER} août 2026')}"
A = f"{nb('service-public.gouv.fr')}, actualité A18261 du {nb('8 avril 2026')}"
LAB = "font:700 22px/1.3 var(--font-texte);letter-spacing:.12em;text-transform:uppercase;color:var(--texte-doux)"

def plafonds(rows):
    # Le tableau des plafonds : les parts à gauche, le plafond en serif à droite, filets de journal.
    out = (f'<div style="display:flex;justify-content:space-between;padding:0 0 12px"><span style="{LAB}">Ton foyer fiscal</span>'
           f'<span style="{LAB}">Plafond de revenu</span></div><div style="border-top:2px solid var(--texte)">')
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
        out += (f'<div style="display:grid;grid-template-columns:360px 1fr;column-gap:32px;align-items:baseline;border-top:{bord};padding:30px 0 26px">'
                f'<div style="font:700 32px/1.25 var(--font-texte)">{q}</div>'
                f'<div style="font-family:var(--font-titre);font-size:62px;line-height:1.02">{eff}</div></div>')
    return out + '<div style="border-top:1px solid var(--filet)"></div>'

def marge(m, t):
    return f'<div class="ed-marge"><div class="m">{m}</div><div class="t">{t}</div></div>'

pages = []
# 1 - Une : la question, les trois conditions en marge
pages.append(page("papier",
  tete("papier", NUM, DATE)
  + f'<div class="ed-corps"><p class="ed-rubrique">Les bases</p><div class="ed-g1"></div>'
    f'<h1 class="ed-titre" style="font-size:112px">LEP{S}: qui a le droit <em>d’en ouvrir un{S}?</em></h1><div class="ed-g1"></div>'
    f'<p class="ed-chapo ed-doux">Le livret d’épargne populaire est réservé aux foyers sous un plafond de revenus. Le chiffre qui compte est sur ton avis d’impôt.</p>'
    f'<div style="flex:1"></div><p style="margin:0 0 18px;{LAB}">Trois conditions</p>'
    + marge("Domicile", '<p class="ed-texte">Être fiscalement domicilié en France.</p>') + '<div class="ed-g1"></div>'
    + marge("Revenus", '<p class="ed-texte">Un revenu fiscal de référence sous le plafond.</p>') + '<div class="ed-g1"></div>'
    + marge("Foyer", '<p class="ed-texte">Ne pas être à la charge fiscale de tes parents.</p>')
    + '</div>'
  + pied(f"Sources{S}: {nb('service-public.gouv.fr')} (fiche F2367 et actualité A18261), {VU}.", 1, T)))
# 2 - Le chiffre
pages.append(page("sapin",
  tete("sapin", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Le chiffre</p><div style="flex:1"></div>'
    f'<p class="ed-chiffre" style="color:var(--lime);font-size:250px">{nb(f"23{TH}028")}<small>{S}€</small></p><div class="ed-g2"></div>'
    f'<p class="ed-inter" style="font-size:58px">C’est le plafond de revenu fiscal de référence pour une personne seule, en métropole, {nb("en 2026.")}<span class="ed-sup">1</span></p><div class="ed-g2"></div>'
    f'<p class="ed-texte ed-doux">Il était de <b>{e("22 823")}</b> avant cette mise à jour. Au-dessus, la banque ne peut pas t’ouvrir de LEP.</p></div>'
  + pied(f"1. {A}, «{S}Quels sont les plafonds de revenus pour ouvrir un livret d’épargne populaire en 2026{S}?{S}»{N}; {F}.", 2, T)))
# 3 - Le tableau des plafonds
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Les plafonds 2026</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">Plus de parts, <em>plafond plus haut.</em><span class="ed-sup">2</span></h2><div class="ed-g3"></div>'
    + plafonds([("1 part", "une personne seule", e("23 028")),
                ("2 parts", "un couple marié ou pacsé", e("35 326")),
                ("3 parts", "un couple avec deux enfants à charge", e("47 624")),
                ("Par demi-part en plus", "", f"+{S}" + e("6 149"))])
    + f'<div style="flex:1;min-height:36px"></div>'
    f'<p class="ed-texte ed-doux">Outre-mer, les plafonds sont plus hauts{S}: {e("27 251")} pour une part en Guadeloupe, en Martinique ou à La Réunion, {e("28 489")} en Guyane ou à Mayotte.</p></div>'
  + pied(f"2. {F}, tableaux des plafonds de revenu fiscal de référence (métropole et outre-mer){N}; exemples de foyers{S}: {A}. Les parts, c’est le quotient familial de ta déclaration.", 3, T)))
# 4 - Quel revenu regarde la banque
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Le revenu qui compte</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">Pas ton salaire{S}: <em>ton revenu fiscal de référence.</em><span class="ed-sup">3</span></h2><div class="ed-g3"></div>'
    f'<div class="ed-fleche" style="align-items:stretch"><div class="quand" style="padding-top:40px">Où le trouver</div><div class="effet">sur ton avis d’impôt sur le revenu.</div>'
    f'<div class="quand" style="padding-top:40px">Pour une demande en 2026</div><div class="effet">celui de 2024 (avis 2025) ou de 2025 (avis 2026).</div>'
    f'<div class="quand" style="padding-top:40px">Qui vérifie</div><div class="effet">ta banque, auprès du fisc ou sur ton avis.</div></div>'
    f'<div style="flex:1"></div><p class="ed-texte ed-doux">L’année retenue dépend de la date de ta demande d’ouverture.</p></div>'
  + pied(f"3. {F}{N}; {A}{S}: «{S}votre revenu fiscal de référence de l’année 2024 (présent sur votre avis d’imposition 2025) ou de l’année 2025 (sur votre avis d’imposition disponible à partir de l’été 2026){S}».", 4, T)))
# 5 - Qui peut en avoir un (si / alors)
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Cas particuliers</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">Un LEP par personne, <em>deux par foyer.</em><span class="ed-sup">4</span></h2><div class="ed-g2"></div>'
    + siAlors([("Tu es à la charge fiscale de tes parents", "pas de LEP, même majeur."),
               ("Tu es marié ou pacsé", "un LEP chacun, deux au plus dans le foyer."),
               ("Tu as déjà un LEP", f'<em style="color:var(--accent)">pas de second livret.</em>')])
    + f'<div style="flex:1"></div>'
    f'<p class="ed-texte ed-doux">Aucune condition de nationalité{S}: c’est le domicile fiscal en France qui compte.</p></div>'
  + pied(f"4. {F}{S}: «{S}chaque époux ou chaque partenaire de Pacs peut détenir un LEP{S}», «{S}Il n’y a pas de condition de nationalité{S}».", 5, T)))
# 6 - Le livret en quatre lignes
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Le livret</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre m">Ce que dit <em>la fiche officielle.</em><span class="ed-sup">5</span></h2><div class="ed-g3"></div>'
    + marge("Plafond", f'<p class="ed-inter" style="font-size:88px">{e("10 000")}</p><p class="ed-texte ed-doux">Les intérêts peuvent le dépasser.</p>') + '<div class="ed-g2"></div>'
    + marge("Ouverture", f'<p class="ed-inter" style="font-size:88px">{e("30")}</p><p class="ed-texte ed-doux">Le versement minimum pour ouvrir le livret.</p>') + '<div class="ed-g2"></div>'
    + marge("Taux", f'<p class="ed-inter" style="font-size:88px">{p("2,5")}</p><p class="ed-texte ed-doux">Intérêts sans impôt sur le revenu ni prélèvements sociaux.</p>') + '<div class="ed-g2"></div>'
    + marge("Retraits", '<p class="ed-texte">Gratuits, à tout moment.</p>')
    + '</div>'
  + pied(f"5. {F}. Taux fixé par l’arrêté du {nb("29 juillet 2026")} pour la période du {nb(f"1{ER} août 2026")} au {nb("31 janvier 2027")}, cité par la fiche{S}; il peut changer ensuite.", 6, T)))
# 7 - Si tes revenus augmentent : le texte
pages.append(page("papier",
  tete("papier", NUM, DATE, True)
  + f'<div class="ed-corps"><p class="ed-rubrique">Si tes revenus augmentent</p><div class="ed-g1"></div>'
    f'<h2 class="ed-titre s">Une année au-dessus du plafond <em>ne suffit pas à le perdre.</em><span class="ed-sup">6</span></h2><div class="ed-g3"></div>'
    f'<div class="ed-coupure"><div class="src">service-public.gouv.fr · Actualité</div><div class="date">Publiée le {nb("8 avril 2026")}</div>'
    f'<p class="titre" style="font-size:66px">«{S}En revanche, lorsque vos revenus dépassent ce plafond 2 années consécutives, votre LEP est obligatoirement clôturé.{S}»</p>'
    f'<div class="url" style="word-break:normal">service-public.gouv.fr/particuliers/actualites/A18261</div></div>'
    f'<div style="flex:1"></div><p class="ed-texte ed-doux">Une seule année au-dessus{S}: tu peux le garder si ton revenu de l’année suivante repasse sous le plafond.</p></div>'
  + pied(f"6. {A}{N}; {F}. Texte cité tel que publié.", 7, T)))
# 8 - Parlons-en + colophon
pages.append(page("sapin",
  tete("sapin", NUM, DATE, True)
  + f'<div class="ed-corps"><h2 class="ed-titre">Une question{S}? <em>Parlons-en.</em></h2><div class="ed-g1"></div>'
    f'<p class="ed-chapo ed-doux">Envoie ce post à quelqu’un qui ne sait pas s’il a droit au LEP.</p><div style="flex:1"></div>'
    f'<div class="ed-colo"><div><h4>Sources</h4>'
    f'<p><b>service-public.gouv.fr</b>, fiche F2367 «{S}Livret d’épargne populaire (LEP){S}», vérifiée le {nb(f"1{ER} août 2026")}.</p>'
    f'<p><b>service-public.gouv.fr</b>, actualité A18261 «{S}Quels sont les plafonds de revenus pour ouvrir un livret d’épargne populaire en 2026{S}?{S}», publiée le {nb("8 avril 2026")}.</p></div>'
    f'<div><h4>Ce post</h4><p>Rédaction{S}: Parlons Placement, décembre 2026. Sources {VU}.</p>'
    f'<p>Ce post décrit les conditions fixées par la réglementation{S}; il ne met en avant aucune banque.</p>'
    f'<p>Contenu pédagogique. Ne constitue pas un conseil en investissement personnalisé.</p></div></div></div>'
  + pied("@parlonsplacement", 8, T, suite=False)))
if __name__ == '__main__':
  for i, pg in enumerate(pages, 1):
    h = os.path.abspath(f"{O}/page_{i}.html"); open(h, "w").write(doc(pg))
    subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render.py"), h, f"{O}/{SLUG}-{i:02d}.png", "1080", "1350"], check=True)
print("ok")
