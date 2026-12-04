
import matplotlib.pyplot as plt
import random as r
from .ALG import create_matrix, vect, normalize, rotate, mult, add, dot

def hitbox(a, b, w = 1):
    ab = vect(a, b)
    bc = mult(rotate(normalize(ab)), w)
    A = add(a, mult(bc, -1/2))
    B = add(A, ab)
    C = add(B, bc)
    D = add(C, mult(ab, -1))
    
    return [A, B, C, D]
    
def display_poly(poly):
    for i in range(len(poly)):
        plt.plot([poly[i - 1][0], poly[i][0]], [poly[i - 1][1], poly[i][1]])
  
def is_in_poly(a, poly):
    for i in range(len(poly)):
        d = dot(vect(poly[i - 1], a), vect(poly[i-1], poly[i]))
        if d < 0 : 
            return 0
    return 1



class Wall():
    def __init__(self, a, b):
        #un mur est definit par ses deux extremités
        self.a = a
        self.b = b
        self.vector = vect(a,b)
        self.hitbox = hitbox(a, b)
        
    def display_wall(self):
        display_poly(self.hitbox)
        
    def is_in_wall(self, p):
        return is_in_poly(p, self.hitbox)
        
class Space():
    def __init__(self, nb_walls, h = 10, w = 10):
        self.h = h
        self. w = w
        self.nb_walls = nb_walls + 4
        self.walls = []
        for i in range(nb_walls):
            a = [r.uniform(0, self.w), r.uniform(0, self.h)]
            b = [r.uniform(0, self.w), r.uniform(0, self.h)]
            self.walls.append(Wall(a, b))
        self.walls.append(Wall([0, 0], [w, 0]))
        self.walls.append(Wall([w, 0], [w, h]))
        self.walls.append(Wall([w, h], [0, h]))
        self.walls.append(Wall([0, h], [0, 0]))
        #generer des murs aleatoirement ou un espace clos
        
    def display_space(self):
        for i in range(self.nb_walls):
            self.walls[i].display_wall()
        plt.xlim(-1, 11)
        plt.ylim(-1, 11)
        plt.gca().set_aspect('equal', adjustable='box')
        plt.show()
        
def matrixify(space, i = 100, j = 100):
    out = create_matrix(i, j)
    
    for k in range(i):
        for l in range(j):
            for wall in space.walls : 
                if is_in_poly([space.h*k/i, space.w*l/j], wall.hitbox):
                    out[k][l] = 1
    return out
