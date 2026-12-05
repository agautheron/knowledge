"""Met à jour les catalogues de traduction (.po) à partir des .pot.

Usage : ``make gettext``, qui extrait les .pot puis lance
``python3 locales/update.py <dossier des .pot>``. Il reste ensuite à
remplir les msgstr vides ou marqués « fuzzy » dans locales/<langue>/, par
exemple avec Poedit. Une entrée laissée vide s'affiche dans la langue
d'origine.

Seuls les documents listés dans DOCUMENTS sont traduits : les cours d'optique
(Biomedical Optics et Light Scattering, rédigés en anglais, traduits en
français ; Radiative Transfer, rédigé en français, traduit en anglais),
Capteurs et instrumentation, Électronique numérique, Traitement du
signal et les cours de CPE Lyon (rédigés en français, traduits en anglais)
et la page d'accueil. Les
traductions existantes sont conservées. Quand un paragraphe source change,
son entrée redevient vide et l'ancienne traduction est gardée en commentaire
(entrée obsolète « #~ ») pour pouvoir être reprise.

Nécessite polib (pip install polib).
"""
import os
import sys

import polib

DOCUMENTS = {
    "fr": ["biomedical_optics/", "light_scattering/"],
    "en": ["transfert_radiatif/", "capteurs_instrumentation/", "dm_optique/",
           "radiometrie/", "bruit_acquisition/", "mcx_redbird/", "modes_operatoires/",
           "electronique_numerique/", "traitement_signal/",
           "signaux_aleatoires/", "synthese_filtres/", "opto_electronique/",
           "python_avance/", "detection_contours/", "reconstruction_3d/",
           "index"],
}

here = os.path.dirname(os.path.abspath(__file__))
pot_dir = sys.argv[1]

for lang, prefixes in DOCUMENTS.items():
    for root, _, files in os.walk(pot_dir):
        for name in files:
            if not name.endswith(".pot"):
                continue
            pot_path = os.path.join(root, name)
            doc = os.path.relpath(pot_path, pot_dir)[:-4]
            if not any(doc == p or doc.startswith(p) for p in prefixes):
                continue
            po_path = os.path.join(here, lang, "LC_MESSAGES", doc + ".po")
            pot = polib.pofile(pot_path)
            if os.path.exists(po_path):
                po = polib.pofile(po_path)
                po.merge(pot)
            else:
                po = polib.POFile()
                po.metadata = {
                    "Project-Id-Version": "Knowledge",
                    "Language": lang,
                    "MIME-Version": "1.0",
                    "Content-Type": "text/plain; charset=UTF-8",
                    "Content-Transfer-Encoding": "8bit",
                }
                for e in pot:
                    po.append(polib.POEntry(msgid=e.msgid, msgstr=""))
            os.makedirs(os.path.dirname(po_path), exist_ok=True)
            po.wrapwidth = 0
            po.save(po_path)
            print(f"{lang}: {doc} ({po.percent_translated()} %)")
