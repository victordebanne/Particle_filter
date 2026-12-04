# Filtre Particulaire

## Aperçu

Le filtre particulaire que j'ai choisi de créer me sert à localiser un agent physique dans un espace déjà cartographié.\
Cet agent est doté d'un appareil de mesure. Cet appareil donne une mesure de la distance devant l'agent avec une certaine précision.

Je cherche à connaître la position de l'agent ainsi que son cap.


<img src="docs/Figure1.png" width="50%">
<img src="docs/Figure2.png" width="50%">
<img src="docs/Figure3.png" width="50%">

## Installation 

```bash
git clone https://github.com/victordebanne/Particle_filter.git
cd Particle_filter
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Utilisation 

### Exemples 

Vous trouverez dans /example/example.py un exemple avec un agent réel et une simulation qui cherche la position réelle de l'agent ainsi que son cap. 

```Python
from particle_filter import Space, matrixify, Agent, Simulation

# 1  : CREATION D'UN ESPACE ACCIDENTE sous forme de matrice python
M = matrixify(Space(3), 50, 50)
while M[35][35] == 1 : 
    M = matrixify(Space(3), 50, 50)
    
# 2  : CREATION D'UN AGENT REEL ET D'UNE SIMULATION
A = Agent([35,35], [1, 0])
S = Simulation(50, 50, 200)

# 3  : A CHAQUE TOUR, L'AGENT ET LES AGENTS SIMULES FERONT UNE MESURE
nb = 10
for i in range(nb):
    A.turn(1)                   #rotation de 1 radian
    S.turn(1)                   #rotation de 1 radian
    A.measures(M)               #mesure réelle
    S.measures(M)               #mesure des agents simulés
    S.gaussian_check(A.captor)  #mise à jour des probabilités
    if i < nb - 1:
        S.resampling4()
       
x, y, cap = S.select(0)         #meilleur agent

print(f"position estimée : x = {x:.1f}, y = {y:.1f} \n état réel : {A.position} ")
```

### Comme bibliothèque 

```Python
from particle_filter import Simulation, Agent
```

### L'Agent 
#### `Agent(position, orientation)`
    
Chaque agent a une position, un cap et un capteur. 
Le capteur sert à conserver en mémoire les mesures que chaque agent effectue.  

### La Simulation 
#### `Simulation(size_i, size_j, nb_agent)`

La simulation génère dans un canevas de dimension $i \times j$, $n$ agents simulés. 

Chaque agent a une probabilité d'être le bon, cette probabilité évolue avec les mesures. 

#### Les méthodes 

###### Les changements d'état

`moove(distance)` : déplacement dans l'espace sans changement de cap

`turn(angle)` : rotation de l'agent

###### Les mesures
`measures(M)` : chaque agent mesure devant lui la distance au prochain mur 
M est le canevas simulé. Il s'agit dans mon cas d'une carte accidentée par des obstacles. 

`check(real_measure)` : vraisemblance de la mesure avec modèle de Cauchy en comparaison avec une mesure réelle 

`gaussian_check(real_measure)` : vraisemblance de la mesure avec modèle gaussien en comparaison avec une mesure réelle 

##### Le resampling

`resampling()` : acceptation-rejet
           
`resampling2()` : roulette
         
`resampling3()`: roulette et particules aléatoires
        
`resampling4()` : resampling3 avec bruit dégressif sur la qualité des agents

##### L'estimation

`select(mode)`: retourne x, y, cap\
mode = 0 sélectionne le meilleur agent\
mode = 1 sélectionne le barycentre du nuage d'agents

**Attention** `resampling()` réinitialise les poids, faire un `select()` après un resampling n'a pas de sens. 

         


## Fonctionnement 

### Mise en place

Je vais alors supposer un grand nombre $n$ de couples $(position, cap)$ que l'on nommera particules dans mon espace cartographié.\
Cet espace cartographié est représenté sous la forme d'un tableau $I \times J$. 

Pour chaque particule $i$ :\
Les positions $P_i = (P_{ix}, P_{iy})$ et les caps $\vec{c_i} = (c_{ix}, c_{iy})$ sont tirés aléatoirement\
avec $P_{ix} \in [0, I]$ et $P_{iy} \in [0, J]$\
Les caps $\vec{c_i}$ ont pour norme $\lVert \vec{c_i} \rVert = 1$

Chaque particule est dotée, comme l'agent, d'un "appareil de mesure" virtuel sur son nez, lui permettant de donner avec une certaine précision la distance entre sa position et un obstacle dans la direction de son cap. 

À chaque tour, l'agent va effectuer un déplacement et une mesure.\
Les déplacements peuvent être des changements de position ou des changements de cap (rotation sur soi-même).\
Chaque particule effectuera le même déplacement et mesurera devant elle.

### Mise à jour des probabilités

On pourra donner une vraisemblance de la mesure de chaque particule comme la gaussienne de l'erreur entre la mesure effectuée par l'agent et celle effectuée par la particule. 

$erreur = v - r$

avec $v =$ mesure de la particule 
et $r =$ mesure de l'agent

D'où la vraisemblance $L$ de la particule : 

$$L = \frac{1}{\sigma \sqrt{2 \pi}} \exp \left( -\frac{erreur^2}{2 \sigma^2} \right)$$

Avec plusieurs mesures, on peut avoir : 

$$L = \prod_{k=1}^K \frac{1}{\sigma \sqrt{2 \pi}} \exp \left( -\frac{erreur_k^2}{2 \sigma^2} \right)$$

Chaque particule au départ a une équiprobabilité de correctement représenter l'état de l'agent. On peut alors avoir un a priori uniforme sur l'ensemble de ces particules. Au départ, chaque particule a une probabilité $\frac{1}{n}$ de bien représenter l'état de l'agent. 

On met alors à jour notre confiance dans la particule $i$ : 

$$\mathbb{P}(i \mid m) = \frac{L_i(m) \mathbb{P}(\ i\ )}{\sum_{i=1}^n L_i(m) \mathbb{P}(\ i\ )}$$

La probabilité que la particule $i$ représente correctement l'agent sachant la mesure $m$ de l'agent est égale à la vraisemblance de la mesure (ou des mesures) $v_i$ par notre a priori sur la particule (d'abord uniforme, puis se met à jour avec les mesures). 

### Rééchantillonnage

Le rééchantillonnage permet de sélectionner et reproduire les particules ayant le mieux représenté l'état de l'agent.\
On sélectionne $n$ particules avec probabilité proportionnelle à leur poids $\mathbb{P}(\ i\ )$, par sélection/rejet, par roulette... 
On modifie les positions $P_i$ de ces particules avec :

$$
P_i \leftarrow P_i + \epsilon
$$ 

et 

$$
\vec{c_i} \leftarrow \frac{\vec{c_i} + \epsilon}{\lVert \vec{c_i} + \epsilon \rVert}
$$

avec 

$$
\epsilon \sim N(0, \sigma^2)
$$

Parmi ces particules représentant bien l'état de l'agent, on peut encore favoriser celles qui le représentent le mieux en adaptant le $\sigma_i$ de notre $\epsilon_i$ en définissant un $\sigma_{max}$ et adapter $\sigma_i$ comme 

$$\sigma_i = \frac{\sigma_{max}}{1 + \exp \left(w\mathbb{P}(\ i\ ) + b \right)}$$

avec $w$ et $b$ correctement choisis pour que la transition entre $\sigma_{max}$ et $0$ se fasse entre $\min{\mathbb{P}(\ i\ )}$ et $\max{\mathbb{P}(\ i\ )}$

À chaque étape de rééchantillonnage, on peut remettre les $\mathbb{P}(\ i\ )$ à $\frac{1}{n}$ et intégrer aléatoirement une petite quantité de particules aléatoires afin d'éviter une dégénérescence. 

## Discussion et améliorations










