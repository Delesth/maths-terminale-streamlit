CHAPITRE = {
    "id": "derivation",
    "titre": "Dérivation, variations et convexité",
    "icone": "📐",
    "cours": [
        {
            "section": "Nombre dérivé et fonction dérivée",
            "contenu": r"""
Le nombre dérivé de $f$ en $a$ est $\displaystyle f'(a) = \lim_{h\to 0}\dfrac{f(a+h)-f(a)}{h}$ : c'est le coefficient directeur de la tangente à la courbe au point d'abscisse $a$.

**Formules usuelles** : $(x^n)' = nx^{n-1}$, $(e^x)'=e^x$, $(\ln x)' = \dfrac1x$, $(\sqrt x)' = \dfrac{1}{2\sqrt x}$.

**Opérations** : $(u+v)'=u'+v'$, $(uv)'=u'v+uv'$, $\left(\dfrac uv\right)' = \dfrac{u'v-uv'}{v^2}$, $(u\circ v)' = v' \times (u'\circ v)$ (dérivée de fonction composée, ex. $(e^{u})' = u'e^{u}$).
"""
        },
        {
            "section": "Sens de variation",
            "contenu": r"""
Si $f'(x) > 0$ sur un intervalle $I$, $f$ est strictement croissante sur $I$.
Si $f'(x) < 0$ sur $I$, $f$ est strictement décroissante sur $I$.
Si $f'(x)=0$ en un point où $f'$ change de signe, c'est un **extremum local**.
"""
        },
        {
            "section": "Convexité",
            "contenu": r"""
$f$ est **convexe** sur $I$ si $f''(x) \geq 0$ sur $I$ (la courbe est au-dessus de ses tangentes) ; **concave** si $f''(x)\leq0$.
Un point où $f''$ s'annule en changeant de signe est un **point d'inflexion**.
"""
        },
    ],
    "lien_data_science": r"""
**Pourquoi c'est essentiel en data science / actuariat :**

- La dérivée est **LA** notion centrale du machine learning : l'algorithme de **descente de gradient**, utilisé pour entraîner quasiment tous les modèles (régression, réseaux de neurones), consiste à avancer dans la direction opposée au gradient (la dérivée multidimensionnelle) d'une fonction de coût.
- La **convexité** d'une fonction de coût garantit qu'un minimum trouvé par descente de gradient est bien le minimum global — un critère central en optimisation pour choisir/valider un modèle.
- En actuariat, la dérivée seconde du prix d'une obligation par rapport au taux d'intérêt donne la **convexité obligataire**, une mesure de risque tout aussi importante que la duration (dérivée première).
- La dérivation de fonctions composées ($e^{u}$, $\ln(u)$) est utilisée constamment pour manipuler des vraisemblances (log-vraisemblance) en statistique et en estimation de paramètres.
""",
    "exercices": {
        "facile": [
            {
                "enonce": r"Calculer la dérivée de $f(x) = 3x^2 - 5x + 7$ et étudier son signe.",
                "correction": r"""
$f'(x) = 6x - 5$. $f'(x) = 0 \iff x = \dfrac56$.
$f'(x) < 0$ pour $x < \dfrac56$ (f décroissante) et $f'(x) > 0$ pour $x > \dfrac56$ (f croissante). $f$ admet donc un minimum en $x=\dfrac56$.
"""
            },
            {
                "enonce": r"Déterminer la dérivée de $g(x) = (2x+1)e^x$.",
                "correction": r"""
On pose $u(x)=2x+1$, $v(x)=e^x$, donc $u'(x)=2$, $v'(x)=e^x$.
$g'(x) = u'v+uv' = 2e^x + (2x+1)e^x = (2x+3)e^x$.
"""
            },
        ],
        "moyen": [
            {
                "enonce": r"""
Soit $f(x) = \dfrac{x^2+1}{x-1}$ définie sur $\mathbb R \setminus \{1\}$.

1. Calculer $f'(x)$.
2. Étudier le signe de $f'(x)$ et dresser le tableau de variations de $f$ sur $]1,+\infty[$.
""",
                "correction": r"""
1. $u(x)=x^2+1$, $v(x)=x-1$, $u'=2x$, $v'=1$.
$$f'(x) = \dfrac{2x(x-1) - (x^2+1)}{(x-1)^2} = \dfrac{2x^2-2x-x^2-1}{(x-1)^2} = \dfrac{x^2-2x-1}{(x-1)^2}.$$
2. Le dénominateur est toujours positif. Le numérateur $x^2-2x-1$ a pour racines $x = 1\pm\sqrt2$.
Sur $]1,+\infty[$, la racine pertinente est $1+\sqrt2 \approx 2{,}41$.
Pour $1<x<1+\sqrt2$ : $f'(x)<0$ ($f$ décroissante). Pour $x>1+\sqrt2$ : $f'(x)>0$ ($f$ croissante).
$f$ admet donc un minimum local en $x=1+\sqrt2$.
"""
            },
            {
                "enonce": r"""
Soit $f(x) = x^3 - 6x^2 + 9x$.

1. Étudier la convexité de $f$ sur $\mathbb R$ (on calculera $f''$).
2. Déterminer les coordonnées du point d'inflexion.
""",
                "correction": r"""
1. $f'(x) = 3x^2-12x+9$, puis $f''(x) = 6x-12 = 6(x-2)$.
$f''(x) < 0$ pour $x<2$ (f concave), $f''(x)>0$ pour $x>2$ (f convexe).
2. $f''$ change de signe en $x=2$ : c'est un point d'inflexion.
$f(2) = 8 - 24 + 18 = 2$. Le point d'inflexion est $(2\,;\,2)$.
"""
            },
        ],
        "difficile": [
            {
                "enonce": r"""
On modélise le coût marginal d'une entreprise par $C(x) = x^2 e^{-x}$ pour $x \geq 0$ ($x$ en milliers d'unités produites).

1. Calculer $C'(x)$ et l'écrire sous forme factorisée.
2. Étudier les variations de $C$ sur $[0,+\infty[$ et déterminer le maximum de $C$.
3. Interpréter ce résultat économiquement (que se passe-t-il pour de grandes quantités produites ?).
""",
                "correction": r"""
**1.** $C(x) = x^2 e^{-x}$. Avec $u=x^2$, $v=e^{-x}$ : $u'=2x$, $v' = -e^{-x}$.
$$C'(x) = 2xe^{-x} + x^2\times(-e^{-x}) = e^{-x}(2x - x^2) = x(2-x)e^{-x}.$$

**2.** Comme $e^{-x}>0$ toujours, le signe de $C'(x)$ est celui de $x(2-x)$.
Sur $[0,2]$ : $x\geq0$ et $2-x\geq0$, donc $C'(x)\geq0$ : $C$ croissante.
Sur $[2,+\infty[$ : $x\geq0$ et $2-x\leq0$, donc $C'(x)\leq0$ : $C$ décroissante.
Le maximum est donc atteint en $x=2$ : $C(2) = 4e^{-2} \approx 0{,}54$.

**3.** Le coût marginal augmente jusqu'à une production de 2000 unités, puis diminue et tend vers 0 quand $x\to+\infty$ (croissances comparées : $x^2e^{-x}\to0$). Cela traduit un modèle où le coût marginal finit par devenir négligeable pour de très grandes séries — typique d'effets d'échelle ou d'amortissement des coûts fixes.
"""
            },
        ],
    },
}
