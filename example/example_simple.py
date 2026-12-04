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
    A.turn(1) #rotation de 1 radian
    S.turn(1) #rotation de 1 radian
    A.measures(M) #mesure réelle
    S.measures(M) #mesure des agents simulés
    S.gaussian_check(A.captor) #mise à jour des probabilités
    if i < nb - 1:
        S.resampling4()
       
x, y, cap = S.select(0) #meilleur agent

print(f"position estimée : x = {x:.1f}, y = {y:.1f} \n état réel : {A.position} ")
