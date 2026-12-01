<!-- destinations: github -->
<!-- master: Cours/OFFSHORE_Structures-Fondations/04_Aero-amortissement-des-flotteurs.md ; nature : fiche, sélection du master (sections 0.3, 1, 2.1 à 2.3, 3.1 à 3.4, 4.1 et 4.2 en mots, 5.1 à 5.4, 6.1 à 6.4 en mots, 7.1, 7.2 et 7.4, hypothèses de 7.3 en mots sans aucun chiffre, 8.2 sans valeur, 8.3, 9, 11.1 et 11.2) -->
# Fiche F6 — Aérodynamique et amortissement négatif

**À lire avant** : phase 2 (lâchers, simulations sous vent, sensibilité) ; les fiches [F1](F1_Aero-regulation.md) (régions de régulation, poussée) et [F5](F5_Hydrodynamique-potentielle.md) (oscillateur, amortissement, périodes propres).

## Pourquoi

Un flotteur tangue et cavale **lentement**, avec des périodes de plusieurs dizaines de secondes, et l'eau l'amortit peu. Le rotor, lui, change de poussée quand le vent relatif change. Si la poussée **s'oppose** au mouvement du moyeu, elle l'amortit. Si elle le **suit**, elle l'entretient : c'est l'amortissement aérodynamique **négatif**. La régulation de la vitesse du rotor décide de ce signe au-dessus du vent nominal.
Cette fiche vous dit d'où vient cet amortissement, quand il change de signe, ce que la commande y fait, et ce que vos lâchers de la phase 2 peuvent ou non en montrer. Elle ne donne **aucune** période propre ni aucun taux d'amortissement pour le flotteur du projet.

## Minimum vital

### Deux amortissements à ne jamais confondre

| | Réponse de l'**erreur de vitesse du rotor** | Mouvement de **tangage du flotteur** |
|---|---|---|
| Ce qui oscille | l'écart entre la vitesse du rotor et sa consigne | l'angle de tangage `ξ` (ou le déplacement du moyeu `x = L_HH ξ`) |
| Terme défavorable | à puissance constante, le couple générateur baisse quand la vitesse augmente : terme toujours négatif ; il disparaît à couple constant | la pente `∂T/∂V` de la poussée, qui peut être négative |
| Ce qui agit directement | gains de calage, loi de couple | poussée, hydrodynamique, ancrage |

Passer la Région 3 à couple constant supprime le terme négatif de la **première** colonne ; d'après Jonkman (2008), cela n'améliorerait pas le tangage de la barge qu'il étudie. Les deux colonnes se couplent pourtant par la fréquence de la commande : c'est l'objet de la suite.
**Notation** : la fiche F1 note le calage des pales `β` ; ici, comme dans les articles cités, il est noté `θ`. « Pitch » désigne en anglais le calage **ou** le tangage : lisez le contexte.

### La poussée passe par un maximum près du vent nominal

Sous le nominal (11,4 m/s pour la NREL 5 MW), la poussée croît avec le vent. Au-dessus, le calage tourne vers la mise en drapeau pour tenir la vitesse du rotor, et la poussée **stationnaire** baisse quand le vent augmente. Jonkman *et al.* (2009) attribuent ce pic au passage du réglage par le couple au réglage par le calage, et le disent typique de ce type de machine (maximum ≈ 820 kN sur leur figure 9-1). Les régions de régulation sont celles de la fiche F1.

### Du mouvement du moyeu à l'amortissement

Quand le moyeu avance vers le vent, le vent relatif augmente ; quand il recule, il diminue. Jonkman (2008) traite le flotteur comme un corps rigide à un seul degré de liberté, le tangage `ξ`, la poussée agissant avec le bras de levier `L_HH` (hauteur du moyeu). Un tangage positif déplace le moyeu sous le vent. Au premier ordre, en ne faisant varier que la vitesse du moyeu `\dot x` :

```math
T=T_0-\frac{\partial T}{\partial V}\,\dot x
```

Reportée dans l'équation du tangage et ramenée au moyeu, la pente de poussée s'**ajoute** à l'amortissement hydrodynamique :

```math
M_x\,\ddot x+\left(\frac{B_{Radiation}+B_{Viscous}}{L_{HH}^2}+\frac{\partial T}{\partial V}\right)\dot x+K_x\,x=T_0,\qquad \zeta_x=\frac{C_x}{2\sqrt{K_xM_x}}
```

où `C_x` est la parenthèse, `M_x` l'inertie (masse ajoutée comprise) et `K_x` la raideur (hydrostatique et lignes), toutes deux divisées par `L_HH²`. Une pente `∂T/∂V` négative ne suffit **pas** à rendre `ζ_x` négatif : il faut qu'elle dépasse, en valeur absolue, le terme hydrodynamique.
Hypothèses de ce modèle : le moyeu bouge lentement, le sillage répond à sa vitesse comme à une variation de vent ; la mémoire du rayonnement est négligée ; amortissement visqueux et raideur des lignes sont linéarisés. Pour la barge, Jonkman note qu'avec un tangage de 5° la commande passe sans cesse d'un côté à l'autre du nominal, sauf aux vents moyens extrêmes ; on peut en déduire que le modèle linéaire a une portée limitée.

### Le signe selon la région

`∂T/∂V` n'a pas de valeur unique : elle dépend de ce que fait le calage pendant le mouvement. Jonkman (2008) encadre l'amortissement réel par **deux bornes** :

| | Boucle fermée **idéale** | Boucle **ouverte** |
|---|---|---|
| Calcul | pente de la courbe de poussée stationnaire | perturbation du vent à calage fixe |
| Calage | suit le vent, sans erreur de vitesse | immobile pendant la perturbation |
| Pourquoi c'est une borne | une commande réelle réagit à l'erreur de vitesse, pas au vent | la commande ne réagit pas du tout |

Pour la **barge** ITI Energy (amortissement **total**, aérodynamique et hydrodynamique) : sous le nominal, les deux bornes sont positives ; juste au-dessus, la borne fermée idéale devient **négative** (sous −10 %) alors que la boucle ouverte reste positive ; vers 25 m/s, l'hydrodynamique reprend le dessus. Ces chiffres valent pour la barge, ni pour une spar ni pour un semi-submersible.
Larsen et Hanson (2007) expliquent le même basculement par la **fréquence** :

- **variation rapide** du vent relatif : ni les vitesses induites ni le calage n'ont le temps de changer, la pente reste positive, l'amortissement aussi (cas habituel à terre, où la commande est lente devant la tour) ;
- **mouvement lent** d'un flotteur : si la commande est plus rapide que le mouvement, la poussée suit la pente quasi statique ; au-dessus du nominal, l'amortissement aérodynamique devient négatif.

L'amortissement réel se situe entre les deux bornes. Pour la barge et le cas simulé, Jonkman montre qu'il dépasse nettement la borne basse ; c'est une comparaison de simulations, pas une mesure.
**À retenir** : dire « l'amortissement est négatif en Région 3 » sans préciser la commande, le flotteur et le vent est faux.

### La régulation de la vitesse du rotor

Au-dessus du nominal, un régulateur proportionnel-intégral agit sur le **calage** à partir de l'**erreur de vitesse** du rotor. Le gain proportionnel amortit cette erreur, le gain intégral la rappelle. Jonkman *et al.* (2009) règlent ces gains pour donner à l'erreur de vitesse une pulsation propre et un taux d'amortissement choisis, et les réduisent quand le calage augmente, parce que la puissance devient plus sensible au calage. Ce modèle de la commande ne contient **aucun** mouvement de flotteur : c'est la première colonne du tableau ci-dessus.

### Couplage : la chaîne d'effets

Le flotteur tangue vers le vent ; le vent relatif augmente ; pour tenir la vitesse du rotor, la commande cale les pales vers la mise en drapeau ; la poussée **baisse** pendant que le moyeu va vers le vent, et inversement. Si la commande est rapide devant ce mouvement, l'amortissement aérodynamique devient négatif.

- **Spar Hywind** (Larsen et Hanson, 2007) : avec la commande d'une machine posée, plus rapide que le mouvement de la tour flottante, la réponse est **instable** ; avec une commande ralentie, elle redevient stable. Leur règle : la plus basse fréquence propre de la commande doit rester sous la plus basse fréquence **critique** du mouvement de la tour, c'est-à-dire celle d'un mode peu amorti par l'eau et les lignes (le tangage).
- **Barge ITI Energy** (Jonkman, 2008) : la commande de base (0,6 rad/s) est un peu plus rapide que le tangage de la barge (0,5420 rad/s). Cet ordre **peut** introduire un amortissement négatif ; il ne l'impose pas.
- **Spar OC3-Hywind** (rapport OC3, 2010) : la commande est modifiée pour écarter le risque sur le **tangage**, mais les simulations montrent une instabilité **mineure** du **cavalement**, induite par la commande, en eau calme (sans houle, l'amortissement de rayonnement manque). Le rapport n'en tire pas de règle ; on peut seulement en déduire que passer sous la fréquence de tangage ne garantit pas, à lui seul, la stabilité de tous les modes lents.

### Le remède et ses contreparties

- **Baisser les gains, sans les annuler** (Jonkman, 2008, sur la barge) : on rapproche le système de la boucle ouverte, qui est le plafond. Sans gains de calage, l'erreur de vitesse a un amortissement **négatif** ; avec des gains trop réduits, tangage, vitesse et puissance varient beaucoup plus. Le réglage est un compromis, propre à chaque flotteur.
- **Placer la fréquence de la commande** (Larsen et Hanson, 2007) : trop rapide, la commande excite la tour flottante ; trop lente, elle laisse dériver la vitesse du rotor. Ils retiennent une fréquence sous celle du mode critique. Contrepartie : la vitesse du rotor et la puissance varient bien plus que sur une machine posée.
- **Couple constant en Région 3** : choix habituel en flottant ; il supprime le terme négatif de l'erreur de vitesse ; d'après Jonkman (2008), sans simulation, il n'améliorerait pas le tangage de la barge.

### La commande du DeepCwind dans le modèle du projet

- La définition OC4 du semi-submersible (Robertson *et al.*, 2014, § 6) **reprend délibérément** la commande de la spar OC3-Hywind : gains de calage réduits et couple constant en Région 3. Le choix repose sur la fréquence de tangage, jugée assez proche de celle de la spar. OC4 ne donne ni la fréquence propre de cette commande, ni de marge chiffrée, et ne vérifie pas la stabilité du semi-submersible avec ces gains.
- Le fichier ServoDyn du modèle (`modeles/oc4_rtest/5MW_OC4Semi_WSt_WavesWN/NRELOffshrBsline5MW_OC4DeepCwindSemi_ServoDyn.dat`) appelle cette commande (`DISCON_OC3Hywind`). C'est **voulu** par la définition OC4.
- Le code de la commande de base (`DISCON`) et celui de la commande Hywind diffèrent par les gains, le couple en Région 3, la pente de la Région 2½ et le pas de temps. **Échanger l'un pour l'autre change plusieurs paramètres à la fois** : un écart obtenu ainsi ne s'attribue pas aux seuls gains.
- La définition OC5 du même flotteur ne demande **pas** cette commande : les essais qu'elle retient sont **sans régulation** (vitesse du rotor et calage constants, lacet fixe). OC4 et OC5 diffèrent par le modèle et par les conditions d'essai : leur comparaison ne fait pas varier un seul paramètre et ne prouve ni stabilité ni instabilité.

### Ce que montrent les lâchers

Coulling *et al.* (2013) ont fait des lâchers de la maquette du DeepCwind au 1/50 sous un vent **constant** de 11,23 m/s, sans houle, avec un rotor **sans régulation** (vitesse et calage fixes). Le vent y **ajoute** de l'amortissement en cavalement et en tangage, et l'article écrit que FAST rend bien cet apport. Ces essais portent sur un seul point de fonctionnement d'un rotor non régulé : ils ne renseignent ni sur l'amortissement négatif dû à la commande, ni sur le signe selon la région.

| Lâcher | Ce qu'il contient | Ce qu'il ne montre pas |
|---|---|---|
| sans vent ni aérodynamique (vos lâchers de référence de la phase 2) | hydrodynamique, lignes et structure du modèle | effet du vent ou de la commande |
| sous vent, calage et vitesse constants | effet global du rotor à un point de fonctionnement | effet de la régulation |
| sous vent, commande active | mouvement et commande couplés | part de chaque effet, sans calcul complémentaire |

Comparer deux lignes demande de garder tous les autres réglages identiques : comparer la première à la troisième change **à la fois** l'aérodynamique et la commande.

### Dans OpenFAST : AeroDyn et ServoDyn

- **AeroDyn** calcule les charges du rotor par la théorie de l'élément de pale couplée à la quantité de mouvement. `∂T/∂V` **n'est pas une entrée** dans les extraits disponibles (tutoriel d'OpenFAST) : l'effet aérodynamique du mouvement apparaît dans le calcul couplé, si la vitesse du moyeu modifie le vent relatif et si les charges sont transmises au mouvement. La documentation qui permettrait de vérifier le détail de ces échanges n'est pas fournie.
- **ServoDyn** porte la commande. Dans le modèle, `PCMode` et `VSContrl` valent 5 ; d'après les commentaires du fichier, la commande de calage passe par une bibliothèque externe au format Bladed. Le nom `DISCON` ne suffit pas à identifier une commande : il désigne aussi une procédure et un format d'échange, employés par plusieurs contrôleurs (Hywind ici, ROSCO dans le tutoriel d'OpenFAST).

### Ce qu'il faut regarder dans vos sorties

- `PtfmPitch` et `PtfmSurge` : la décroissance d'un lâcher donne la période et l'amortissement **du cas lancé**, avec ses conditions (vent, commande). Dites toujours lesquelles.
- `TwrBsMyt` : Larsen et Hanson, sur la spar avec une commande de machine posée, trouvent l'essentiel de l'énergie du spectre du moment de tour au mode de rotation de la tour flottante. Regardez le spectre de vos cas sous vent avec cette observation en tête ; elle ne vaut pas règle de diagnostic.
- Placez la fréquence propre de tangage tirée de vos lâchers devant les ordres de grandeur ci-dessous, **dans la même unité** (rad/s ou Hz).
- **Fréquences de tangage publiées du DeepCwind**, à ne pas confondre avec la vôtre : la définition OC4 (Robertson *et al.*, 2014, § 6) donne **0,037 Hz** pour une définition de calcul (flotteur du DeepCwind portant la NREL 5 MW), sans rattacher cette valeur à un essai ni à un calcul ; la définition OC5 donne **0,0308 Hz, soit 32,5 s**, tirée d'un lâcher de la maquette en bassin (essais de 2013, rotor apparemment bloqué, turbine plus lourde que celle d'OC4). OC4 et OC5 ne décrivent pas le même système : leur écart ne fait pas varier un seul paramètre. Aucune de ces valeurs n'est une mesure faite sur le modèle du projet. Les périodes mesurées par Coulling *et al.* (2013), sur un système de même conception de flotteur mais dont la masse en tête de tour diffère, sont dans [`data/periodes_lacher_reference.md`](../data/periodes_lacher_reference.md). En phase 2, vous mesurez la fréquence **du modèle que vous lancez**, avec ses conditions : placez-la face à ces valeurs publiées, sans en attendre l'égalité, et discutez l'écart.

## Ordres de grandeur, par la méthode

Les nombres ci-dessous sont **publiés** pour d'autres flotteurs que le vôtre ; refaites la démarche avec vos propres données.

- **Unités** : une fréquence en Hz se convertit par `ω = 2πf`. Pour la barge de Jonkman (2008), le tangage à 0,5420 rad/s fait 0,0863 Hz, dans la bande de houle usuelle ; la commande de base à 0,6 rad/s fait 0,0955 Hz : un peu **plus rapide** que le tangage.
- **Vitesse du moyeu** : pour un tangage d'amplitude `ξ_a` à la pulsation `ω`, la vitesse du moyeu vaut au plus `L_HH ξ_a ω`. Avec `L_HH ≈ 90 m`, 5° (0,0873 rad) et 0,5420 rad/s : `90 × 0,0873 × 0,5420 ≈ 4,3 m/s` (Jonkman donne ≈ 4,26 m/s sans écrire `L_HH`). Avec de telles amplitudes, d'après Jonkman (2008), la commande passe sans cesse d'un côté à l'autre du nominal, sauf aux vents moyens extrêmes.
- **Bornes** : pour la barge, la borne fermée idéale descend sous −10 % juste au-dessus du nominal, la boucle ouverte reste positive et presque plate, vers 13 %, en Région 3 (Jonkman, 2008). Ces valeurs disent l'**écart possible** entre deux comportements de la commande, pas la valeur pour un autre flotteur.
- **Signe** : `ζ_x` devient négatif seulement si `−∂T/∂V` dépasse le terme hydrodynamique ramené au moyeu, `(B_Radiation + B_Viscous)/L_HH²`. Écrivez les deux termes avant de conclure.

## Ce que le modèle ne permet pas de conclure

- **Aucun taux d'amortissement aérodynamique du semi-submersible régulé** n'est donné par les sources détenues : les bornes de Jonkman portent sur la barge, les simulations de Larsen et Hanson sur la spar.
- Vos **lâchers sans vent** ne mesurent pas l'amortissement aérodynamique. Un lâcher sous vent avec la commande active mêle aérodynamique et commande.
- La règle « commande plus lente que le tangage » ne garantit pas la stabilité de **tous** les modes lents (cavalement de la spar OC3).
- La définition OC4 ne vérifie pas la stabilité du semi-submersible avec la commande reprise de la spar ; les sources détenues ne simulent pas celle du modèle du projet.
- Le modèle de tangage de Jonkman (2008) suppose un sillage qui répond au mouvement du moyeu comme à une variation de vent. Le modèle linéaire de l'erreur de vitesse, de son côté, néglige le filtre de vitesse, l'actionneur, les limites de calage et les passages entre régions.
- **Lacunes** : l'aérodynamique détaillée du rotor et les lois de commande sont à lire dans le cours fait avec le DTU et chez Hansen (*Aerodynamics of Wind Turbines*), non détenus ici ; les effets des stratégies de commande sur la fatigue du flotteur (Skaare *et al.*, 2007) et la documentation du réglage de ROSCO pour un flotteur ne sont pas disponibles.

## Pour aller plus loin

Le master du sous-module « Aéro-amortissement des flotteurs » (chemin en tête de cette fiche) donne les dérivations, le cavalement couplé au tangage, les modèles de la commande comparés, les autres voies de réglage et les normes.
Sources principales : J. M. Jonkman, *Influence of Control on the Pitch Damping of a Floating Wind Turbine*, NREL/CP-500-42589, 2008 ; T. J. Larsen, T. D. Hanson, « A method to avoid negative damped low frequent tower vibrations for a floating, pitch controlled wind turbine », *J. Phys.: Conf. Ser.* 75, 012073, 2007 ; J. Jonkman *et al.*, NREL/TP-500-38060, 2009, § 7 ; J. Jonkman, W. Musial, rapport OC3, NREL/TP-5000-48191, 2010 ; A. Robertson *et al.*, définition OC4, NREL/TP-5000-60601, 2014, § 6 ; définition OC5 du DeepCwind, v1.5 ; A. J. Coulling *et al.*, *J. Renewable Sustainable Energy* 5, 023116, 2013 ; tutoriel « Introduction to OpenFAST ».
Fiches voisines : [F1](F1_Aero-regulation.md) (régions, poussée), [F3](F3_Hydrostatique.md) (raideurs), [F5](F5_Hydrodynamique-potentielle.md) (oscillateur, périodes propres). Le [Formulaire](FORMULAIRE.md) rassemble les relations de base.
