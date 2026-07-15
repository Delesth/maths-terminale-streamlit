CHAPITRE = {
    "id": "geometrie_espace",
    "titre": "Géométrie dans l'espace : vecteurs, droites et plans",
    "icone": "📦",
    "cours": [
        {
            "section": "Vecteurs de l'espace",
            "contenu": r"""
Un vecteur $\vec u(x,y,z)$ a pour norme $\|\vec u\| = \sqrt{x^2+y^2+z^2}$.
**Produit scalaire** : $\vec u \cdot \vec v = xx'+yy'+zz' = \|\vec u\|\|\vec v\|\cos(\widehat{\vec u,\vec v})$.
Deux vecteurs sont **orthogonaux** si et seulement si leur produit scalaire est nul.
"""
        },
        {
            "section": "Représentation d'une droite et d'un plan",
            "contenu": r"""
**Droite** passant par $A$ de vecteur directeur $\vec u(a,b,c)$ : représentation paramétrique
$$\begin{cases} x = x_A + ta \\ y = y_A+tb \\ z = z_A+tc\end{cases}, \quad t\in\mathbb R.$$

**Plan** de vecteur normal $\vec n(a,b,c)$ passant par $A(x_A,y_A,z_A)$ : équation cartésienne
$$ax+by+cz+d=0, \quad \text{avec } d = -(ax_A+by_A+cz_A).$$
"""
        },
        {
            "section": "Positions relatives et distances",
            "contenu": r"""
- Une droite et un plan sont **parallèles** si le vecteur directeur de la droite est orthogonal au vecteur normal du plan.
- **Distance d'un point $M_0(x_0,y_0,z_0)$ à un plan** $ax+by+cz+d=0$ :
$$d(M_0,P) = \dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}$$
"""
        },
    ],
    "lien_data_science": r"""
**Pourquoi c'est essentiel en data science / actuariat :**

- Le **produit scalaire** est l'opération fondamentale des réseaux de neurones (chaque neurone calcule un produit scalaire entre ses entrées et ses poids) et de la mesure de **similarité entre vecteurs** (similarité cosinus), utilisée en recherche d'information, recommandation, NLP (embeddings de mots/documents).
- La notion de **distance point-plan** se généralise en grande dimension à la distance d'un point à un **hyperplan séparateur**, concept central des **Support Vector Machines (SVM)**, un algorithme classique de classification.
- Les vecteurs et l'orthogonalité sont la base de l'**Analyse en Composantes Principales (ACP / PCA)**, technique de réduction de dimension omniprésente en data science pour visualiser et compresser des données à de nombreuses variables.
- La représentation paramétrique de droites/plans illustre l'idée de **modèle linéaire** que l'on retrouve dans la régression linéaire multiple.
""",
    "exercices": {
        "facile": [
            {
                "enonce": r"""
Soit $A(1,0,2)$ et $B(3,-1,4)$.

1. Calculer les coordonnées du vecteur $\overrightarrow{AB}$.
2. Calculer $\|\overrightarrow{AB}\|$.
""",
                "correction": r"""
1. $\overrightarrow{AB}(3-1\,;\,-1-0\,;\,4-2) = (2\,;\,-1\,;\,2)$.
2. $\|\overrightarrow{AB}\| = \sqrt{2^2+(-1)^2+2^2} = \sqrt{4+1+4} = \sqrt9 = 3$.
"""
            },
            {
                "enonce": r"Soit $\vec u(1,2,-1)$ et $\vec v(3,-1,1)$. Calculer $\vec u\cdot\vec v$ et dire si $\vec u$ et $\vec v$ sont orthogonaux.",
                "correction": r"""
$\vec u\cdot\vec v = 1\times3 + 2\times(-1) + (-1)\times1 = 3-2-1=0$.
Le produit scalaire est nul : $\vec u$ et $\vec v$ **sont orthogonaux**.
"""
            },
        ],
        "moyen": [
            {
                "enonce": r"""
Soit le plan $P$ d'équation $2x - y + 2z - 3 = 0$ et le point $M(1,2,-1)$.

1. Donner un vecteur normal $\vec n$ à $P$.
2. Calculer la distance de $M$ au plan $P$.
""",
                "correction": r"""
1. $\vec n(2\,;\,-1\,;\,2)$ (coefficients de $x,y,z$ dans l'équation).
2. $$d(M,P) = \dfrac{|2\times1 + (-1)\times2 + 2\times(-1) - 3|}{\sqrt{2^2+(-1)^2+2^2}} = \dfrac{|2-2-2-3|}{\sqrt{4+1+4}} = \dfrac{|-5|}{\sqrt9} = \dfrac53.$$
"""
            },
            {
                "enonce": r"""
Soit la droite $D$ de représentation paramétrique $\begin{cases}x=1+2t\\y=-t\\z=3+t\end{cases}$ et le plan $P : x+2y-3=0$.

1. Donner un vecteur directeur $\vec u$ de $D$ et un vecteur normal $\vec n$ de $P$.
2. Calculer $\vec u\cdot\vec n$. En déduire la position relative de $D$ et $P$ (sécants ou parallèles).
""",
                "correction": r"""
1. $\vec u(2\,;\,-1\,;\,1)$ ; $\vec n(1\,;\,2\,;\,0)$.
2. $\vec u\cdot\vec n = 2\times1+(-1)\times2+1\times0 = 2-2+0=0$.
Le vecteur directeur de $D$ est orthogonal au vecteur normal de $P$ : **$D$ est parallèle à $P$** (ou incluse dans $P$, à vérifier en testant un point de $D$ dans l'équation de $P$).
"""
            },
        ],
        "difficile": [
            {
                "enonce": r"""
Dans un cube $ABCDEFGH$ d'arête 1, on place le repère orthonormé $(A;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$, de sorte que $A(0,0,0)$, $B(1,0,0)$, $D(0,1,0)$, $E(0,0,1)$, et donc $C(1,1,0)$, $F(1,0,1)$, $G(1,1,1)$, $H(0,1,1)$.

1. Déterminer un vecteur normal au plan $(BDG)$.
2. En déduire une équation cartésienne du plan $(BDG)$.
3. Calculer la distance du point $A$ au plan $(BDG)$.
""",
                "correction": r"""
**1.** $\overrightarrow{BD}(0-1\,;\,1-0\,;\,0-0)=(-1\,;\,1\,;\,0)$ et $\overrightarrow{BG}(1-1\,;\,1-0\,;\,1-0)=(0\,;\,1\,;\,1)$.
Cherchons $\vec n(a,b,c)$ orthogonal aux deux : 
$$\vec n\cdot\overrightarrow{BD}=0 \implies -a+b=0 \implies b=a$$
$$\vec n\cdot\overrightarrow{BG}=0 \implies b+c=0 \implies c=-b=-a$$
En prenant $a=1$ : $\vec n(1\,;\,1\,;\,-1)$.

**2.** Le plan $(BDG)$ passe par $B(1,0,0)$ et a pour vecteur normal $\vec n(1,1,-1)$ :
$$1(x-1)+1(y-0)-1(z-0)=0 \implies x+y-z-1=0.$$

**3.** $$d(A,(BDG)) = \dfrac{|1\times0+1\times0-1\times0-1|}{\sqrt{1^2+1^2+(-1)^2}} = \dfrac{|-1|}{\sqrt3} = \dfrac{1}{\sqrt3} = \dfrac{\sqrt3}{3} \approx 0{,}577.$$
"""
            },
        ],
    },
}
