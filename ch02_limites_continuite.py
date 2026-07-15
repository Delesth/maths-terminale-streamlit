CHAPITRE = {
    "id": "limites_continuite",
    "titre": "Limites et continuité de fonctions",
    "icone": "📈",
    "cours": [
        {
            "section": "Limites en un point et en l'infini",
            "contenu": r"""
- $\displaystyle\lim_{x \to a} f(x) = \ell$ signifie que $f(x)$ se rapproche de $\ell$ quand $x$ se rapproche de $a$.
- Formes indéterminées à connaître : $\dfrac{0}{0}$, $\dfrac{\infty}{\infty}$, $\infty - \infty$, $0 \times \infty$.
- Croissances comparées : pour $n \in \mathbb{N}^*$, $\displaystyle\lim_{x\to+\infty}\dfrac{e^x}{x^n} = +\infty$ et $\displaystyle\lim_{x\to+\infty}\dfrac{\ln x}{x^n} = 0$.
"""
        },
        {
            "section": "Continuité",
            "contenu": r"""
Une fonction $f$ est **continue en $a$** si $\displaystyle\lim_{x\to a} f(x) = f(a)$.
Les fonctions usuelles (polynômes, exponentielle, logarithme, racine, cosinus, sinus) sont continues sur leur domaine.

**Théorème des valeurs intermédiaires (TVI)** : si $f$ est continue sur $[a,b]$, alors pour tout $k$ compris entre $f(a)$ et $f(b)$, il existe $c \in [a,b]$ tel que $f(c) = k$.

**Corollaire (bijection)** : si de plus $f$ est strictement monotone sur $[a,b]$, alors pour tout $k$ compris entre $f(a)$ et $f(b)$, il existe un **unique** $c$ tel que $f(c)=k$. C'est le fondement des méthodes de résolution numérique (dichotomie).
"""
        },
    ],
    "lien_data_science": r"""
**Pourquoi c'est essentiel en data science / actuariat :**

- Le **TVI et la dichotomie** sont la base des algorithmes de recherche de racine utilisés partout en optimisation numérique (recherche du taux de rendement interne en actuariat, calibrage de modèles).
- Les **croissances comparées** expliquent pourquoi certaines fonctions de coût (loss functions) ou d'activation (sigmoïde, softmax basées sur $e^x$) se comportent différemment à grande échelle — crucial pour comprendre la stabilité numérique des réseaux de neurones.
- La notion de **continuité** est indispensable pour justifier qu'on peut interpoler, dériver et intégrer des modèles (splines, régressions lissées).
""",
    "exercices": {
        "facile": [
            {
                "enonce": r"Calculer $\displaystyle\lim_{x\to+\infty} \dfrac{2x^2 - 3x + 1}{x^2+1}$.",
                "correction": r"""
On factorise par le terme de plus haut degré au numérateur et au dénominateur :
$$\dfrac{2x^2-3x+1}{x^2+1} = \dfrac{x^2(2 - 3/x + 1/x^2)}{x^2(1+1/x^2)} = \dfrac{2-3/x+1/x^2}{1+1/x^2}.$$
Quand $x\to+\infty$, les termes en $1/x$ et $1/x^2$ tendent vers 0, donc la limite vaut $\dfrac{2}{1} = 2$.
"""
            },
            {
                "enonce": r"Justifier que l'équation $x^3 + x - 5 = 0$ admet au moins une solution dans $[1,2]$.",
                "correction": r"""
Soit $f(x) = x^3+x-5$, continue sur $\mathbb R$ comme fonction polynôme (donc sur $[1,2]$).
$f(1) = 1+1-5 = -3 < 0$ et $f(2) = 8+2-5 = 5 > 0$.
Comme $0$ est compris entre $f(1)$ et $f(2)$, le théorème des valeurs intermédiaires assure l'existence d'au moins un $c\in[1,2]$ tel que $f(c)=0$.
"""
            },
        ],
        "moyen": [
            {
                "enonce": r"Calculer $\displaystyle\lim_{x\to+\infty} \dfrac{e^x}{x^2+1}$ et $\displaystyle\lim_{x\to+\infty} x^2 e^{-x}$.",
                "correction": r"""
Par croissances comparées, $\dfrac{e^x}{x^2}\to+\infty$, donc $\dfrac{e^x}{x^2+1} = \dfrac{e^x/x^2}{1+1/x^2} \to +\infty$.

Pour la seconde : $x^2 e^{-x} = \dfrac{x^2}{e^x}$. Par croissances comparées, $\dfrac{e^x}{x^2}\to+\infty$, donc son inverse $\dfrac{x^2}{e^x}\to 0$.
"""
            },
            {
                "enonce": r"""
Soit $f(x) = x^3 - 3x + 1$ sur $[0,2]$.

1. Montrer que $f$ est strictement croissante sur $[1,2]$ (on admettra $f'(x)=3x^2-3$).
2. Montrer que l'équation $f(x)=0$ admet une unique solution $\alpha$ dans $[1,2]$.
3. Donner un encadrement de $\alpha$ à $0{,}1$ près.
""",
                "correction": r"""
1. $f'(x) = 3x^2-3 = 3(x^2-1) = 3(x-1)(x+1)$. Sur $[1,2]$, $x-1\geq0$ et $x+1>0$, donc $f'(x)\geq 0$ (nul seulement en $x=1$) : $f$ est strictement croissante sur $[1,2]$.
2. $f(1) = 1-3+1=-1<0$ et $f(2)=8-6+1=3>0$. $f$ est continue et strictement croissante sur $[1,2]$ : par le corollaire du TVI, l'équation $f(x)=0$ a une unique solution $\alpha$ dans $[1,2]$.
3. On teste : $f(1{,}5)=3{,}375-4{,}5+1=-0{,}125<0$ et $f(1{,}6)=4{,}096-4{,}8+1=0{,}296>0$. Donc $\alpha \in [1{,}5\,;\,1{,}6]$.
"""
            },
        ],
        "difficile": [
            {
                "enonce": r"""
Soit $f$ définie sur $\mathbb R$ par $f(x) = \dfrac{xe^x}{e^x-1}$ pour $x \neq 0$ et $f(0) = 1$.

1. Montrer, en posant $h=x$ et en utilisant le taux d'accroissement de l'exponentielle en 0, que $\displaystyle\lim_{x\to 0}\dfrac{e^x-1}{x}=1$.
2. En déduire que $f$ est continue en $0$.
3. Étudier la limite de $f$ en $+\infty$.
""",
                "correction": r"""
**1.** Le taux d'accroissement de $x\mapsto e^x$ en $0$ est $\dfrac{e^x-e^0}{x-0} = \dfrac{e^x-1}{x}$. Par définition du nombre dérivé, cette expression tend, quand $x\to0$, vers $\exp'(0) = e^0 = 1$.

**2.** Pour $x\neq0$, $f(x) = \dfrac{xe^x}{e^x-1} = e^x \times \dfrac{1}{\frac{e^x-1}{x}}$. Quand $x\to0$, $e^x\to1$ et $\dfrac{e^x-1}{x}\to1$ (question 1), donc $f(x) \to 1 \times \dfrac{1}{1} = 1 = f(0)$.
Donc $f$ est continue en $0$.

**3.** Pour $x\to+\infty$ : $f(x) = \dfrac{xe^x}{e^x-1} = \dfrac{x}{1-e^{-x}}$. Or $e^{-x}\to0$, donc le dénominateur tend vers $1$, et $x\to+\infty$ : par produit/quotient de limites, $f(x)\to+\infty$.
"""
            },
        ],
    },
}
