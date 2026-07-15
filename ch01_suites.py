CHAPITRE = {
    "id": "suites",
    "titre": "Suites numériques",
    "icone": "🔢",
    "cours": [
        {
            "section": "Suites arithmétiques et géométriques",
            "contenu": r"""
**Suite arithmétique** de raison $r$ : $u_{n+1} = u_n + r$, donc $u_n = u_0 + nr$.
Somme des $n+1$ premiers termes : $\displaystyle \sum_{k=0}^{n} u_k = (n+1)\dfrac{u_0+u_n}{2}$.

**Suite géométrique** de raison $q$ : $u_{n+1} = q \cdot u_n$, donc $u_n = u_0 \cdot q^n$.
Somme géométrique : $\displaystyle \sum_{k=0}^{n} u_0 q^k = u_0 \dfrac{1-q^{n+1}}{1-q}$ si $q \neq 1$.
"""
        },
        {
            "section": "Raisonnement par récurrence",
            "contenu": r"""
Pour démontrer qu'une propriété $P(n)$ est vraie pour tout $n \geq n_0$ :

1. **Initialisation** : on montre que $P(n_0)$ est vraie.
2. **Hérédité** : on suppose $P(n)$ vraie pour un rang $n \geq n_0$ (hypothèse de récurrence) et on montre que $P(n+1)$ est vraie.
3. **Conclusion** : $P(n)$ est vraie pour tout $n \geq n_0$.
"""
        },
        {
            "section": "Limites de suites",
            "contenu": r"""
- Une suite $(u_n)$ **converge** vers $\ell$ si $u_n$ se rapproche de $\ell$ quand $n \to +\infty$.
- Une suite **diverge** si elle tend vers $+\infty$, $-\infty$, ou n'a pas de limite.
- Si $(u_n)$ est croissante et **majorée**, elle converge (théorème de convergence monotone).
- **Théorème des gendarmes** : si $v_n \leq u_n \leq w_n$ et $v_n, w_n \to \ell$, alors $u_n \to \ell$.
- Pour $q$ géométrique : si $-1 < q < 1$, $q^n \to 0$ ; si $q>1$, $q^n \to +\infty$.
"""
        },
    ],
    "lien_data_science": r"""
**Pourquoi c'est essentiel en data science / actuariat :**

- Les **suites géométriques** sont le cœur des calculs d'**intérêts composés**, de **capitalisation/actualisation** (indispensable en actuariat pour évaluer des flux futurs) et des modèles de **croissance exponentielle** (populations, épidémies, viralité).
- Le **raisonnement par récurrence** structure la pensée algorithmique : c'est la base théorique des algorithmes **itératifs** et de la preuve de correction des boucles en programmation (invariants de boucle).
- Les suites définies par $u_{n+1} = f(u_n)$ sont le principe des méthodes **itératives d'optimisation** (descente de gradient, méthode de Newton) utilisées pour entraîner des modèles de machine learning.
- Les suites récurrentes linéaires sont à la base des modèles de **séries temporelles** (AR, ARMA) utilisés en prévision (ventes, risques financiers).
""",
    "exercices": {
        "facile": [
            {
                "enonce": r"""
On considère la suite arithmétique $(u_n)$ définie par $u_0 = 5$ et de raison $r = 3$.

1. Calculer $u_1$, $u_2$ et $u_5$.
2. Exprimer $u_n$ en fonction de $n$.
3. Calculer $S = u_0 + u_1 + \dots + u_{10}$.
""",
                "correction": r"""
1. $u_1 = u_0 + r = 8$, $u_2 = 11$, $u_5 = u_0 + 5r = 5 + 15 = 20$.
2. $u_n = u_0 + nr = 5 + 3n$.
3. $S = 11 \times \dfrac{u_0+u_{10}}{2} = 11 \times \dfrac{5 + 35}{2} = 11 \times 20 = 220$.
"""
            },
            {
                "enonce": r"""
Soit $(v_n)$ géométrique de premier terme $v_0 = 2$ et de raison $q = \dfrac12$.

1. Calculer $v_1, v_2, v_3$.
2. Donner l'expression de $v_n$.
3. Que vaut $\displaystyle\lim_{n \to +\infty} v_n$ ? Justifier.
""",
                "correction": r"""
1. $v_1 = 1$, $v_2 = 0{,}5$, $v_3 = 0{,}25$.
2. $v_n = v_0 q^n = 2 \times (0{,}5)^n$.
3. Comme $-1 < 0{,}5 < 1$, on a $q^n \to 0$, donc $v_n \to 0$.
"""
            },
        ],
        "moyen": [
            {
                "enonce": r"""
Soit $(u_n)$ définie par $u_0 = 1$ et $u_{n+1} = \dfrac{1}{2}u_n + 3$.

1. Calculer $u_1$ et $u_2$.
2. On pose $v_n = u_n - 6$. Montrer que $(v_n)$ est géométrique et préciser sa raison.
3. En déduire l'expression de $u_n$ en fonction de $n$, puis sa limite.
""",
                "correction": r"""
1. $u_1 = 0{,}5 \times 1 + 3 = 3{,}5$ ; $u_2 = 0{,}5\times 3{,}5+3 = 4{,}75$.
2. $v_{n+1} = u_{n+1}-6 = \dfrac12 u_n + 3 - 6 = \dfrac12 u_n - 3 = \dfrac12(u_n-6) = \dfrac12 v_n$.
Donc $(v_n)$ est géométrique de raison $\dfrac12$, de premier terme $v_0 = u_0-6 = -5$.
3. $v_n = -5\times(0{,}5)^n$, donc $u_n = 6 - 5\times(0{,}5)^n$.
Comme $(0{,}5)^n \to 0$, on a $u_n \to 6$.
"""
            },
            {
                "enonce": r"""
Démontrer par récurrence que pour tout entier $n \geq 1$ :
$$1 + 2 + \dots + n = \dfrac{n(n+1)}{2}.$$
""",
                "correction": r"""
**Initialisation** : pour $n=1$, la somme vaut $1$ et $\dfrac{1\times 2}{2}=1$. La propriété est vraie au rang 1.

**Hérédité** : supposons que $1+2+\dots+n = \dfrac{n(n+1)}{2}$ pour un entier $n\geq 1$ (hypothèse de récurrence).
Alors :
$$1+2+\dots+n+(n+1) = \dfrac{n(n+1)}{2} + (n+1) = (n+1)\left(\dfrac{n}{2}+1\right) = (n+1)\times\dfrac{n+2}{2} = \dfrac{(n+1)(n+2)}{2}.$$
C'est bien la formule au rang $n+1$.

**Conclusion** : par le principe de récurrence, la propriété est vraie pour tout $n \geq 1$.
"""
            },
        ],
        "difficile": [
            {
                "enonce": r"""
On définit la suite $(u_n)$ par $u_0 = 0$ et $u_{n+1} = \sqrt{2 + u_n}$.

1. Montrer par récurrence que pour tout $n$, $0 \leq u_n \leq 2$.
2. Montrer que $(u_n)$ est croissante.
3. En déduire que $(u_n)$ converge, puis déterminer sa limite $\ell$ (on résoudra $\ell = \sqrt{2+\ell}$ avec $\ell \geq 0$).
""",
                "correction": r"""
**1. Encadrement par récurrence.**
Initialisation : $u_0 = 0 \in [0,2]$. ✔
Hérédité : supposons $0 \leq u_n \leq 2$. Alors $2 \leq 2+u_n \leq 4$, donc $\sqrt2 \leq u_{n+1} \leq 2$, en particulier $0 \leq u_{n+1}\leq 2$. La propriété est héréditaire, donc vraie pour tout $n$.

**2. Croissance.**
$u_{n+1}-u_n = \sqrt{2+u_n} - u_n$. Étudions le signe : comme $0\le u_n \le 2$, on a $u_n^2 \le 2u_n \le 2+u_n$ (car $u_n\le2$ donne $u_n^2\le 2u_n$), donc $u_n \le \sqrt{2+u_n}=u_{n+1}$ (les deux membres étant positifs, l'inégalité des carrés se conserve par racine carrée). Donc $(u_n)$ est croissante.

**3. Convergence et limite.**
$(u_n)$ est croissante et majorée par 2, donc elle converge vers une limite $\ell \in [0,2]$.
Par continuité de $x\mapsto\sqrt{2+x}$, en passant à la limite dans $u_{n+1}=\sqrt{2+u_n}$ : $\ell = \sqrt{2+\ell}$, soit $\ell^2 = 2+\ell$ avec $\ell\ge0$, donc $\ell^2-\ell-2=0$, $(\ell-2)(\ell+1)=0$. Comme $\ell \geq 0$, on obtient $\ell = 2$.
"""
            },
        ],
    },
}
