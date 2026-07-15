CHAPITRE = {
    "id": "exponentielle_logarithme",
    "titre": "Fonctions exponentielle et logarithme",
    "icone": "📉",
    "cours": [
        {
            "section": "Fonction exponentielle",
            "contenu": r"""
La fonction $\exp$ est l'unique fonction dérivable sur $\mathbb R$ telle que $\exp' = \exp$ et $\exp(0)=1$.
Propriétés : $e^{a+b}=e^a e^b$, $e^{-a} = \dfrac{1}{e^a}$, $e^0=1$, $\exp$ strictement croissante et positive sur $\mathbb R$.
"""
        },
        {
            "section": "Fonction logarithme népérien",
            "contenu": r"""
$\ln$ est la fonction réciproque de $\exp$ sur $]0,+\infty[$ : $\ln(e^x)=x$ et $e^{\ln x}=x$ pour $x>0$.
Propriétés : $\ln(ab) = \ln a + \ln b$, $\ln\left(\dfrac ab\right) = \ln a - \ln b$, $\ln(a^n) = n\ln a$, $(\ln x)' = \dfrac1x$.
$\ln 1 = 0$, $\ln e = 1$. $\displaystyle\lim_{x\to0^+}\ln x = -\infty$, $\displaystyle\lim_{x\to+\infty}\ln x = +\infty$.
"""
        },
        {
            "section": "Équations et croissance/décroissance exponentielle",
            "contenu": r"""
Pour résoudre $e^{u(x)} = k$ ($k>0$) : équivaut à $u(x) = \ln k$.
Modèle de croissance : $y(t) = y_0 e^{kt}$ ($k>0$ croissance, $k<0$ décroissance — ex. décroissance radioactive, refroidissement).
"""
        },
    ],
    "lien_data_science": r"""
**Pourquoi c'est essentiel en data science / actuariat :**

- La fonction **sigmoïde** $\sigma(x) = \dfrac{1}{1+e^{-x}}$, omniprésente en régression logistique et dans les réseaux de neurones, est construite directement sur l'exponentielle.
- Le **logarithme** est central dans la fonction de coût des modèles de classification (**log-loss / entropie croisée**) et dans la maximisation de la **log-vraisemblance**, technique standard d'estimation de paramètres en statistique.
- En actuariat, les modèles de **mortalité** (loi de Gompertz-Makeham) et d'**actualisation continue** ($V_0 = V_t e^{-rt}$) reposent entièrement sur l'exponentielle.
- Le passage $\ln(ab)=\ln a+\ln b$ explique pourquoi on **linéarise** des données en prenant leur logarithme (transformation log), une technique très courante pour stabiliser la variance ou traiter des données à distribution asymétrique.
""",
    "exercices": {
        "facile": [
            {
                "enonce": r"Résoudre dans $\mathbb R$ l'équation $e^{2x-1} = e^3$.",
                "correction": r"""
Par injectivité de l'exponentielle : $2x-1 = 3 \iff x=2$. Solution : $S=\{2\}$.
"""
            },
            {
                "enonce": r"Résoudre dans $]0,+\infty[$ l'équation $\ln(x) + \ln(3) = \ln(12)$.",
                "correction": r"""
$\ln(x)+\ln(3) = \ln(3x)$ (pour $x>0$), donc $\ln(3x)=\ln(12) \iff 3x=12 \iff x=4$. Solution : $S=\{4\}$ (bien dans $]0,+\infty[$).
"""
            },
        ],
        "moyen": [
            {
                "enonce": r"""
Une substance radioactive se désintègre selon $N(t) = N_0 e^{-\lambda t}$ avec $\lambda = 0{,}05$ (t en années).

1. Au bout de combien d'années la quantité initiale est-elle divisée par 2 (demi-vie) ? Donner la valeur exacte puis une valeur approchée.
2. Calculer le temps au bout duquel il ne reste que 10 % de la quantité initiale.
""",
                "correction": r"""
**1.** On cherche $t$ tel que $N(t) = \dfrac{N_0}{2}$, soit $e^{-0{,}05t} = 0{,}5$.
En passant au log : $-0{,}05t = \ln(0{,}5)$, donc $t = \dfrac{\ln(0{,}5)}{-0{,}05} = \dfrac{\ln 2}{0{,}05} \approx 13{,}86$ ans.

**2.** $e^{-0{,}05t}=0{,}1 \iff -0{,}05t = \ln(0{,}1) \iff t = \dfrac{-\ln(0{,}1)}{0{,}05} = \dfrac{\ln(10)}{0{,}05}\approx 46{,}05$ ans.
"""
            },
            {
                "enonce": r"""
Soit $f(x) = \ln(x^2+1)$ définie sur $\mathbb R$.

1. Calculer $f'(x)$.
2. Étudier les variations de $f$ et montrer que $f$ admet un minimum, que l'on précisera.
""",
                "correction": r"""
1. $f'(x) = \dfrac{(x^2+1)'}{x^2+1} = \dfrac{2x}{x^2+1}$.
2. Le dénominateur est toujours strictement positif, donc $f'(x)$ a le signe de $2x$ : $f'(x)<0$ sur $]-\infty,0[$, $f'(x)>0$ sur $]0,+\infty[$.
$f$ est donc décroissante puis croissante, avec un minimum en $x=0$ : $f(0) = \ln(1) = 0$.
"""
            },
        ],
        "difficile": [
            {
                "enonce": r"""
On modélise le capital d'un contrat d'assurance-vie par $C(t) = C_0 e^{rt}$ avec $C_0 = 10\,000$ € et un taux continu $r$ inconnu.
On sait qu'au bout de 8 ans, le capital atteint $12\,500$ €.

1. Déterminer la valeur exacte de $r$ (sous forme d'un logarithme), puis une valeur approchée à $10^{-4}$ près.
2. Déterminer, en résolvant une équation avec $\ln$, au bout de combien d'années le capital initial aura doublé.
3. Comparer avec la règle empirique dite "règle de 70" utilisée en finance : durée de doublement $\approx \dfrac{70}{100r}$ (r en %). Commenter la pertinence de cette approximation ici.
""",
                "correction": r"""
**1.** $C(8) = C_0 e^{8r} = 12\,500$, donc $e^{8r} = \dfrac{12\,500}{10\,000} = 1{,}25$.
Donc $8r = \ln(1{,}25)$, soit $r = \dfrac{\ln(1{,}25)}{8}$.
Numériquement, $\ln(1{,}25)\approx 0{,}22314$, donc $r \approx 0{,}0279$ (soit environ 2,79 %).

**2.** On cherche $t$ tel que $C(t) = 2C_0$, soit $e^{rt}=2$, donc $t = \dfrac{\ln 2}{r} = \dfrac{8\ln 2}{\ln(1{,}25)}$.
Numériquement, $t \approx \dfrac{8\times0{,}6931}{0{,}22314} \approx 24{,}85$ ans.

**3.** La règle de 70 donne $t \approx \dfrac{70}{100\times 0{,}0279} = \dfrac{70}{2{,}79}\approx 25{,}1$ ans.
On retrouve une valeur très proche (24,85 contre 25,1 ans) : la règle de 70 est une bonne approximation pour des taux faibles, car elle repose sur le développement limité $\ln(1+x)\approx x$ valable pour $x$ proche de 0. C'est un outil rapide très utilisé en finance pour estimer des durées de doublement sans calculatrice.
"""
            },
        ],
    },
}
