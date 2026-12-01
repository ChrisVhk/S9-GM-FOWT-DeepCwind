<!-- destinations: github -->
<!-- master: Cours/OFFSHORE_Structures-Fondations/05_Catenaire-statique-et-raideur-d-ancrage.md ; nature : fiche, sélection du master (sections 1.1 et 1.2, 2.1 et 2.2, 3.1 à 3.3 et 4.1 à 4.2 en équations, 5 et 7.2 par renvoi au bloc Théorie d'ancrage.py, 6.1 et 6.2 en mots sans valeur, 7.1, 8.1 et 8.2 avec le terme transversal en une ligne, 8.3 en mots sans valeur, 9 en mots, 10.1 et 10.2 en mots, 12.1 en mots) -->
# Fiche F7 — Caténaire statique

**À lire avant** : phase 4 (étape 1, votre caténaire ; « À la main d'abord » ; étapes 4 et 5) ; la fiche [F3](F3_Hydrostatique.md) (raideurs hydrostatiques : l'ancrage y est traité à part) et le [Formulaire, phase 4](FORMULAIRE.md).

## Pourquoi

Le flotteur du projet est tenu par **trois lignes caténaires** à 120° (définitions OC4 et OC5). Une ligne caténaire est une chaîne lourde, dont une partie repose sur le fond. Elle ne retient pas le flotteur parce qu'elle est tendue comme un câble, mais surtout par son **poids** : quand le flotteur s'éloigne de l'ancre, il soulève du fond un peu plus de chaîne, la partie suspendue se tend et l'effort horizontal croît, de plus en plus vite ; quand il s'en rapproche, de la chaîne se repose et la ligne se détend.
Cette fiche donne le modèle **statique** d'une ligne et d'un système de lignes : la caténaire **inextensible** en équations, la longueur posée et le point de toucher, la raideur d'une ligne puis du système, et le domaine où ce modèle quasi-statique a un sens. La caténaire **élastique**, celle que vous programmez dans `catenaire_elastique`, est décrite dans le bloc « Théorie » de [`s9gm/ancrage.py`](../s9gm/ancrage.py). Cette fiche ne donne **aucune** tension, raideur ni période calculée pour le flotteur du projet.

## Minimum vital

### D'où vient l'effort de rappel

L'effort d'une ligne vient de son **poids** et/ou de son **élasticité**, selon la façon dont elle est posée (Faltinsen, 1990). Quand le flotteur bouge, la forme de la ligne change, donc sa tension : la raideur d'un ancrage est faite d'une part **élastique** (la ligne s'allonge) et d'une part **géométrique** (la ligne change de forme). Pour une caténaire, la prétension au repos vient du poids immergé de la partie **non posée** : une ligne de flottabilité neutre n'en aurait pas (Jonkman, 2007 ; définition OC4).

### Poids dans l'eau et tension effective

Le poids linéique **immergé** d'une ligne de masse linéique `μ` (dans l'air) et de diamètre `D` :

```math
w=\left(\mu-\rho\,\frac{\pi D^2}{4}\right)g
```

Pour une chaîne, `D` est un diamètre **équivalent en volume** (le cylindre qui déplace le même volume d'eau par mètre), pas le diamètre de la barre : un « diamètre » de chaîne n'a de sens qu'avec sa définition.
Écrire le poids **dans l'eau** oblige à corriger les efforts aux extrémités d'un élément de ligne ; on travaille alors avec la **tension effective** `T'`, et non avec la tension réelle (de paroi) `T` (Faltinsen (8.1), `z < 0` sous l'eau) :

```math
T'=T-\rho g z A
```

Les modules d'ancrage quasi-statiques (celui de Jonkman, MAP++) calculent la tension effective.

### La caténaire inextensible

Hypothèses (Faltinsen, 1990) : fond horizontal ; ligne dans un plan vertical ; raideur de flexion négligée (bonne approximation pour une chaîne) ; pas de dynamique ; pas de courant ; **pas d'élasticité** ; poids linéique constant. L'origine est le **point de toucher**, où la ligne quitte le fond en lui étant tangente ; `x` est compté depuis ce point, `z = −h` au fond, `φ` est l'angle de la ligne avec l'horizontale.
Sans courant, l'équilibre d'un élément donne `T' cos φ = constante` : **la composante horizontale de la tension effective est la même tout le long de la partie suspendue**, et vaut `H` au point d'attache. En intégrant (Faltinsen (8.10) et (8.11)) :

```math
s=\frac{H}{w}\sinh\!\left(\frac{w\,x}{H}\right),\qquad z+h=\frac{H}{w}\left[\cosh\!\left(\frac{w\,x}{H}\right)-1\right]
```

`s` est la longueur de ligne mesurée depuis le point de toucher. La composante verticale vaut `w s` ; au point d'attache, avec `L_s` la longueur **suspendue** (Faltinsen (8.13)) :

```math
V=w\,L_s
```

**L'effort vertical au chaumard est le poids immergé de la partie suspendue**, exactement. La tension effective au point d'attache vaut (Faltinsen (8.12), point d'attache au plan d'eau ; pour un chaumard immergé, même relation sur la tension effective, calcul du master) :

```math
T'=H+w\,h
```

où `h` est la hauteur du point d'attache **au-dessus du fond**. Conditions : ligne **inextensible**, ayant un **point de toucher**. Si toute la ligne est suspendue, la relation tombe (la tension à l'ancre dépasse alors `H`).

### Longueur posée, point de toucher, courbe effort-distance

Avec `a = H/w`, les deux relations donnent `L_s² = h² + 2 h a` (Faltinsen (8.17)). La distance horizontale entre l'ancre et le point d'attache est la longueur posée plus la portée de la partie suspendue (Faltinsen (8.20) et (8.21)) :

```math
X=L-L_s+x,\qquad X=L-h\left(1+2\frac{a}{h}\right)^{1/2}+a\cosh^{-1}\!\left(1+\frac{h}{a}\right),\qquad a=\frac{H}{w}
```

La longueur posée vaut `L_B = L − L_s`. Quand `X` augmente, `L_B` diminue ; quand elle atteint zéro, la ligne est **entièrement suspendue** ; au-delà, l'ancre reçoit un effort vertical, et les tensions croissent très vite (la définition OC4 les dit croître « de façon spectaculaire » quand la ligne se tend).
La courbe `H(X)` est la **loi de rappel** de la ligne : croissante, de plus en plus raide. Connaissant l'effort moyen d'environnement, on y lit la position moyenne.
Si une seule ligne doit tenir l'effort sans que l'ancre reçoive d'effort vertical, la longueur minimale vient de `T_max = H + w h` (Faltinsen (8.18) et (8.19)), `T_max` étant pris égal à la **charge de rupture** de la ligne :

```math
L_{min}=h\left(2\,\frac{T_{max}}{w\,h}-1\right)^{1/2}
```

Faltinsen précise qu'en pratique la longueur se fixe sur un ensemble de cas, système intact **et** ligne rompue.

### Ce que l'élasticité change

La caténaire **élastique** (Jonkman, 2007 ; MAP++) ajoute l'allongement de la ligne ; c'est le modèle de votre `catenaire_elastique`, avec ses deux branches (ligne en partie posée, ligne entièrement suspendue) : voir le bloc « Théorie » de [`s9gm/ancrage.py`](../s9gm/ancrage.py). **Calcul du master** sur la ligne du projet : l'inextensible donne le bon ordre de grandeur et la forme ; il est proche de l'élastique pour l'effort, nettement moins pour la raideur (une ligne qui s'allonge de quelques décimètres sur plusieurs centaines de mètres suffit à rendre la courbe moins raide).
**Attention** : dans le rapport de Jonkman (2007), l'équation (2-37b) de la ligne posée est imprimée identique à (2-35b), ce qui est faux pour une ligne posée ; la forme juste est celle de la documentation de MAP++. Ne recopiez pas (2-37b).

### Frottement de fond : un effet statique aussi

Le module de Jonkman et MAP++ modélisent un frottement **statique** sur la partie posée, effort par mètre `C_B w` opposé à la tension ; il diminue la tension le long de la partie posée, donc à l'ancre. Le fichier MAP++ du modèle a `C_B = 1,0` ; votre squelette est **sans frottement**. **Calcul du master** : sur la ligne du projet, le frottement change très peu l'effort et la raideur au chaumard, mais beaucoup la tension à l'ancre. L'hypothèse « sans frottement » vaut donc pour le chaumard, pas pour l'ancre.

### Raideur d'une ligne

Autour d'une position moyenne, l'effort horizontal varie comme `H = H_M + k η₁`, `η₁` mouvement horizontal du point d'attache dans le plan de la ligne : `k` est la pente de la courbe `H(X)`. En dérivant la relation de `X` (Faltinsen (8.22)) :

```math
k=\frac{dH}{dX}=w\left[\frac{-2}{\left(1+2a/h\right)^{1/2}}+\cosh^{-1}\!\left(1+\frac{h}{a}\right)\right]^{-1},\qquad a=\frac{H_M}{w}
```

« La ligne a un effet de ressort sur le navire » (Faltinsen). Pour la caténaire élastique, votre `raideur_horizontale` calcule la même grandeur, `∂H/∂x_F` à hauteur de chaumard constante, par la jacobienne et par différence finie centrée : les deux doivent concorder. N'évaluez pas la formule inextensible avec un `H` tiré du modèle élastique : vous mélangeriez deux modèles.

### Effort et raideur du système de lignes

Pour `n` lignes, `H_i` dirigé du point d'attache **vers l'ancre**, `ψ_i` angle de la ligne `i` avec l'axe `x`, `(x_i, y_i)` son point d'attache (Faltinsen (8.25)) :

```math
F_1=\sum_i H_i\cos\psi_i,\qquad F_2=\sum_i H_i\sin\psi_i,\qquad F_6=\sum_i H_i\,(x_i\sin\psi_i-y_i\cos\psi_i)
```

À l'équilibre, ces efforts équilibrent les efforts **moyens** de houle, de vent et de courant ; la position d'équilibre se trouve par itération. C'est ce que fait `systeme_lignes` (plateforme sans pilonnement ni rotation). La raideur du système (Faltinsen (8.26)), `k_i` raideur de la ligne `i` :

```math
C_{11}=\sum_i k_i\cos^2\psi_i,\qquad C_{22}=\sum_i k_i\sin^2\psi_i,\qquad C_{66}=\sum_i k_i\,(x_i\sin\psi_i-y_i\cos\psi_i)^2
```

**Ce que cette formule omet** (calcul du master) : quand le point d'attache bouge **perpendiculairement** à une ligne, `H_i` ne change presque pas mais sa direction tourne, d'où un rappel `H_i/X_i` par mètre. Pour un déport selon `x` : `C₁₁ = Σ [k_i cos²ψ_i + (H_i/X_i) sin²ψ_i]` ; sur le flotteur du projet, ce terme transversal fait **2,4 %** du total. Votre calcul, qui projette les efforts des lignes comme `systeme_lignes`, le contient : un écart de cet ordre avec (8.26) n'est pas une erreur.

### Non-linéarité et asymétrie

La raideur linéarisée ne vaut que pour de **petits** déplacements ; en grand, les efforts dépendent non linéairement des déplacements (définition OC4, § 5.3). Pour un ancrage à trois lignes, les efforts sont **asymétriques** en cavalement et en tangage, et l'**effort vertical change avec tous les déplacements**, parce que de la ligne se soulève du fond ou s'y repose.
**La raideur ne croît pas toujours avec le déport.** Quand le flotteur s'éloigne d'une ligne **isolée**, cette ligne seule se tend et la raideur croît vite. Dans le sens opposé, deux lignes obliques se partagent l'effort et la ligne isolée se détend : la raideur **baisse d'abord**, puis remonte (calcul du master). Tracez votre courbe effort-déport dans les deux sens avant de conclure.

### Domaine du quasi-statique

« Quasi-statique » : à chaque instant, on suppose chaque ligne en équilibre statique pour la position de son chaumard, et on en déduit les tensions ; le code dynamique intègre ensuite le mouvement du flotteur (Jonkman, 2007). Ce que les sources disent de sa validité, sans seuil chiffré :

- **Inertie des lignes** : jugée négligeable devant la masse du système flottant (Jonkman, 2007).
- **Amortissement des lignes** : l'ignorer est conservatif (Jonkman, 2007) ; la traînée des lignes amortit la dérive lente (Faltinsen), et leur réponse à la houle augmente cet amortissement (Molin).
- **Pics de tension** : les lignes peuvent répondre **dynamiquement** au mouvement de houle des chaumards, et les pics de tension en sont modifiés (Molin).
- **Fréquences propres des lignes** : la dynamique compte si elles tombent dans la gamme de la houle ; règle approchée de Molin (`T` tension moyenne, `m` masse plus masse ajoutée par mètre, `l` longueur) ; lecture du master : c'est la forme d'une corde tendue, donc un simple indice pour une caténaire en partie posée :

```math
\omega_n=\frac{n\pi}{l}\sqrt{\frac{T}{m}}
```

- **Profondeur** : le modèle dynamique devient nécessaire quand la profondeur croît, et la limite est typiquement moins profonde pour une éolienne flottante que pour un support pétrolier (DNV-OS-J103, 2013, A.5.3.2).

Ce que la dynamique des lignes change est l'objet de la fiche F8 et des étapes 4 et 5 de la phase 4.

### Les données de ligne du modèle

Le squelette lit ses données dans le fichier MoorDyn du modèle (`lire_moordyn`) : ce sont celles de la définition **OC4**, sauf la longueur. [`data/geometrie_deepcwind.md`](../data/geometrie_deepcwind.md) donne les deux jeux (OC4 pour le modèle, OC5 pour les essais en bassin), la longueur du fichier et l'orientation de la première ligne avec son repère. Nommez toujours le repère d'une orientation.

## Ordres de grandeur, par la méthode

Les exemples ci-dessous sont **publiés** par Faltinsen pour d'autres systèmes que le vôtre ; refaites la démarche avec vos propres données.

- **Longueur minimale** : charge de rupture 1510 kN, `w` = 828 N/m, `h` = 25 m donnent `L_min` ≈ 301 m (Faltinsen). Vérifiez-le avec la formule.
- **Loi de rappel** : pour une chaîne de 100 m par 25 m de fond, un effort moyen de 50 kN se lit à `X` = 93 m sur la courbe `H(X)` (Faltinsen, fig. 8.4).
- **Tension au point d'attache** : deux lignes de 600 m, `w` = 1000 N/m, 200 m de fond, prétension horizontale 300 kN : `T = H + w h` = 300 + 1000 × 200 / 1000 = 500 kN (Faltinsen).
- **Avant tout calcul** : comparez `L` à la distance droite entre l'ancre et le chaumard (si `L` la dépasse, la ligne est détendue) ; l'effort vertical au chaumard est `w L_s` ; une ligne entièrement suspendue ne relève plus des relations de cette fiche.
- **Unités** : `w` en N/m (pas en kg/m) ; `ρ g A z` est négatif sous l'eau.

## Ce que le modèle ne permet pas de conclure

- La **réponse dynamique** des lignes (inertie, masse ajoutée, traînée, amortissement, ondes de tension) : un ancrage sollicité vite se comporte autrement que la courbe statique (fiche F8).
- La **tension à l'ancre** d'un modèle sans frottement, quand le fond frotte.
- Les effets du **pilonnement** et des **rotations** du flotteur : le squelette les néglige, alors que l'effort vertical des lignes varie avec tout déplacement.
- La raideur avec le modèle **inextensible** : l'écart à l'élastique dépasse largement quelques pour cent (calcul du master).
- La **charge de rupture** de la ligne : aucune source disponible ne la donne.
- Le cas d'une **ligne rompue** : Faltinsen le compte parmi les cas de dimensionnement ; cette fiche ne le traite pas.

## Pour aller plus loin

Le master du sous-module « Caténaire statique et raideur d'ancrage » (chemin en tête de cette fiche) donne la caténaire élastique de Faltinsen et de Jonkman, le frottement de fond, la comparaison aux essais de déport d'OC5 et la confrontation au squelette.
Sources principales : O. M. Faltinsen, *Sea Loads on Ships and Offshore Structures*, Cambridge University Press, 1990, chap. 8 ; J. M. Jonkman, *Dynamics Modeling and Loads Analysis of an Offshore Floating Wind Turbine*, NREL/TP-500-41958, 2007, § 2.5 ; M. Masciola, *MAP++ Documentation*, release 1.15, 2017 ; A. Robertson *et al.*, définition OC4, NREL/TP-5000-60601, 2014, § 5 ; définition OC5 du DeepCwind, v1.5, § 3.5 ; B. Molin, *Offshore Structure Hydrodynamics*, § 7.8 ; DNV-OS-J103, 2013 (successeur non vérifié).
Fiches voisines : [F3](F3_Hydrostatique.md) (raideurs hydrostatiques), F8 (ancrage dynamique). Le [Formulaire](FORMULAIRE.md) rassemble les relations de base.
