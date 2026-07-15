CHAPITRE = {
    "id": "probabilites_conditionnelles",
    "titre": "Probabilités conditionnelles et indépendance",
    "icone": "🎲",
    "cours": [
        {
            "section": "Probabilité conditionnelle",
            "contenu": r"""
Pour $A$ et $B$ deux événements avec $P(A)>0$ :
$$P_A(B) = \dfrac{P(A\cap B)}{P(A)}$$
C'est la probabilité que $B$ se réalise **sachant que** $A$ est déjà réalisé.

**Formule des probabilités totales** : si $A_1,\dots,A_n$ forment une partition de l'univers (événements disjoints dont l'union est l'univers), alors pour tout événement $B$ :
$$P(B) = \sum_{i=1}^n P(A_i)\times P_{A_i}(B)$$
"""
        },
        {
            "section": "Indépendance",
            "contenu": r"""
$A$ et $B$ sont **indépendants** si $P(A\cap B) = P(A)\times P(B)$, ce qui équivaut à $P_A(B) = P(B)$ : la réalisation de $A$ ne change rien à la probabilité de $B$.
"""
        },
        {
            "section": "Arbres pondérés et formule de Bayes",
            "contenu": r"""
Un arbre pondéré représente les probabilités conditionnelles successives ; le produit des probabilités le long d'une branche donne la probabilité de l'intersection des événements associés.

**Formule de Bayes** : $$P_B(A) = \dfrac{P(A)\times P_A(B)}{P(B)}$$
Elle permet d'« inverser » le conditionnement : passer de $P_A(B)$ (connu) à $P_B(A)$ (recherché).
"""
        },
    ],
    "lien_data_science": r"""
**Pourquoi c'est essentiel en data science / actuariat :**

- La **formule de Bayes** est le fondement des **classifieurs bayésiens naïfs**, très utilisés en data science (filtres anti-spam, classification de texte), et de l'**inférence bayésienne** moderne (mise à jour de croyances à partir de données).
- En actuariat, la **tarification** repose largement sur les probabilités conditionnelles : probabilité de sinistre sachant l'âge, le profil de risque, l'historique du client (segmentation tarifaire).
- La **formule des probabilités totales** est utilisée pour décomposer un risque global en sous-populations (ex : taux de mortalité global = somme pondérée des taux par tranche d'âge).
- L'**indépendance** conditionnelle entre variables est une hypothèse clé de nombreux modèles (Naive Bayes, chaînes de Markov, modèles graphiques probabilistes).
""",
    "exercices": {
        "facile": [
            {
                "enonce": r"""
Dans une population, 60 % des personnes sont vaccinées. Parmi les vaccinées, 5 % tombent malades ; parmi les non-vaccinées, 20 % tombent malades.
On note $V$ l'événement "être vacciné" et $M$ "tomber malade".

1. Donner $P(V)$, $P_V(M)$ et $P_{\bar V}(M)$.
2. Calculer $P(V\cap M)$.
""",
                "correction": r"""
1. $P(V) = 0{,}6$, $P_V(M) = 0{,}05$, $P_{\bar V}(M) = 0{,}20$.
2. $P(V\cap M) = P(V)\times P_V(M) = 0{,}6\times0{,}05 = 0{,}03$.
"""
            },
            {
                "enonce": r"""
On lance deux dés équilibrés. On note $A$ = "le premier dé donne un 6" et $B$ = "la somme des deux dés vaut 7".
Montrer que $A$ et $B$ ne sont pas indépendants... ou le sont-ils ? Justifier par le calcul.
""",
                "correction": r"""
$P(A) = \dfrac16$. Pour $B$ (somme = 7), il y a 6 issues favorables sur 36 : $(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)$, donc $P(B)=\dfrac{6}{36}=\dfrac16$.
$A\cap B$ correspond à "premier dé = 6 ET somme = 7", soit uniquement $(6,1)$ : $P(A\cap B) = \dfrac1{36}$.
Or $P(A)\times P(B) = \dfrac16\times\dfrac16=\dfrac1{36} = P(A\cap B)$.
Donc $A$ et $B$ **sont indépendants** (résultat qui peut surprendre intuitivement, d'où l'intérêt de toujours vérifier par le calcul).
"""
            },
        ],
        "moyen": [
            {
                "enonce": r"""
Avec les données de l'exercice précédent sur la vaccination ($P(V)=0{,}6$, $P_V(M)=0{,}05$, $P_{\bar V}(M)=0{,}20$) :

1. Calculer $P(M)$ à l'aide de la formule des probabilités totales.
2. Une personne est malade. Calculer la probabilité qu'elle soit vaccinée (formule de Bayes).
""",
                "correction": r"""
**1.** $V$ et $\bar V$ forment une partition de l'univers.
$$P(M) = P(V)P_V(M) + P(\bar V)P_{\bar V}(M) = 0{,}6\times0{,}05 + 0{,}4\times0{,}20 = 0{,}03+0{,}08 = 0{,}11.$$

**2.** Par la formule de Bayes :
$$P_M(V) = \dfrac{P(V\cap M)}{P(M)} = \dfrac{0{,}03}{0{,}11} \approx 0{,}273.$$
Il n'y a donc qu'environ 27,3 % de chances que la personne malade soit vaccinée (le vaccin, même imparfait, réduit fortement le risque).
"""
            },
            {
                "enonce": r"""
Un test de dépistage d'une maladie rare (1 % de la population) a une sensibilité de 95 % (probabilité d'être positif sachant qu'on est malade) et une spécificité de 90 % (probabilité d'être négatif sachant qu'on n'est pas malade).

1. Calculer la probabilité qu'une personne testée positive soit réellement malade.
2. Commenter ce résultat.
""",
                "correction": r"""
Notons $D$ = "être malade", $T$ = "test positif". On a $P(D)=0{,}01$, $P_D(T)=0{,}95$, $P_{\bar D}(T) = 1-0{,}90=0{,}10$.

**1.** Probabilités totales : $P(T) = P(D)P_D(T)+P(\bar D)P_{\bar D}(T) = 0{,}01\times0{,}95+0{,}99\times0{,}10 = 0{,}0095+0{,}099=0{,}1085$.

Bayes : $$P_T(D) = \dfrac{P(D)P_D(T)}{P(T)} = \dfrac{0{,}0095}{0{,}1085}\approx0{,}0876.$$

**2.** Même avec un test à 95 % de sensibilité, seulement environ 8,8 % des personnes testées positives sont réellement malades, car la maladie est rare : les (nombreux) faux positifs parmi la population saine dominent. C'est un résultat classique et contre-intuitif, essentiel en dépistage médical comme en détection de fraude.
"""
            },
        ],
        "difficile": [
            {
                "enonce": r"""
Une compagnie d'assurance classe ses assurés en trois profils de risque : Bas (50 % des assurés, probabilité de sinistre annuel 2 %), Moyen (35 %, probabilité 6 %), Haut (15 %, probabilité 15 %).

1. Calculer la probabilité qu'un assuré pris au hasard ait un sinistre dans l'année.
2. Un assuré a eu un sinistre. Calculer la probabilité qu'il soit du profil "Haut risque".
3. La compagnie envisage d'augmenter la prime des profils "Haut risque" détectés après un premier sinistre. Discuter, à partir du résultat de la question 2, si cette stratégie cible correctement la bonne population.
""",
                "correction": r"""
Notons $B, M, H$ les profils et $S$ = "sinistre dans l'année".
$P(B)=0{,}5$, $P(M)=0{,}35$, $P(H)=0{,}15$ ; $P_B(S)=0{,}02$, $P_M(S)=0{,}06$, $P_H(S)=0{,}15$.

**1.** $$P(S) = 0{,}5\times0{,}02 + 0{,}35\times0{,}06 + 0{,}15\times0{,}15 = 0{,}01+0{,}021+0{,}0225 = 0{,}0535.$$

**2.** Bayes : $$P_S(H) = \dfrac{P(H)P_H(S)}{P(S)} = \dfrac{0{,}0225}{0{,}0535}\approx0{,}4206.$$

**3.** Seulement environ 42 % des assurés ayant eu un sinistre sont réellement "Haut risque" ; les 58 % restants viennent des profils Bas et Moyen (bien plus nombreux, même si individuellement moins risqués). Cibler uniquement les sinistrés pour augmenter les primes risque donc de pénaliser à tort une majorité d'assurés Bas/Moyen risque victimes d'un sinistre isolé, et de mal identifier les profils réellement à haut risque qui n'ont pas encore eu de sinistre. Une segmentation tarifaire fondée sur des critères objectifs a priori (et pas seulement sur l'historique de sinistres) est en général plus juste actuariellement — c'est tout l'enjeu du calcul de primes pures en actuariat.
"""
            },
        ],
    },
}
