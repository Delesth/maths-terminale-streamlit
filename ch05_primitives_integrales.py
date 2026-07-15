CHAPITRE = {
    "id": "primitives_integrales",
    "titre": "Primitives et calcul intégral",
    "icone": "∫",
    "cours": [
        {
            "section": "Primitives usuelles",
            "contenu": r"""
Une primitive de $f$ est une fonction $F$ telle que $F' = f$. Deux primitives d'une même fonction diffèrent d'une constante.

| $f(x)$ | Primitive $F(x)$ |
|---|---|
| $x^n$ ($n\neq-1$) | $\dfrac{x^{n+1}}{n+1}$ |
| $e^x$ | $e^x$ |
| $\dfrac1x$ ($x>0$) | $\ln x$ |
| $u'e^u$ | $e^u$ |
| $\dfrac{u'}{u}$ ($u>0$) | $\ln u$ |
"""
        },
        {
            "section": "Intégrale et aire",
            "contenu": r"""
Pour $f$ continue et positive sur $[a,b]$, $\displaystyle\int_a^b f(x)\,dx$ est l'aire sous la courbe entre $a$ et $b$.
Si $F$ est une primitive de $f$ : $\displaystyle\int_a^b f(x)\,dx = F(b)-F(a)$.

**Linéarité** : $\int_a^b (f+g) = \int_a^b f + \int_a^b g$, $\int_a^b \lambda f = \lambda \int_a^b f$.
**Relation de Chasles** : $\int_a^b f + \int_b^c f = \int_a^c f$.
**Valeur moyenne** de $f$ sur $[a,b]$ : $\mu = \dfrac{1}{b-a}\displaystyle\int_a^b f(x)\,dx$.
"""
        },
        {
            "section": "Intégration par parties",
            "contenu": r"""
$$\int_a^b u'(x)v(x)\,dx = \big[u(x)v(x)\big]_a^b - \int_a^b u(x)v'(x)\,dx$$
Utile lorsqu'on doit intégrer un produit (typiquement $x e^x$, $x\ln x$).
"""
        },
    ],
    "lien_data_science": r"""
**Pourquoi c'est essentiel en data science / actuariat :**

- La **valeur moyenne d'une fonction** est l'équivalent continu de la moyenne d'une série de données : c'est le lien direct entre calcul intégral et statistiques descriptives.
- En probabilités, la **densité de probabilité** d'une variable aléatoire continue (loi normale, exponentielle) s'intègre pour donner des probabilités : $P(a\le X\le b) = \int_a^b f(x)dx$ — indispensable pour modéliser des durées de vie, des montants de sinistres, etc. en actuariat.
- L'**aire sous la courbe** (AUC) est une métrique fondamentale d'évaluation des modèles de classification en machine learning (AUC-ROC).
- L'actualisation continue de flux financiers (rentes, engagements d'assurance) se calcule via une intégrale de flux actualisés $\int_0^T f(t)e^{-rt}dt$.
""",
    "exercices": {
        "facile": [
            {
                "enonce": r"Calculer une primitive de $f(x) = 3x^2 - 4x + 5$ sur $\mathbb R$.",
                "correction": r"""
$F(x) = 3\times\dfrac{x^3}{3} - 4\times\dfrac{x^2}{2} + 5x + C = x^3 - 2x^2+5x + C$ (à une constante près).
"""
            },
            {
                "enonce": r"Calculer $\displaystyle\int_0^1 e^x \, dx$.",
                "correction": r"""
Une primitive de $e^x$ est $e^x$. Donc $\displaystyle\int_0^1 e^x\,dx = \big[e^x\big]_0^1 = e^1 - e^0 = e - 1 \approx 1{,}718$.
"""
            },
        ],
        "moyen": [
            {
                "enonce": r"Calculer $\displaystyle\int_1^2 \dfrac{2x}{x^2+1}\,dx$.",
                "correction": r"""
On reconnaît la forme $\dfrac{u'}{u}$ avec $u(x)=x^2+1$, $u'(x)=2x$. Une primitive est $\ln(u(x)) = \ln(x^2+1)$.
$$\int_1^2 \dfrac{2x}{x^2+1}\,dx = \big[\ln(x^2+1)\big]_1^2 = \ln(5) - \ln(2) = \ln\left(\dfrac52\right) \approx 0{,}916.$$
"""
            },
            {
                "enonce": r"""
Une entreprise a un flux de trésorerie modélisé par $f(t) = 1000e^{-0{,}1t}$ (en euros par an) sur $[0,5]$ (t en années).

1. Calculer le flux total accumulé sur les 5 premières années, c'est-à-dire $\displaystyle\int_0^5 f(t)\,dt$.
2. Calculer la valeur moyenne du flux sur cette période.
""",
                "correction": r"""
**1.** Une primitive de $e^{-0{,}1t}$ est $\dfrac{e^{-0{,}1t}}{-0{,}1} = -10e^{-0{,}1t}$.
$$\int_0^5 1000e^{-0{,}1t}\,dt = 1000\times\big[-10e^{-0{,}1t}\big]_0^5 = -10000\left(e^{-0{,}5}-1\right) = 10000\left(1-e^{-0{,}5}\right).$$
Numériquement, $e^{-0{,}5}\approx0{,}6065$, donc l'intégrale vaut environ $10000\times0{,}3935 \approx 3935$ €.

**2.** Valeur moyenne $= \dfrac{1}{5-0}\times 3935 \approx 787$ € par an.
"""
            },
        ],
        "difficile": [
            {
                "enonce": r"""
Calculer $\displaystyle I = \int_1^e x\ln(x)\,dx$ à l'aide d'une intégration par parties.
""",
                "correction": r"""
On pose $u(x) = \ln x$ et $v'(x) = x$, donc $u'(x) = \dfrac1x$ et $v(x) = \dfrac{x^2}{2}$.

$$I = \Big[\ln(x)\times\dfrac{x^2}{2}\Big]_1^e - \int_1^e \dfrac1x\times\dfrac{x^2}{2}\,dx = \Big[\dfrac{x^2\ln x}{2}\Big]_1^e - \int_1^e \dfrac{x}{2}\,dx$$

Le premier terme : en $x=e$, $\dfrac{e^2\times 1}{2} = \dfrac{e^2}{2}$ ; en $x=1$, $\dfrac{1\times0}{2}=0$. Donc ce crochet vaut $\dfrac{e^2}{2}$.

Le second terme : $\displaystyle\int_1^e \dfrac x2\,dx = \Big[\dfrac{x^2}{4}\Big]_1^e = \dfrac{e^2}{4}-\dfrac14$.

Donc $I = \dfrac{e^2}{2} - \left(\dfrac{e^2}{4}-\dfrac14\right) = \dfrac{e^2}{4} + \dfrac14 = \dfrac{e^2+1}{4} \approx 2{,}097$.
"""
            },
        ],
    },
}
