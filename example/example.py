from particle_filter import Space, matrixify, Agent, Simulation
import matplotlib.pyplot as plt

# 1  : CREATION D'UN ESPACE ACCIDENTE
    
#création d'un canevas, espace simulé dans lequel l'agent et la simulation évolueront.
#la case 35 35 est testée pour être libre. 
M = None
while True : 
    S = Space(3)
    M = matrixify(S, 50, 50)
    if M[35][35] == 0 : 
        break
    
# 2  : CREATION D'UN AGENT REEL ET D'UNE SIMULATION
            
#l'espace dans lequel on fait la mesure physique et l'espace dans lequel on fait 
#la simulation sont les mêmes, les conditions sont idéales

#création d'un agent, l'objet réel simulé. 
#la simulation crééra ses propres agents, fictifs    
A = Agent([35,35], [1, 0])
S = Simulation(50, 50, 200)

# 3  : A CHAQUE TOUR, L'AGENT ET LES AGENTS SIMULES FERONT UNE MESURE
# ON COMPARERA LEURS MESURES ENTRE ELLES JUSQU'A DETERMINER L'AGENT SIMULE
# LE PLUS FIDELE AUX MESURES

nb = 10

for i in range(nb):
    if i != 0 : 
        A.turn(1)
        S.turn(1)
    #mesure de l'agent dans le système dans lequel on souhaite se repérer 
    A.measures(M)
    #mesure des agents simulés dans le système dans l'environement cartographié
    S.measures(M)
    
    #calcul des probabilité à l'aide de l'information calculée physiquement  
    S.gaussian_check(A.captor)
    
    if i % 2 == 0:
        S.resampling4()
        S.visualize()
    
#position de la position moyenne des agents simulés
position1 = S.select(1)
x = int(position1[0])
y = int(position1[1])

#position du meilleur agent simulé
position2 = S.select(0)
x2 = int(position2[0])
y2 = int(position2[1])

# VISUALISATION DE L'ESPACE, DE L'AGENT ET DES ESTIMATIONS 

M[x][y] = 2
M[x2][y2] = 3
M[35][35] = 4
plt.imshow(M)
plt.show()

print(S.agents[S.proba.index(max(S.proba))].position)
print(S.agents[S.proba.index(max(S.proba))].orientation)
print(A.position)
print(A.orientation)
