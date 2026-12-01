<!-- destinations: github -->
<!-- master: Cours/OFFSHORE_Structures-Fondations/06_Ancrage-dynamique.md ; nature : fiche, sélection du master (sections 0.4 en mots, 1.1 et 1.2, 2.1 à 2.4 et 2.6 en mots, 3.1 à 3.3 sans calcul du master, 4 en mots, 5.1, 5.2, 5.3 et 5.4 sans valeur, 6 en mots, 7.1 en mots sans valeur, 7.2 à 7.5 sans valeur, 8 en deux phrases, 9, 10.1 seulement ; sans la fatigue des lignes) -->
# Fiche F8 — Ancrage dynamique

**À lire avant** : phase 4 (étapes 3 à 5 : extrêmes de tension, comparaison à la caténaire quasi-statique, MoorDyn contre MAP++) ; la fiche [F7](F7_Catenaire-statique.md) (caténaire statique, raideur, domaine du quasi-statique) et la fiche [F4](F4_Morison.md) (traînée et masse ajoutée).

## Pourquoi

Une ligne d'ancrage qui pend dans l'eau ne suit pas instantanément son chaumard. Si celui-ci bouge vite, à la période de la houle, l'eau freine la ligne et la ligne a sa propre masse : sa forme « retarde », elle se tend plus qu'en statique dans un sens et se détend plus dans l'autre. Un modèle **quasi-statique** (la caténaire de F7, MAP++) ne voit rien de cela : il donne bien l'effort moyen et le rappel non linéaire, pas la partie dynamique de la tension.
Or une ligne se dimensionne sur son **extrême** de tension. Cette fiche dit ce que fait MoorDyn, le module dynamique du modèle du projet, ce que valent ses réglages, ce que les sources montrent de l'écart entre quasi-statique et dynamique sur le DeepCwind, comment lire `FAIRTEN` et `ANCHTEN`, et la règle de vérification d'une ligne à l'état limite ultime. Elle ne donne **aucune** tension, fréquence ni coefficient de sécurité pour le projet. La fatigue des lignes n'y est pas traitée.

## Minimum vital

### Niveaux de modèle

| Niveau | Ce qu'il calcule | Dans OpenFAST (`CompMooring`) |
|---|---|---|
| Quasi-statique | chaque ligne en équilibre statique à chaque instant : ressort non linéaire, sans masse ni traînée le long de la ligne | 1 = MAP++ |
| Dynamique, masses concentrées | la ligne découpée en segments, nœuds massifs, équation du mouvement intégrée | 3 = MoorDyn |
| Dynamique, éléments finis | la ligne comme une barre continue | 2 = FEAMooring |

La norme DNV-OS-J103 (2013) range ces approches en niveaux (dynamique, quasi-statique, table de correspondance) ; l'industrie offshore parle de calcul **couplé** (mouvement des lignes intégré) ou **découplé** (rappel quasi-statique) (Masciola *et al.*, 2013). Une matrice de raideur linéarisée ne vaut qu'en petits déplacements, et une loi effort-déplacement du système entier ne donne pas les tensions **ligne par ligne** (rapport OC3, 2010). Le cas flottant du projet prend `CompMooring = 3` (MoorDyn) ; MAP++ sert à l'étape 5 de la phase 4.
Le modèle emploie **MoorDyn-F**, la version Fortran intégrée à OpenFAST v5.0.0 (son journal annonce « Running MoorDyn (v2.3.8, 2025-02-27) ») ; la documentation de MoorDyn décrit aussi une version C++, MoorDyn-C, aux options différentes. Lisez la documentation de la bonne variante.

### Le modèle à masses concentrées de MoorDyn

Une ligne est découpée en `N` **segments** de même longueur non étirée `l = L/N`, reliant `N+1` **nœuds** ; le nœud 0 est à l'ancre (documentation de MoorDyn). Chaque nœud est une **masse ponctuelle**, chaque segment un **ressort-amortisseur axial** (Hall, 2020). Tous les efforts sont concentrés aux nœuds : poids et flottabilité, contact au fond, traînée transversale et axiale, et, venant des deux segments voisins, raideur et amortissement axiaux. La tension est le seul effort calculé aux segments (Hall, 2020, forme cohérente avec la documentation) :

```math
T+C=EA\,\varepsilon+BA\,\dot\varepsilon
```

`ε` déformation du segment, `ε̇` sa vitesse de déformation, `EA` raideur axiale, `BA` amortissement axial. Chaque nœud porte une matrice 3 × 3 de masse et de **masse ajoutée** ; celle-ci agit différemment perpendiculairement à la ligne et le long de la ligne, donc dépend de l'orientation locale (Hall, 2020) :

```math
\mathbf A_i=\rho_w\,\frac{\pi}{4}D^2\,l\left[C_{an}\left(\mathbf I-\hat{\mathbf q}_i\hat{\mathbf q}_i^{\,T}\right)+C_{at}\,\hat{\mathbf q}_i\hat{\mathbf q}_i^{\,T}\right]
```

`q̂_i` tangente unitaire au nœud. La version F n'a **pas de raideur de flexion**. Les équations complètes sont dans Hall et Goupee (2015), non disponible ici.
Sur les essais du DeepCwind, MoorDyn et FEAMooring donnent pratiquement les mêmes tensions au chaumard, proches de celles d'OrcaFlex (Wendt *et al.*, 2016). On peut donc tenir les deux discrétisations pour interchangeables dans ce cas.

### Traînée et masse ajoutée des lignes

Les efforts hydrodynamiques des lignes suivent l'équation de Morison, en vitesse relative et en composantes normale et axiale (fiche [F4](F4_Morison.md)). **Conventions de MoorDyn** (documentation, fichier v2) :

- `Diam` est le **diamètre équivalent en volume** : il sert à la flottabilité et aux surfaces de référence ;
- `Cd` (transversal) est rapporté à la surface frontale `D·l`, `CdAx` (axial) à la surface latérale `π D l` ;
- `Ca`, `CaAx` sont rapportés au volume déplacé `π D² l / 4`.

Un coefficient de chaîne n'a de sens qu'avec son diamètre de référence.
**Le fichier du modèle** donne `Cd` = 2,0 et `Ca` = 0,8 (axial : 0,4 et 0,25), avec le diamètre 0,0766 m. La définition OC4 donne, pour le même diamètre, 1,1 et 1,0. L'écart ne vient donc pas d'une convention de diamètre, et **l'origine des valeurs du fichier est non documentée** dans les sources disponibles. Wendt *et al.* (2016) montrent par ailleurs qu'un coefficient de ligne peut être un réglage sur essai : ils ont augmenté la traînée transversale pour retrouver l'amplitude de tension mesurée. Si vous comparez le fichier à OC4, vous trouverez cet écart : il est connu, ce n'est pas votre erreur.
**Eau calme** : MoorDyn-F ne reçoit houle et courant que par l'option `WaterKin` ; le fichier du modèle ne l'a pas. Les efforts hydrodynamiques sur les lignes y sont calculés en eau calme, seule la vitesse de la ligne compte. Wendt *et al.* (2016) ont testé l'effet de la cinématique de houle sur les lignes : pas d'influence notable sur la tension au chaumard.

### Le fond

Dans MoorDyn, le contact au fond est une **pression** verticale (raideur `kBot`, amortissement `cBot`) appliquée à chaque segment en contact. Le frottement existe en option (`MU_KT`, `MU_KA` en version F), **nul par défaut** ; le fichier du modèle n'en a pas. Le fichier MAP++ du même modèle a un frottement statique `CB = 1,0`, comme OC4 (fiche [F7](F7_Catenaire-statique.md)).
**Conséquence pour l'étape 5** : comparez MoorDyn et MAP++ sur les tensions **au chaumard** (`FAIRTEN`), où le frottement change très peu l'effort (de l'ordre de 0,2 % en statique, calcul du master). La tension à l'ancre de MoorDyn (`ANCHTEN`) et celle de MAP++ **ne sont pas comparables** : l'une est sans frottement, l'autre avec.

### Amortissement des segments : `BA/-zeta`

La discrétisation crée un mode **non physique** : nœuds voisins en opposition de phase, milieu des segments immobile. Chaque nœud y oscille avec `m = μ L/N`, `c = 4 BA N/L`, `k = 4 EA N/L` (documentation, `troubleshooting`), d'où :

```math
\omega_n=2\,\frac NL\sqrt{\frac{EA}{\mu}},\qquad \zeta=BA\,\frac NL\,\frac{1}{\sqrt{EA\,\mu}}
```

La dynamique utile doit rester sous `ω_n`, et la documentation recommande d'amortir ce mode **près du critique**. Une valeur **négative** dans la colonne `BA/-zeta` est l'opposé du taux voulu : MoorDyn calcule lui-même le `BA` qui le donne. Le fichier du modèle porte **−1,0** : amortissement **critique de chaque segment**, « pas de la ligne entière ni de la plateforme ». C'est un **amortissement numérique** ; bien réglé, il pèse peu sur l'amortissement que les lignes apportent à la plateforme.
Il **n'est pas** l'amortissement structurel « 2 % proportionnel à la raideur » de la définition OC4 : celle-ci ne dit pas à quelle fréquence vaut ce pourcentage, et l'équivalence entre les deux n'est pas établie.
**Pas de temps** : stabilité si `Δt < 2π/ω_n`, à choisir sur la plus courte période propre de **toutes** les lignes (pas commun). Plus de segments raccourcissent cette période : le nombre de segments et le pas `dtM` vont ensemble.

### Amortissement apporté par les lignes à la plateforme

Les lignes amortissent la dérive lente par leur frottement sur le fond, leur dissipation interne et leur traînée, et la réponse des lignes à la houle renforce l'effet (Molin). Sur le DeepCwind, dans les cas des sources (houle sans vent, mer opérationnelle), les modules dynamiques changent **peu les mouvements** de la plateforme (Wendt *et al.*, 2016 ; Masciola *et al.*, 2013) ; ils changent les **tensions**.

### Quasi-statique contre dynamique sur le DeepCwind

- **Essais en bassin** (Coulling *et al.*, 2013) : en houle irrégulière seule, FAST avec son ancrage quasi-statique **sous-estime fortement** le maximum de tension de la ligne amont. L'article l'attribue à **deux causes** : en partie un cavalement de la plateforme trop faible dans FAST, le reste « probablement » à la dynamique des lignes. Il ajoute, pour la tension dans la bande de houle, qu'un module dynamique pourrait corriger une grande partie de l'écart.
- **Couplé contre découplé** (Masciola *et al.*, 2013) : la dynamique des lignes compte peu pour le cavalement et le pilonnement, **beaucoup pour la tension en mer forte**, où l'inertie, la masse ajoutée et la traînée des lignes l'emportent ; le quasi-statique peut sous-estimer la réponse dynamique en conditions extrêmes comme en houle régulière. Résultats propres à la géométrie et à l'état de mer.
- **Modules d'OpenFAST contre l'essai** (Wendt *et al.*, 2016) : en statique, tous les modules donnent la même courbe effort-déport, d'accord avec l'essai. En dynamique, MoorDyn, FEAMooring et OrcaFlex s'accordent entre eux ; MAP++ donne la **moyenne juste**, mais ni la phase ni l'amplitude de la partie dynamique de la tension. En houle irrégulière sévère, les plus grandes amplitudes mesurées ne sont reproduites par aucun module.

**Pourquoi** :

- la **traînée** normale à la ligne retarde la déformation de la caténaire statique, d'où plus d'énergie de tension au-dessus de la période de pic (rapport OC3, 2010) ;
- les **modes axiaux** de la ligne produisent un pic aigu du spectre de tension, que seuls les modèles couplés captent (Masciola *et al.*, 2013), avec `c_z` vitesse des ondes axiales :

```math
f_n=n\,\frac{c_z}{2L},\qquad c_z=\sqrt{\frac{EA}{\mu}}
```

  le pic des modèles couplés s'écarte de cette estimation parce qu'une partie de la ligne repose au fond, ce que la formule ignore (Masciola *et al.*, 2013) ;
- les modes **transversaux** (règle de corde de Molin, fiche F7) peuvent tomber dans la gamme de la houle.

À l'étape 4, vous comparez `FAIRTEN` de MoorDyn à votre caténaire quasi-statique aux positions de chaumard du calcul ; à l'étape 5, MoorDyn à MAP++. Les résultats sont les vôtres : ni le master ni cette fiche ne les ont calculés.

### Tensions brusques et lignes détendues

Masciola *et al.* (2013) observent, en mer opérationnelle, une **perte de tension au chaumard suivie d'une remise en tension rapide** (*snap load*) : un effort bref mais grand sur la plateforme, là où calcul couplé et découplé diffèrent le plus. Wendt *et al.* (2016) montrent un événement où la tension au chaumard tombe près de zéro, et une reprise de tension reproduite par les modules dynamiques, très proche de l'essai.
**Lacune** : les sources disponibles ne donnent ni critère d'apparition, ni modèle de l'effort de choc, ni règle de norme. Un modèle quasi-statique ne peut pas produire une remise en tension par inertie de la ligne. Si `FAIRTEN` tombe près de zéro dans un de vos cas, signalez-le et regardez ce qui suit.

### `FAIRTEN`, `ANCHTEN` : ce que sont les canaux

- `FAIRTEN[n]` : tension au **chaumard** de la ligne `n` ; `ANCHTEN[n]` : tension à l'**ancre** (documentation de MoorDyn). Pour un nœud d'extrémité, la tension sortie est la **norme de l'effort net** sur ce nœud (tensions des segments voisins, poids, flottabilité, fond, efforts hydrodynamiques) : une tension au sens du modèle, proche de la tension effective de F7, pas une tension de paroi. Unité : N.
- **Numérotation** : la ligne `n` est la `n`-ième ligne du fichier MoorDyn. Dans le fichier du modèle, la ligne 2 a son ancre en (−837,6 ; 0) : c'est la ligne **amont** quand la houle va vers +X, la « ligne 2 » des articles de Coulling et de Masciola et la ligne « BOW » des essais. Les lignes 1 et 3 d'une source à l'autre peuvent être permutées : vérifiez les coordonnées avant de comparer, et **nommez toujours le repère**.
- **Données de ligne** : celles d'OC4 dans le fichier, sauf la longueur ; les essais sont décrits par OC5 : voir [`data/geometrie_deepcwind.md`](../data/geometrie_deepcwind.md).

### État limite ultime d'une ligne : la règle

Norme à lire : **DNV-OS-J103, *Design of Floating Wind Turbine Structures*, juin 2013, Section 8 [2]** (facteurs de charge au tableau 8-1 ; successeur de la norme non vérifié). Elle ne s'applique qu'avec son édition et sa page, que vous citez.

- **Tension de calcul** :

```math
T_d=\gamma_{mean}\,T_{c,mean}+\gamma_{dyn}\,T_{c,dyn}
```

  `T_c,mean` : partie **moyenne** de la tension à **50 ans** (prétension, vent statique, courant, dérive de houle) ; `T_c,dyn` : partie **dynamique** (oscillations basse fréquence et à la fréquence de la houle). Les facteurs `γ` dépendent de l'état limite (ULS, ALS) et de la **classe de sécurité** (normale ou haute ; haute si le système n'est pas redondant).
- **Valeur à 50 ans** : états de mer pris le long du contour à 50 ans de la loi jointe du site ; on garde celui qui donne la plus grande tension. **Étudiez aussi le vent à la vitesse nominale**, où la poussée est souvent maximale.
- **Capacité** `S_C` : sans statistiques de rupture des composants, elle se déduit de la **charge de rupture minimale** `S_mbs` des composants neufs, fabriqués selon des normes reconnues.
- **Critère** : `S_C > T_d` à l'ULS ; même critère à l'ALS, avec `T_d` calculée **une ligne rompue**.

Séparer moyenne et dynamique demande une tension **dynamique** : c'est ce que MoorDyn donne et que le quasi-statique sous-estime. Les valeurs des facteurs et la charge de rupture de la chaîne ne sont pas dans ce dépôt : vous les justifiez avec la norme (phase 4, étape 3).

## Ordres de grandeur, par la méthode

Aucun nombre du projet ici ; refaites chaque calcul avec les données du fichier MoorDyn.

- **Mode de segment** : calculez `ω_n` avec `N`, `L`, `EA` et `μ` du fichier, puis comparez sa période `2π/ω_n` au pas `dtM` du fichier : le pas doit être nettement plus petit.
- **Modes axiaux** : calculez `c_z` puis `f_1` ; placez-le face aux fréquences de la houle et à la bande où vous voyez un pic dans le spectre de `FAIRTEN`.
- **Traînée par mètre** : `½ ρ C_d D`, avec la convention de MoorDyn (surface `D·l`) ; comparez le fichier et OC4 à diamètre égal.
- **Quasi-statique contre dynamique** : comparez d'abord les **moyennes**, qui doivent être proches (Wendt *et al.*, 2016 : MAP++ donne la moyenne juste), puis les **maximums**. En cas d'écart de moyenne, vérifiez d'abord la numérotation des lignes et le repère (voir « `FAIRTEN`, `ANCHTEN` »).
- **Unités** : `BA` en N·s ; `kBot` en Pa/m ; tensions de sortie en N.

## Ce que le modèle ne permet pas de conclure

- La **flexion** des lignes (absente de MoorDyn-F), le **frottement** au fond dans le modèle du projet.
- L'effet de la houle et du courant **sur les lignes elles-mêmes** (eau calme dans le fichier).
- L'**équivalence** de `BA/-zeta = −1` avec l'amortissement structurel d'OC4 ; l'origine des coefficients `Cd`, `Ca` du fichier.
- Les **tensions brusques** : aucun critère ni modèle dans les sources disponibles.
- La **charge de rupture** de la chaîne et les valeurs des facteurs de charge : à justifier avec la norme.
- **Lacunes** : équations complètes de MoorDyn et leur validation (Hall et Goupee, 2015) ; frottement de fond dans MoorDyn ; norme d'ancrage de position (DNV-OS-E301) et successeur de DNV-OS-J103 : non disponibles ici. La **fatigue des lignes** n'est pas traitée par cette fiche.

## Pour aller plus loin

Le master du sous-module « Ancrage dynamique » (chemin en tête de cette fiche) donne la discrétisation par éléments finis, les coefficients comparés source par source, l'amortissement de dérive lente de Molin et les mesures publiées.
Sources principales : documentation de MoorDyn (pages `structure`, `inputs`, `troubleshooting`, `initialization`, `waterkinematics`) ; M. Hall, *MoorDyn V2*, NREL/CP-5000-76555, 2020 ; F. Wendt, A. Robertson, J. Jonkman, M. Andersen, NREL/CP-5000-65822, ISOPE 2016 ; M. Masciola, A. Robertson, J. Jonkman, A. Coulling, A. Goupee, ISOPE 2013 ; A. J. Coulling *et al.*, *J. Renewable Sustainable Energy* 5, 023116, 2013 ; J. Jonkman, W. Musial, rapport OC3, NREL/TP-5000-48191, 2010 ; *FEAM Theory Manual* (NREL) ; B. Molin, *Offshore Structure Hydrodynamics*, § 7.7.4 ; A. Robertson *et al.*, définition OC4, NREL/TP-5000-60601, 2014, § 5 ; DNV-OS-J103, juin 2013, Sec. 8.
Fiches voisines : [F4](F4_Morison.md) (Morison), [F7](F7_Catenaire-statique.md) (caténaire statique), [F9](F9_Fatigue-de-structure.md) (fatigue de structure). Le [Formulaire](FORMULAIRE.md) rassemble les relations de base.
