from particle_filter import Space, matrixify, Agent, Simulation
import matplotlib.pyplot as plt

def compute_error(u, v):
    total = 0
    for i in range(len(u)):
        total += (u[i]-v[i])**2
    return total ** 0.5

mean_error_pos = []
median_error_pos = []
mean_error_cap = []
median_error_cap = []

successes = []

print("pour ", 2000, "particules et gaussian_check, sur 100 tirages")
for k in range(1, 5):
    success = 0
    print("nb = ", k * 5)
    errors_pos = []
    errors_cap = []
    for j in range(100):
        if j % 10 == 0 : print("  tour : ", j)

        M = matrixify(Space(3), 50, 50)
        while M[35][35] == 1 : 
            S = Space(3)
            M = matrixify(Space(3), 50, 50)
            
        A = Agent([35,35], [1, 0])
        S = Simulation(50, 50, 2000)

        nb = k * 5
        for i in range(nb):
            if i != 0 : 
                A.turn(1)
                S.turn(1)
            A.measures(M)
            S.measures(M)
            S.gaussian_check(A.captor)
            if i < nb - 1:
                S.resampling3()

        x, y, cap = S.select(0)
        err_pos = compute_error([x, y], A.position)
        errors_pos.append(err_pos)
        if err_pos < 2 : success += 1
        errors_cap.append(compute_error(cap, A.orientation))

    median_error_cap = sorted(errors_pos)[len(errors_pos) // 2]
    median_error_cap = sorted(errors_cap)[len(errors_cap) // 2]
    mean_error_pos.append(sum(errors_pos)/len(errors_pos))
    mean_error_cap.append(sum(errors_cap)/len(errors_cap))
    successes.append(success / 100)

print("taux de succès : ", success / 100)
print("erreur de position moyenne: ", mean_error_pos)
print("erreur de cap moyenne: ", median_error_cap)
print("erreur de position médiane: ", median_error_pos)
print("erreur de cap médiane: ", mean_error_cap)
plt.plot("moyenne erreur de position : ", mean_error_pos)
plt.plot("moyenne erreur de cap : ", mean_error_cap)
plt.plot("erreur mediane de cap : ", median_error_cap)
plt.plot("erreur mediane de pos : ", median_error_pos)
plt.show()

print("pour ", 2000, "particules et check, sur 100 tirages")
for k in range(1, 5):
    success = 0
    print("nb = ", k * 5)
    errors_pos = []
    errors_cap = []
    for j in range(100):
        if j % 10 == 0 : print("  tour : ", j)

        M = matrixify(Space(3), 50, 50)
        while M[35][35] == 1 : 
            S = Space(3)
            M = matrixify(Space(3), 50, 50)
            
        A = Agent([35,35], [1, 0])
        S = Simulation(50, 50, 2000)

        nb = k * 5
        for i in range(nb):
            if i != 0 : 
                A.turn(1)
                S.turn(1)
            A.measures(M)
            S.measures(M)
            S.check(A.captor)
            if i < nb - 1:
                S.resampling3()

        x, y, cap = S.select(0)
        err_pos = compute_error([x, y], A.position)
        errors_pos.append(err_pos)
        if err_pos < 2 : success += 1
        errors_cap.append(compute_error(cap, A.orientation))

    median_error_cap = sorted(errors_pos)[len(errors_pos) // 2]
    median_error_cap = sorted(errors_cap)[len(errors_cap) // 2]
    mean_error_pos.append(sum(errors_pos)/len(errors_pos))
    mean_error_cap.append(sum(errors_cap)/len(errors_cap))
    successes.append(success / 100)

print("taux de succès : ", success / 100)
print("erreur de position moyenne: ", mean_error_pos)
print("erreur de cap moyenne: ", median_error_cap)
print("erreur de position médiane: ", median_error_pos)
print("erreur de cap médiane: ", mean_error_cap)
plt.plot("moyenne erreur de position : ", mean_error_pos)
plt.plot("moyenne erreur de cap : ", mean_error_cap)
plt.plot("erreur mediane de cap : ", median_error_cap)
plt.plot("erreur mediane de pos : ", median_error_pos)
plt.show()

print("pour ", 1000, "particules et gaussian_check, sur 100 tirages")
for k in range(1, 5):
    success = 0
    print("nb = ", k * 5)
    errors_pos = []
    errors_cap = []
    for j in range(100):
        if j % 10 == 0 : print("  tour : ", j)

        M = matrixify(Space(3), 50, 50)
        while M[35][35] == 1 : 
            S = Space(3)
            M = matrixify(Space(3), 50, 50)
            
        A = Agent([35,35], [1, 0])
        S = Simulation(50, 50, 1000)

        nb = k * 5
        for i in range(nb):
            if i != 0 : 
                A.turn(1)
                S.turn(1)
            A.measures(M)
            S.measures(M)
            S.gaussian_check(A.captor)
            if i < nb - 1:
                S.resampling3()

        x, y, cap = S.select(0)
        err_pos = compute_error([x, y], A.position)
        errors_pos.append(err_pos)
        if err_pos < 2 : success += 1
        errors_cap.append(compute_error(cap, A.orientation))

    median_error_cap = sorted(errors_pos)[len(errors_pos) // 2]
    median_error_cap = sorted(errors_cap)[len(errors_cap) // 2]
    mean_error_pos.append(sum(errors_pos)/len(errors_pos))
    mean_error_cap.append(sum(errors_cap)/len(errors_cap))
    successes.append(success / 100)

print("taux de succès : ", success / 100)
print("erreur de position moyenne: ", mean_error_pos)
print("erreur de cap moyenne: ", median_error_cap)
print("erreur de position médiane: ", median_error_pos)
print("erreur de cap médiane: ", mean_error_cap)
plt.plot("moyenne erreur de position : ", mean_error_pos)
plt.plot("moyenne erreur de cap : ", mean_error_cap)
plt.plot("erreur mediane de cap : ", median_error_cap)
plt.plot("erreur mediane de pos : ", median_error_pos)
plt.show()

print("pour ", 1000, "particules et check, sur 100 tirages")
for k in range(1, 5):
    success = 0
    print("nb = ", k * 5)
    errors_pos = []
    errors_cap = []
    for j in range(100):
        if j % 10 == 0 : print("  tour : ", j)

        M = matrixify(Space(3), 50, 50)
        while M[35][35] == 1 : 
            S = Space(3)
            M = matrixify(Space(3), 50, 50)
            
        A = Agent([35,35], [1, 0])
        S = Simulation(50, 50, 1000)

        nb = k * 5
        for i in range(nb):
            if i != 0 : 
                A.turn(1)
                S.turn(1)
            A.measures(M)
            S.measures(M)
            S.check(A.captor)
            if i < nb - 1:
                S.resampling3()

        x, y, cap = S.select(0)
        err_pos = compute_error([x, y], A.position)
        errors_pos.append(err_pos)
        if err_pos < 2 : success += 1
        errors_cap.append(compute_error(cap, A.orientation))

    median_error_cap = sorted(errors_pos)[len(errors_pos) // 2]
    median_error_cap = sorted(errors_cap)[len(errors_cap) // 2]
    mean_error_pos.append(sum(errors_pos)/len(errors_pos))
    mean_error_cap.append(sum(errors_cap)/len(errors_cap))
    successes.append(success / 100)

print("taux de succès : ", success / 100)
print("erreur de position moyenne: ", mean_error_pos)
print("erreur de cap moyenne: ", median_error_cap)
print("erreur de position médiane: ", median_error_pos)
print("erreur de cap médiane: ", mean_error_cap)
plt.plot("moyenne erreur de position : ", mean_error_pos)
plt.plot("moyenne erreur de cap : ", mean_error_cap)
plt.plot("erreur mediane de cap : ", median_error_cap)
plt.plot("erreur mediane de pos : ", median_error_pos)
plt.show()
















    
