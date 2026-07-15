CHAPITRE = {
    "id": "lois_probabilites",
    "titre": "Lois de probabilité : binomiale, grands nombres, loi normale",
    "icone": "🔔",
    "cours": [
        {
            "section": "Loi binomiale",
            "contenu": r"""
Si $X$ compte le nombre de succès dans $n$ répétitions indépendantes d'une épreuve de Bernoulli de paramètre $p$ (probabilité de succès), alors $X \sim \mathcal B(n,p)$ et
$$P(X=k) = \binom nk p^k(1-p)^{n-k}, \qquad E(X) = np, \qquad V(X) = np(1-p).$$
"""
        },
        {
            "section": "Loi des grands nombres et échantillonnage",
            "contenu": r"""
Si $(X_n)$ sont des variables aléatoires indépendantes et de même loi, la moyenne empirique $\overline{X_n} = \dfrac{X_1+\dots+X_n}{n}$ converge (en probabilité) vers l'espérance théorique $E(X)$ quand $n\to+\infty$ : c'est la **loi des grands nombres**, qui justifie que "plus on a de données, plus la moyenne observée est fiable".
"""
        },
        {
            "section": "Loi normale (loi de Gauss)",
            "contenu": r"""
La loi normale $\mathcal N(\mu,\sigma^2)$ de densité $f(x) = \dfrac{1}{\sigma\sqrt{2\pi}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ modélise de nombreux phénomènes naturels et statistiques (théorème central limite).
Règle empirique : environ 68 % des valeurs sont dans $[\mu-\sigma,\mu+\sigma]$, 95 % dans $[\mu-2\sigma,\mu+2\sigma]$, 99,7 % dans $[\mu-3\sigma,\mu+3\sigma]$.

**Théorème central limite (TCL)** : la moyenne d'un grand nombre de variables indépendantes de même loi (quelle qu'elle soit, avec variance finie) se rapproche d'une loi normale.
"""
        },
    ],
    "lien_data_science": r"""
**Pourquoi c'est essentiel en data science / actuariat :**

- La **loi binomiale** modélise directement les événements de type succès/échec : taux de clics, taux de conversion, taux de défaut de crédit — des quantités omniprésentes en A/B testing et en scoring de risque.
- Le **théorème central limite** justifie l'utilisation de la loi normale comme approximation dans d'innombrables tests statistiques (test de Student, intervalles de confiance) et dans la construction d'intervalles de confiance sur des estimateurs en machine learning.
- La **loi des grands nombres** est le principe fondateur de la **mutualisation des risques** en assurance : plus le portefeuille d'assurés est grand, plus le sinistre moyen par assuré converge vers sa valeur théorique, ce qui permet de fixer des primes stables.
- La loi normale est également au cœur du calcul de la **Value at Risk (VaR)** en finance/actuariat, et des tests d'hypothèses utilisés pour valider un modèle prédictif.
""",
    "exercices": {
        "facile": [
            {
                "enonce": r"""
Une pièce truquée tombe sur pile avec une probabilité $p=0{,}3$. On la lance 5 fois de façon indépendante. Soit $X$ le nombre de "pile" obtenus.

1. Justifier que $X$ suit une loi binomiale et préciser ses paramètres.
2. Calculer $P(X=2)$.
3. Donner $E(X)$.
""",
                "correction": r"""
1. On répète 5 fois de façon indépendante une épreuve à deux issues (pile/face) avec la même probabilité de succès $p=0{,}3$ : $X\sim\mathcal B(5\,;\,0{,}3)$.
2. $P(X=2) = \binom52 (0{,}3)^2(0{,}7)^3 = 10\times0{,}09\times0{,}343 = 0{,}3087$.
3. $E(X) = np = 5\times0{,}3 = 1{,}5$.
"""
            },
            {
                "enonce": r"""
Soit $X \sim \mathcal N(100, 15^2)$ (par exemple un score de QI). En utilisant la règle empirique, donner un intervalle contenant environ 95 % des valeurs.
""",
                "correction": r"""
95 % des valeurs sont dans $[\mu-2\sigma,\mu+2\sigma] = [100-30,\ 100+30] = [70,130]$.
"""
            },
        ],
        "moyen": [
            {
                "enonce": r"""
Une compagnie d'assurance vend des contrats indépendants ; pour chaque contrat, la probabilité de sinistre dans l'année est $p=0{,}04$. Elle possède un portefeuille de $n=200$ contrats. Soit $X$ le nombre de sinistres dans l'année.

1. Donner la loi de $X$, son espérance et son écart-type.
2. En admettant que $X$ peut être approchée par une loi normale de même espérance et de même écart-type (approximation valable ici car $n$ est grand), donner un intervalle contenant environ 95 % des valeurs probables de $X$.
3. La compagnie provisionne pour 12 sinistres. Ce montant vous semble-t-il suffisant au regard de la question précédente ?
""",
                "correction": r"""
**1.** $X\sim\mathcal B(200\,;\,0{,}04)$. $E(X)=np=200\times0{,}04=8$. $V(X)=np(1-p)=200\times0{,}04\times0{,}96=7{,}68$, donc $\sigma=\sqrt{7{,}68}\approx2{,}77$.

**2.** Intervalle à 95 % $\approx [\mu-2\sigma,\mu+2\sigma] = [8-5{,}54,\ 8+5{,}54] = [2{,}46\,;\,13{,}54]$, soit en arrondissant aux entiers, environ $[3,13]$ sinistres.

**3.** Provisionner pour 12 sinistres reste dans l'intervalle à 95 % (qui monte jusqu'à environ 13,5), donc c'est globalement raisonnable, mais la marge est faible : il existe encore une probabilité non négligeable (au-delà de 2,5 %) que le nombre de sinistres dépasse 12. En pratique, un actuaire ajouterait une marge de prudence supplémentaire (provision pour risque de dérive du portefeuille).
"""
            },
        ],
        "difficile": [
            {
                "enonce": r"""
Un modèle de scoring prédit qu'un client a une probabilité $p=0{,}1$ de faire défaut sur son crédit. La banque accorde $n=150$ crédits indépendants de ce type.
Soit $X$ le nombre de défauts.

1. Donner $E(X)$ et $\sigma(X)$.
2. En approchant $X$ par une loi normale $\mathcal N(E(X),\sigma(X)^2)$, estimer la probabilité que $X$ dépasse 20 (on utilisera le fait que pour $\mathcal N(\mu,\sigma^2)$, $P(X > \mu + k\sigma)$ vaut environ 16 % pour $k=1$, 2,5 % pour $k=2$, 0,15 % pour $k=3$).
3. La banque a un "coussin de fonds propres" dimensionné pour absorber jusqu'à 18 défauts. Discuter du niveau de risque résiduel, et pourquoi ce type de calcul (calibré sur un seuil de type $\mu+k\sigma$) rappelle la logique du calcul réglementaire de capital en assurance (Solvabilité II) ou en finance (VaR).
""",
                "correction": r"""
**1.** $E(X)=np=150\times0{,}1=15$. $V(X)=np(1-p)=150\times0{,}1\times0{,}9=13{,}5$, donc $\sigma(X)=\sqrt{13{,}5}\approx3{,}67$.

**2.** On veut $P(X>20)$. On calcule $k$ tel que $20 = \mu+k\sigma$ : $k = \dfrac{20-15}{3{,}67}\approx1{,}36$.
Ce $k$ est entre 1 et 2 ; en interpolant grossièrement entre 16 % ($k=1$) et 2,5 % ($k=2$), on estime $P(X>20)$ à environ 8-10 % (une estimation plus précise nécessiterait la table de la loi normale centrée réduite, mais l'ordre de grandeur est clair : le risque n'est pas négligeable).

**3.** Le seuil de 18 défauts correspond à $k = \dfrac{18-15}{3{,}67}\approx0{,}82$, donc à un niveau de couverture assez faible (bien en dessous du seuil à 95 % qui correspondrait à $k\approx2$). Le risque résiduel que les défauts dépassent 18 est donc significatif (de l'ordre de 20 %). Ce raisonnement — fixer un capital de sécurité comme $\mu + k\sigma$ pour un niveau de confiance donné — est exactement le principe du calcul de la **Value at Risk (VaR)** en finance et du **Solvency Capital Requirement (SCR)** en assurance (Solvabilité II), où l'on dimensionne les fonds propres pour résister à un choc avec une probabilité de ruine fixée (souvent 99,5 % sur un an).
"""
            },
        ],
    },
}
