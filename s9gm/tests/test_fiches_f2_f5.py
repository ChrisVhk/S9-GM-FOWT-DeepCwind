"""Fiches F2, F3, F4, F5, F6 (aérodynamique et amortissement négatif), F9 (fatigue de structure) et F10 (structures tubulaires), tirées des masters : liens de « Théorie à lire », déclaration du master,
règles du public (R-8, R-9), formules lisibles sur GitHub. Écrits AVANT les fiches."""
import os
import re
from pathlib import Path

import pytest

from .conftest import RACINE

FICHES = {"F2": RACINE / "fiches" / "F2_Houle-lineaire.md", "F3": RACINE / "fiches" / "F3_Hydrostatique.md", "F5": RACINE / "fiches" / "F5_Hydrodynamique-potentielle.md",
          "F9": RACINE / "fiches" / "F9_Fatigue-de-structure.md", "F10": RACINE / "fiches" / "F10_Structures-tubulaires.md",
          "F4": RACINE / "fiches" / "F4_Morison.md", "F6": RACINE / "fiches" / "F6_Aerodynamique-amortissement-negatif.md",
          "F7": RACINE / "fiches" / "F7_Catenaire-statique.md", "F8": RACINE / "fiches" / "F8_Ancrage-dynamique.md"}
PHASE = {"F2": RACINE / "seances" / "phase1" / "README.md", "F3": RACINE / "seances" / "0b" / "README.md", "F5": RACINE / "seances" / "phase2" / "README.md",
         "F9": RACINE / "seances" / "phase3" / "README.md", "F10": RACINE / "seances" / "phase5" / "README.md",
         "F4": RACINE / "seances" / "phase2" / "README.md", "F6": RACINE / "seances" / "phase2" / "README.md",
         "F7": RACINE / "seances" / "phase4" / "README.md", "F8": RACINE / "seances" / "phase4" / "README.md"}
MASTER = "Cours/OFFSHORE_Structures-Fondations/01_Houle-et-hydrodynamique-des-flotteurs.md"
MASTER2 = "Cours/OFFSHORE_Structures-Fondations/02_Fatigue-et-structures-tubulaires.md"
MASTER3 = "Cours/OFFSHORE_Structures-Fondations/03_Morison-et-efforts-sur-elements-elances.md"
MASTER4 = "Cours/OFFSHORE_Structures-Fondations/04_Aero-amortissement-des-flotteurs.md"
MASTER5 = "Cours/OFFSHORE_Structures-Fondations/05_Catenaire-statique-et-raideur-d-ancrage.md"
MASTER6 = "Cours/OFFSHORE_Structures-Fondations/06_Ancrage-dynamique.md"
MASTER_DE = {"F2": MASTER, "F3": MASTER, "F5": MASTER, "F9": MASTER2, "F10": MASTER2, "F4": MASTER3, "F6": MASTER4, "F7": MASTER5, "F8": MASTER6}
# motifs scindés en deux littéraux : le test ne doit pas se déclarer lui-même fautif (R-9)
INTERDIT = re.compile(r"(?<![0-9A-Za-z.])E-\d{2,3}\b|_Cou" "lisses|\bcou" "lisses/|ENSM-Ensei" "gnement|_Rese" "rve/|dépôt d.ensei" "gnement|à comp" "léter", re.I)


@pytest.mark.parametrize("nom", FICHES)
def test_la_fiche_existe_et_declare_ses_destinations_et_son_master(nom):
    f = FICHES[nom]
    assert f.is_file(), f
    tete = "\n".join(f.read_text(encoding="utf-8").splitlines()[:40])
    assert re.search(r"<!--\s*destinations\s*:\s*github", tete), "destinations non déclarées"
    m = re.search(r"<!--\s*master\s*:\s*([^;>]+?)\s*(?:;[^>]*)?-->", tete)
    assert m and m.group(1).strip() == MASTER_DE[nom], "master non déclaré en tête de fiche (forme A)"


@pytest.mark.parametrize("nom", FICHES)
def test_le_master_declare_existe_si_les_masters_sont_disponibles(nom):
    racine = os.environ.get("S9GM_RACINE_MASTERS")
    if not racine:
        pytest.skip("S9GM_RACINE_MASTERS=<dossier contenant Cours/> non défini")
    assert (Path(racine) / MASTER_DE[nom]).is_file()


@pytest.mark.parametrize("nom", FICHES)
def test_la_fiche_respecte_les_regles_du_public(nom):
    f = FICHES[nom]
    assert f.is_file(), f
    texte = f.read_text(encoding="utf-8")
    assert not INTERDIT.findall(texte), INTERDIT.findall(texte)
    assert "$$" not in texte, "formules d'affichage : bloc ```math, pas $$"
    for section in ("## Pourquoi", "## Minimum vital", "## Ordres de grandeur", "## Ce que le modèle ne permet pas de conclure", "## Pour aller plus loin"):
        assert section in texte, section
    assert "**À lire avant**" in texte


@pytest.mark.parametrize("nom", FICHES)
def test_la_theorie_a_lire_pointe_vers_la_fiche(nom):
    texte = PHASE[nom].read_text(encoding="utf-8")
    section = texte.split("## 6. Théorie à lire", 1)[1].split("\n## ", 1)[0]
    cible = FICHES[nom].name
    assert f"(../../fiches/{cible})" in section, section
    assert f"{nom} (" not in section.replace(f"[{nom}", "") or "fiche à venir" not in section.split(nom, 1)[1].split("\n", 1)[0]
    assert (PHASE[nom].parent / "../../fiches" / cible).resolve().is_file()


def test_plus_aucune_fiche_n_est_annoncee_a_venir():
    """F7 et F8 publiées le 01/12 : plus aucune fiche « à venir » dans les séances ni dans l'index."""
    for f in [RACINE / "fiches" / "README.md"] + sorted((RACINE / "seances").glob("*/README.md")):
        assert "fiche à venir" not in f.read_text(encoding="utf-8"), f.relative_to(RACINE)
    assert "à venir |" not in (RACINE / "fiches" / "README.md").read_text(encoding="utf-8")


def test_enonce_et_formulaire_connaissent_les_fiches():
    enonce = (RACINE / "ENONCE.md").read_text(encoding="utf-8")
    for nom, f in FICHES.items():
        assert f"fiches/{f.name}" in enonce, nom
    assert "Une seule existe à ce jour" not in enonce
    form = (RACINE / "fiches" / "FORMULAIRE.md").read_text(encoding="utf-8")
    for nom in ("F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10"):
        assert f"fiche {nom}" in form, nom


def test_la_seance_0b_etape_3_3_renvoie_a_f3_et_l_index_la_donne_publiee():
    t = texte_0b = (RACINE / "seances" / "0b" / "README.md").read_text(encoding="utf-8")
    etape = t.split("### 3.3 Raideurs hydrostatiques", 1)[1].split("\n### 3.4", 1)[0]
    assert "F3_Hydrostatique.md" in etape and "à venir" not in etape.split("\n")[2], "l'étape 3.3 de la séance 0b renvoie toujours à une fiche « à venir »"
    index = (RACINE / "fiches" / "README.md").read_text(encoding="utf-8")
    ligne = next(l for l in index.split("\n") if l.startswith("| F3 "))
    assert "publiée" in ligne and "F3_Hydrostatique.md" in ligne, ligne


def test_f3_n_utilise_que_la_notation_c_ij_et_aucune_valeur_du_cas_oc4():
    t = FICHES["F3"].read_text(encoding="utf-8")
    assert "C_{33}" in t or "C33" in t
    assert not re.search(r"\bK\s*_?\{?(33|44|55)\}?\b", t.replace("`K_{ij}`", "").replace("K_{ij}", "")), "notation K_ij réservée à la mention de la correspondance avec Molin"
    for interdit in ("12 m³", "3,45", "OC4"):    # aucun nombre ni nom de cas du projet
        assert interdit not in t, interdit


def test_corrections_du_controle_independant_du_15_10_f2_et_f5():
    """Trois écarts relevés par un auditeur neuf (22/25) : critère de Stokes, sens de « premier ordre », contenu des fichiers de coefficients."""
    f2 = FICHES["F2"].read_text(encoding="utf-8")
    f5 = FICHES["F5"].read_text(encoding="utf-8")
    plat2 = re.sub(r"\s+", " ", f2)
    plat5 = re.sub(r"\s+", " ", f5)
    assert "fonction de courant" in plat2 and "quand la cambrure est modérée" not in plat2
    assert "Stokes d'ordre supérieur quand le nombre d'Ursell `U_R`" in plat2
    assert "approximation découplée" in plat5 and "au premier ordre `ω_j" not in plat5
    assert "ni le maillage ni la profondeur n'y figurent" in plat5
    assert "le master et Molin écrivent aussi la RAO `f_j" in plat5            # conflit de notation dit
    assert "`M` inclut la masse ajoutée" in plat5
    assert "adimensionnées" in plat5 and "amplitude de houle" in plat5.split("adimensionnées", 1)[1][:200]


PUBLIC_MD = [RACINE / "README.md", RACINE / "ENONCE.md", RACINE / "fiches" / "README.md"] + sorted((RACINE / "seances").glob("*/README.md"))


def test_f8_devient_ancrage_dynamique_partout_et_f9_f10_sont_publiees_a_l_index():
    """Décision du 28/10 : F8 = « Ancrage dynamique » seulement ; la fatigue de structure est F9, les structures tubulaires F10."""
    for f in PUBLIC_MD:
        assert "Ancrage dynamique et fatigue" not in f.read_text(encoding="utf-8"), f.relative_to(RACINE)
    index = (RACINE / "fiches" / "README.md").read_text(encoding="utf-8")
    lignes = {l.split("|")[1].strip(): l for l in index.split("\n") if l.startswith("| F")}
    assert "Ancrage dynamique" in lignes["F8"] and "fatigue" not in lignes["F8"].lower().split("|")[2], lignes["F8"]
    for nom in ("F9", "F10"):
        assert "publiée" in lignes[nom] and FICHES[nom].name in lignes[nom], lignes[nom]
    p3 = (RACINE / "seances" / "phase3" / "README.md").read_text(encoding="utf-8")
    assert "F8" not in p3.split("## 6. Théorie à lire", 1)[1].split("\n## ", 1)[0], "la phase 3 ne renvoie plus à F8"
    assert "**À lire avant la séance : F9" in p3, "en-tête de la phase 3"


def test_f9_expose_sans_recommander_ni_completer_le_rainflow():
    t = re.sub(r"\s+", " ", FICHES["F9"].read_text(encoding="utf-8"))
    assert "<!-- master:" in t and "sections 1 à 6" in t.split("-->", 2)[1]
    assert not re.search(r"\bDFF\s*(=|vaut|:)\s*\d", t), "aucun DFF recommandé (ARB-OSF-018)"
    assert "DFF" in t and "n'en recommande aucun" in t
    assert "algorithme détaillé : norme de référence, non fournie ici" in t, "lacune du rainflow dite sobrement"
    assert not re.search(r"E\s?1049", t), "aucune référence de registre ni de lacune interne dans la fiche publique"
    assert "source unique" not in t.lower() and "D4" not in t


def test_f10_ne_fixe_aucun_scf_et_n_emploie_que_la_rp_c203_pour_efthymiou():
    t = re.sub(r"\s+", " ", FICHES["F10"].read_text(encoding="utf-8"))
    assert "sections 7 à 12" in t.split("-->", 2)[1]
    assert not re.search(r"SCF\s*(=|vaut|:)\s*\d", t), "aucun SCF du projet fixé (ARB-OSF-046)"
    assert "appartient à l'enseignant" in t, "le choix du SCF de calcul"
    assert "Efthymiou" in t and "RP-C203" in t
    assert not re.search(r"\(3\.1[0-4]\d\)", t), "aucune équation d'El-Reedy (ARB-OSF-020)"
    assert "domaine de validité" in t


@pytest.mark.parametrize("nom", ["F9", "F10"])
def test_f9_f10_ne_citent_ni_conference_ni_intervenant_ni_valeur_du_classeur(nom):
    t = FICHES[nom].read_text(encoding="utf-8")
    assert not re.search(r"conf[ée]rence|intervenant|classeur d'atelier|WDZ", t, re.I)
    assert not re.search(r"\b(263|0,985|135,87|3\s?122,9)\b", t), "aucun nombre issu de la conférence ou du classeur (ARB-OSF-022)"


def test_f4_est_publiee_et_liee_depuis_les_trois_phases_ou_elle_intervient():
    """Décision du 29/10 : F4 Morison, tirée des sections 1 à 8 et 12 du master 03 ; séance 0b, phase 2 et phase 5."""
    index = (RACINE / "fiches" / "README.md").read_text(encoding="utf-8")
    ligne = next(l for l in index.split("\n") if l.startswith("| F4 "))
    assert "publiée" in ligne and "F4_Morison.md" in ligne, ligne
    assert "Morison (F4, à venir)" not in index, "l'index annonce encore F4 « à venir »"
    zero_b = (RACINE / "seances" / "0b" / "README.md").read_text(encoding="utf-8")
    avant = zero_b.split("**À lire avant la séance**", 1)[1].split("\n\n", 1)[0]
    assert "F4_Morison.md" in avant and "à venir" not in avant, avant
    etape = zero_b.split("### 3.2 Architecture du modèle de flotteur", 1)[1].split("\n\n", 2)[1]
    assert "F4_Morison.md" in etape and "à venir" not in etape, etape
    for phase in ("phase2", "phase5"):
        t = (RACINE / "seances" / phase / "README.md").read_text(encoding="utf-8")
        section = t.split("## 6. Théorie à lire", 1)[1].split("\n## ", 1)[0]
        assert "(../../fiches/F4_Morison.md)" in section and "F4 (Morison) : *fiche à venir" not in section, phase
    enonce = (RACINE / "ENONCE.md").read_text(encoding="utf-8")
    ligne_e = next(l for l in enonce.split("\n") if "F4" in l and "Morison" in l and l.startswith("|"))
    assert "F4_Morison.md" in ligne_e and "phase 2" in ligne_e.lower(), ligne_e
    assert "Six existent" not in enonce  # le décompte à jour est contrôlé par le test de F6


def test_f4_expose_les_seuils_sans_en_recommander_aucun_et_ne_cite_aucune_valeur_du_projet():
    t = re.sub(r"\s+", " ", FICHES["F4"].read_text(encoding="utf-8"))
    assert "sections 1 à 8 et 12" in t.split("-->", 2)[1]
    assert "n'en recommande aucun" in t, "seuils D/λ : aucun recommandé (décision du 29/10)"
    assert re.search(r"0,2", t) and re.search(r"[λL]\s*/\s*6|1/6", t) and re.search(r"5\s*D|1/5|λ\s*/\s*5", t), "les énoncés de seuil sont côte à côte"
    assert not re.search(r"\b(0,56|0,61|0,68|0,63|9,60|0,0175|1357|5,6)\b", t), "aucune valeur du fichier HydroDyn du projet ni de Coulling"
    assert "manuel de HydroDyn" in t and re.search(r"non sourc", t), "lacunes dites sobrement"
    assert not re.search(r"conf[ée]rence|intervenant|classeur d'atelier|WDZ", t, re.I)
    assert "$$" not in t and "## Minimum vital" in t and "## Ordres de grandeur" in t


def test_le_formulaire_ne_donne_plus_un_seuil_unique_de_validite_pour_morison():
    form = (RACINE / "fiches" / "FORMULAIRE.md").read_text(encoding="utf-8")
    ligne = next(l for l in form.split("\n") if l.startswith("| Morison (cylindre fin)"))
    assert "fiche F4" in ligne and "valable si `D/λ_houle < 0,2`" not in ligne, ligne


def test_f6_est_publiee_et_liee_depuis_la_phase_2_l_index_et_l_enonce():
    """Décision du 30/11 : F6, tirée du master 04, « à lire avant la séance » de la phase 2."""
    cible = FICHES["F6"].name
    index = (RACINE / "fiches" / "README.md").read_text(encoding="utf-8")
    ligne = next(l for l in index.split("\n") if l.startswith("| F6 "))
    assert "publiée" in ligne and cible in ligne, ligne
    assert "(F6, à venir)" not in index, "l'index annonce encore F6 « à venir »"
    p2 = PHASE["F6"].read_text(encoding="utf-8")
    avant = next(l for l in p2.split("\n") if l.startswith("**À lire avant la séance"))
    assert f"(../../fiches/{cible})" in avant and "(../../fiches/F5_Hydrodynamique-potentielle.md)" in avant, avant
    assert "dès qu'elles sont publiées" not in avant, avant
    section = p2.split("## 6. Théorie à lire", 1)[1].split("\n## ", 1)[0]
    assert "fiche à venir" not in section, section
    enonce = (RACINE / "ENONCE.md").read_text(encoding="utf-8")
    ligne_e = next(l for l in enonce.split("\n") if l.startswith("|") and "F6" in l)
    assert f"fiches/{cible}" in ligne_e and "Phase 2" in ligne_e, ligne_e
    assert "Dix existent" in enonce and "Huit existent" not in enonce and "Sept existent" not in enonce


def test_f6_selectionne_le_master_04_sans_valeur_reponse_ni_registre():
    """R-8 : aucune période propre ni taux d'amortissement du DeepCwind, aucun chiffre de la bande passante dérivée par le master,
    aucune valeur de Coulling (ARB-OSF-074, option 1 : le sens et les conditions, sans valeur) ; R-9 : aucun numéro de registre."""
    brut = FICHES["F6"].read_text(encoding="utf-8")
    t = re.sub(r"\s+", " ", brut)
    assert "sections" in t.split("-->", 2)[1] and "§ 7.3" not in t.split("-->", 2)[1]
    # les deux amortissements ne sont pas fondus (master § 0.3)
    assert re.search(r"erreur de vitesse", t) and re.search(r"tangage du flotteur", t)
    assert "∂T/∂V" in t or "\\partial T/\\partial V" in t
    for canal in ("PtfmPitch", "PtfmSurge", "TwrBsMyt"):
        assert canal in t, canal
    assert "lâcher" in t and "sans vent" in t
    # bande passante du master § 7.3 et périodes de Coulling : absentes ; les fréquences publiées d'OC4 et d'OC5 sont permises (décision du 30/11)
    assert not re.search(r"\b(0,0318|0,0238|0,0335|0,0310|0,0329|0,0280|0,0241|0,0243|0,034|26,8|26,9|17,5|106,7|107)\b", t)
    assert not re.search(r"0,2\s*rad/s", t)
    # Coulling : ni « 1 % » ni « 3 % » ni écart en points
    assert not re.search(r"(?<![\d,])[13]\s?%", t) and "points de pourcentage" not in t
    assert not re.search(r"ARB-|INV-|\bE-\d", t), "aucun numéro de registre"
    assert "![" not in brut and "[[FIG" not in brut, "aucune figure de source dans une fiche publique (aucune n'est marquée usage public)"
    for lacune in ("DTU", "ROSCO", "Skaare"):
        assert lacune in t, f"lacune dite sobrement : {lacune}"


def test_f1_confrontee_au_master_04_nomme_la_commande_du_cas_flottant_et_renvoie_a_f6():
    """Confrontation de F1 au master 04 (30/11) : le cas flottant de référence appelle la commande Hywind, voulue par OC4 (§ 6) ;
    F1 ne traite pas l'amortissement aérodynamique et renvoie à F6."""
    t = re.sub(r"\s+", " ", (RACINE / "fiches" / "F1_Aero-regulation.md").read_text(encoding="utf-8"))
    assert "DISCON_OC3Hywind" in t and "OC4" in t and "§ 6" in t
    assert "(F6_Aerodynamique-amortissement-negatif.md)" in t


def test_f6_cite_les_frequences_de_tangage_publiees_avec_leur_source_et_leur_condition():
    """Décision du 30/11 (22 h 57) : F6 cite les fréquences de tangage publiées du DeepCwind, avec leur source et leur condition
    (OC4 : définition de calcul, valeur sans condition rattachée ; OC5 : lâcher de la maquette en bassin), renvoie aux périodes de
    référence de la phase 2 et les distingue de ce que les élèves mesurent ; aucune valeur dérivée par le master (§ 7.3)."""
    t = re.sub(r"\s+", " ", FICHES["F6"].read_text(encoding="utf-8"))
    assert "0,037 Hz" in t and "0,0308 Hz" in t and "32,5 s" in t
    bloc = t.split("0,037 Hz", 1)[1][:900]
    assert "OC4" in t.split("0,037 Hz", 1)[0][-400:] + bloc and "OC5" in bloc
    assert re.search(r"définition de calcul", bloc) and re.search(r"lâcher", bloc) and re.search(r"bassin", bloc)
    assert "(../data/periodes_lacher_reference.md)" in t
    assert "Aucune de ces valeurs n'est une mesure faite sur le modèle du projet" in t, "valeurs publiées distinguées de celles du modèle lancé"
    assert "0,0318" not in t



# ---------------------------------------------------------------- F7 et F8 (01/12), et suites d'ARB-OSF-075 à 079 -------------
def _plat(nom):
    return re.sub(r"\s+", " ", FICHES[nom].read_text(encoding="utf-8"))


def test_f7_et_f8_sont_publiees_et_liees_depuis_la_phase_4_l_index_et_l_enonce():
    p4 = PHASE["F7"].read_text(encoding="utf-8")
    avant = next(l for l in p4.split("\n") if l.startswith("**À lire avant la séance"))
    assert "(../../fiches/F7_Catenaire-statique.md)" in avant and "dès qu'elle est publiée" not in avant, avant
    for etape in ("### Étape 3", "### Étape 4", "### Étape 5"):
        bloc = p4.split(etape, 1)[1].split("\n### ", 1)[0]
        assert "F8_Ancrage-dynamique.md" in bloc, etape
    index = (RACINE / "fiches" / "README.md").read_text(encoding="utf-8")
    for nom in ("F7", "F8"):
        ligne = next(l for l in index.split("\n") if l.startswith(f"| {nom} "))
        assert "publiée" in ligne and FICHES[nom].name in ligne, ligne
        enonce = (RACINE / "ENONCE.md").read_text(encoding="utf-8")
        ligne_e = next(l for l in enonce.split("\n") if l.startswith(f"| [{nom}") or l.startswith(f"| {nom}"))
        assert f"fiches/{FICHES[nom].name}" in ligne_e and "Phase 4" in ligne_e, ligne_e


R8_F7 = r"\b(7,08|7,084|1,91|1,914|1 ?839 ?000|1 ?893|70,8|70,84|70,71|69,1|46,1|46,09|46,0|52,9|48,7|81,1|907,5|907|962,5|900,6|631,1|1105|1105,4|61,0|63,1|87,0|113 kN/m|467|809,7|809,9|108,63|1065,3|1,14 kN/m|651|651,3|242,9|28 ?%|0,26 kN|0,65 kN|13 à 18 s|3100|3101)\b"


def test_f7_selectionne_le_master_05_sans_valeur_reponse_ni_registre():
    """Sélection du master 05 : inextensible en équations, renvoi au bloc Théorie pour l'élastique ; terme transversal (ARB-OSF-080, 2,4 %
    du total, « calcul du master ») ; raideur qui baisse d'abord dans un sens (ARB-OSF-075) ; R-8 : ni valeurs de contrôle OC4 (5-14),
    (5-15), ni raideur, tension, période ou effort calculés sur le DeepCwind ; R-9 ; aucune figure de source."""
    brut = FICHES["F7"].read_text(encoding="utf-8")
    t = _plat("F7")
    assert "sections" in t.split("-->", 2)[1]
    assert "\\sinh" in brut and "\\cosh" in brut and "V=w\\,L_s" in brut and "T'=H+w\\,h" in brut and "L_{min}" in brut
    assert "(../s9gm/ancrage.py)" in t and "bloc « Théorie »" in t
    assert "2,4 %" in t and "calcul du master" in t.split("2,4 %", 1)[0][-600:].lower()
    assert "baisse d'abord" in t and "tension effective" in t and "point de toucher" in t and "longueur posée" in t
    assert "(2-37b)" in t, "défaut de J07 dit aux élèves"
    assert not re.search(R8_F7, t), re.findall(R8_F7, t)
    assert not re.search(r"ARB-|INV-|\bE-\d", t), "aucun numéro de registre"
    assert "![" not in brut and "[[FIG" not in brut, "aucune figure de source"
    assert "(../data/geometrie_deepcwind.md)" in t


R8_F8 = r"\b(26,7|1541|5774|123,5|19,7|0,051|1,22|0,0162|7,9|1,54|3,08|4,62|1,67|2578|41,77|1,3|1,5|1,75|2,2|1,10|1,25|0,95|693|742|1391|1751|1531|1554|1872|2053)\b"


def test_f8_selectionne_le_master_06_selon_arb_081_a_085_sans_valeur_reponse():
    """ARB-OSF-081 (coefficients du fichier, OC4 différents, origine non documentée), 082 (BA/-zeta numérique, distinct des 2 % d'OC4),
    083 (tensions brusques, lacune), 084 (FAIRTEN comparés, ANCHTEN non comparables), 085 (sens et deux causes, sans le 26,7 %) ;
    règle ELU sans valeurs, norme nommée (édition, section) ; sans la fatigue des lignes."""
    brut = FICHES["F8"].read_text(encoding="utf-8")
    t = _plat("F8")
    assert "sections" in t.split("-->", 2)[1] and "10.2" not in t.split("-->", 2)[1]
    assert "2,0" in t and "0,8" in t and "1,1" in t and "OC4" in t and "non documentée" in t
    assert "BA/-zeta" in t and "numérique" in t and "2 %" in t
    assert "FAIRTEN" in t and "ANCHTEN" in t and "ne sont pas comparables" in t
    assert "sous-estime" in t and "cavalement" in t and "deux causes" in t
    assert "snap load" in t and "Lacune" in t
    assert "DNV-OS-J103" in t and "2013" in t and "Section 8" in t and "T_{c,mean}" in brut and ("S_{mbs}" in brut or "S_mbs" in t)
    assert not re.search(R8_F8, t), re.findall(R8_F8, t)
    assert not re.search(r"\bMiner\b|S-N|S–N", t) and "n'y est pas traitée" in t, "sans la fatigue des lignes"
    assert not re.search(r"ARB-|INV-|\bE-\d", t), "aucun numéro de registre"
    assert "![" not in brut and "[[FIG" not in brut, "aucune figure de source"
    assert "(F4_Morison.md)" in t and "(F7_Catenaire-statique.md)" in t


def test_suites_d_arb_075_a_079_dans_s9():
    """ARB-OSF-075 à 079 (01/12, option 1) : bloc Théorie d'ancrage.py (n° 10 : la raideur peut baisser d'abord ; n° 7 : frottement de
    fond aussi statique, squelette sans frottement), formulaire (tension effective, inextensible), geometrie_deepcwind.md (835,35 m
    contre 835,5 m ; données OC4 du modèle et OC5 des essais ; repère de la première ligne)."""
    import ast
    src = (RACINE / "s9gm" / "ancrage.py").read_text(encoding="utf-8")
    doc = re.sub(r"\s+", " ", ast.get_docstring(ast.parse(src)))
    assert "la raideur de la courbe croît avec le décalage" not in doc
    assert "baisser d'abord" in doc
    assert "aussi un effet statique" in doc and "sans frottement de fond" in doc
    form = (RACINE / "fiches" / "FORMULAIRE.md").read_text(encoding="utf-8")
    ligne = next(l for l in form.split("\n") if "T = H + w·h" in l)
    assert "tension effective" in ligne and "inextensible" in ligne and "fiche F7" in ligne, ligne
    geo = re.sub(r"\s+", " ", (RACINE / "data" / "geometrie_deepcwind.md").read_text(encoding="utf-8"))
    assert "835,35 m" in geo and "835,5 m" in geo and "1 %" in geo and "non documentée" in geo
    assert "0,0766 m" in geo and "113,35 kg/m" in geo and "7,536" in geo and "essais" in geo
    assert "−X" in geo and "+X" in geo and "repère" in geo
