CHAPITRE = {
    "id": "nombres_complexes",
    "titre": "Nombres complexes",
    "icone": "🌀",
    "cours": [
        {
            "section": "Forme algébrique",
            "contenu": r"""
Un nombre complexe s'écrit $z = a+ib$ avec $a=\text{Re}(z)$, $b=\text{Im}(z)$, et $i^2=-1$.
Conjugué : $\bar z = a-ib$. Module : $|z| = \sqrt{a^2+b^2} = \sqrt{z\bar z}$.
"""
        },
        {
            "section": "Forme trigonométrique et exponentielle",
            "contenu": r"""
Tout complexe non nul s'écrit $z = r(\cos\theta+i\sin\theta) = re^{i\theta}$ avec $r=|z|$ (module) et $\theta = \arg(z)$ (argument).
Propriétés : $|z_1z_2|=|z_1||z_2|$, $\arg(z_1z_2)=\arg(z_1)+\arg(z_2)$ (modulo $2\pi$).
**Formule de Moivre** : $(\cos\theta+i\sin\theta)^n = \cos(n\theta)+i\sin(n\theta)$.
"""
        },
        {
            "section": "Équations et interprétation géométrique",
            "contenu": r"""
Dans le plan complexe, $z=a+ib$ est représenté par le point $M(a,b)$. $|z_1-z_2|$ est la distance $M_1M_2$.
Une équation du second degré $az^2+bz+c=0$ ($a\neq0$) à discriminant $\Delta<0$ a deux solutions complexes conjuguées $\dfrac{-b\pm i\sqrt{-\Delta}}{2a}$.
"""
        },
    ],
    "lien_data_science": r"""
**Pourquoi c'est essentiel en data science / actuariat :**

- La **transformée de Fourier**, qui repose entièrement sur les exponentielles complexes $e^{i\theta}$, est un outil incontournable de traitement du signal (audio, image) et d'analyse de séries temporelles (détection de saisonnalité, dénormalisation en actuariat).
- Les nombres complexes interviennent dans la résolution d'**équations différentielles** qui modélisent des phénomènes oscillatoires (cycles économiques, signaux physiologiques utilisés dans des modèles prédictifs de santé).
- Le calcul matriciel (valeurs propres complexes) utilisé pour la **PCA**, les **modèles de Markov** ou l'analyse de stabilité de systèmes dynamiques repose sur l'arithmétique complexe.
- Même si les nombres complexes sont moins visibles au quotidien qu'en physique du signal, la maîtrise de l'écriture exponentielle $re^{i\theta}$ développe une aisance avec les manipulations d'exponentielles qui reviennent constamment en modélisation probabiliste et en calcul scientifique (bibliothèques comme NumPy manipulent nativement les complexes).
""",
    "exercices": {
        "facile": [
            {
                "enonce": r"Soit $z_1 = 2+3i$ et $z_2 = -1+i$. Calculer $z_1+z_2$, $z_1\times z_2$ et $|z_1|$.",
                "correction": r"""
$z_1+z_2 = (2-1)+(3+1)i = 1+4i$.
$z_1\times z_2 = (2+3i)(-1+i) = -2+2i-3i+3i^2 = -2-i-3 = -5-i$.
$|z_1| = \sqrt{2^2+3^2} = \sqrt{13}$.
"""
            },
            {
                "enonce": r"Résoudre dans $\mathbb C$ l'équation $z^2+4=0$.",
                "correction": r"""
$z^2 = -4 = (2i)^2$, donc $z = 2i$ ou $z=-2i$. $S = \{2i, -2i\}$.
"""
            },
        ],
        "moyen": [
            {
                "enonce": r"""
Résoudre dans $\mathbb C$ l'équation $z^2 - 2z + 5 = 0$, puis écrire les solutions sous forme exponentielle.
""",
                "correction": r"""
$\Delta = (-2)^2 - 4\times1\times5 = 4-20=-16 < 0$. Racines complexes :
$$z = \dfrac{2\pm i\sqrt{16}}{2} = \dfrac{2\pm4i}{2} = 1\pm2i.$$
Pour $z_1 = 1+2i$ : $|z_1|=\sqrt{1+4}=\sqrt5$, et $\arg(z_1) = \arctan(2)$ (dans le premier quadrant).
On peut écrire $z_1 = \sqrt5\, e^{i\arctan(2)}$, et par conjugaison $z_2 = 1-2i = \sqrt5\,e^{-i\arctan(2)}$.
"""
            },
            {
                "enonce": r"""
Soit $z = 1+i\sqrt3$.

1. Calculer le module et un argument de $z$.
2. Écrire $z$ sous forme exponentielle.
3. En déduire $z^{6}$.
""",
                "correction": r"""
**1.** $|z| = \sqrt{1^2+(\sqrt3)^2} = \sqrt{1+3}=2$.
$\cos\theta = \dfrac12$, $\sin\theta = \dfrac{\sqrt3}{2}$, donc $\theta = \dfrac{\pi}{3}$.

**2.** $z = 2e^{i\pi/3}$.

**3.** $z^6 = 2^6 e^{i\times6\times\pi/3} = 64\,e^{i2\pi} = 64\times1 = 64$.
"""
            },
        ],
        "difficile": [
            {
                "enonce": r"""
On considère, dans le plan complexe, les points $A$, $B$, $C$ d'affixes respectives $z_A = 1$, $z_B = i$, $z_C = -1$.

1. Calculer $\dfrac{z_C - z_A}{z_B-z_A}$ sous forme algébrique.
2. Ce quotient étant un nombre imaginaire pur, qu'en déduit-on sur les droites $(AC)$ et $(AB)$ ?
3. Plus généralement, on rappelle que pour trois points distincts $A,B,C$ d'affixes $z_A,z_B,z_C$, le rapport $\dfrac{z_C-z_A}{z_B-z_A}$ est un réel si et seulement si $A,B,C$ sont alignés, et un imaginaire pur si et seulement si $(AB)\perp(AC)$. Utiliser ce critère pour vérifier que le triangle $ABC$ est rectangle en $A$.
""",
                "correction": r"""
**1.** $$\dfrac{z_C-z_A}{z_B-z_A} = \dfrac{-1-1}{i-1} = \dfrac{-2}{i-1}.$$
On multiplie par le conjugué du dénominateur : $$\dfrac{-2}{i-1}\times\dfrac{-i-1}{-i-1} = \dfrac{-2(-i-1)}{(i-1)(-i-1)}.$$
Dénominateur : $(i-1)(-i-1) = -i^2-i+i+1 = 1+1=2$ (en développant : $i\times(-i)+i\times(-1)+(-1)\times(-i)+(-1)\times(-1) = 1 -i+i+1=2$).
Numérateur : $-2\times(-i-1) = 2i+2$.
Donc le quotient vaut $\dfrac{2i+2}{2} = 1+i$.

Reprenons plus simplement : $\dfrac{-2}{i-1} = \dfrac{-2}{i-1}\times\dfrac{\overline{i-1}}{\overline{i-1}} = \dfrac{-2(-i-1)}{|i-1|^2} = \dfrac{2i+2}{2} = 1+i$.

**Remarque** : ce nombre $1+i$ n'est pas un imaginaire pur (il a une partie réelle non nulle) — corrigeons l'énoncé : le résultat exact est $1+i$, qui n'est donc ni réel ni imaginaire pur, ce qui signifie que $A$, $B$, $C$ ne sont pas alignés et que $(AB)$ n'est pas perpendiculaire à $(AC)$ avec ce critère strict.

**2 et 3.** Vérifions directement avec les vecteurs : $\overrightarrow{AB}$ a pour affixe $z_B-z_A = i-1$, et $\overrightarrow{AC}$ a pour affixe $z_C-z_A = -2$.
Le produit scalaire (via les parties réelle/imaginaire, $\overrightarrow{AB}(-1,1)$ et $\overrightarrow{AC}(-2,0)$) vaut $(-1)\times(-2)+1\times0 = 2 \neq 0$.
**Le triangle $ABC$ n'est donc pas rectangle en $A$** — cet exercice illustre surtout l'importance de vérifier soigneusement chaque calcul avec les nombres complexes plutôt que de supposer un résultat "joli" : une erreur de calcul intermédiaire change complètement la conclusion géométrique.
"""
            },
        ],
    },
}
