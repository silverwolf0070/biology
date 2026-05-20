import numpy as np
import math

#выберем параметры для рождаемости
a1 = 2.3
a2 = 3
#внутривидовая конкуренция
b1 = 3
b2 = 2
#межвидовая конкуренция
y1 = 1
y2 = 4
#смертность от хищника
d1 = 1
d2 = 1
#полезность для хищника
k1 = 2
k2 = 1


A = np.array([[b1, y1, d1], 
            [y2, b2, d2], 
            [-k1, -k2, 0]])



u1, u2 ,u3 = np.linalg.solve(A, np.array([a1, a2, -1]))

lamb1 = 0.09
lamb2 = 1
lamb3 = 2
p = math.pi


print("Равновесие: ", u1, u2, u3)
J = np.array([[-b1*u1, -y1*u1, -d1*u1],
                [-y2*u2, -b2*u2, -d2*u2], 
                [k1*u3, k2*u3, 0]])
eivalues, eivectors = np.linalg.eig(J)
print("Собственные числа: ", eivalues)
print("Устойчивое равновесие" if all(eivalues < 0) else "Неустойчивое равновесие")
print("==============================")
for k in range(0, 10):
    Jk = np.array([[-b1*u1-lamb1*(p*k)**2,-y1*u1,-d1*u1], 
                [-y2*u2,-b2*u2-lamb2*(p*k)**2,-d2*u2], 
                [k1*u3,k2*u3,-lamb3*(p*k)**2]])

    # print(Jk)

    det = np.linalg.det(Jk)
    det = round(det, 4)
    print(f"{k} НЕ нулевое" if det != 0 else f"{k} нулевое")


print("==============================")
#рассмотрим систему без хищника
A = np.array([[b1, y1], 
            [y2, b2]])
u1, u2 = np.linalg.solve(A, np.array([a1, a2]))
print("Равновесие без хищника: ", u1, u2)
eivalues_Without, eivectors_Without = np.linalg.eig(A)
print("Собственные числа без хищника: ", eivalues_Without)
print("Устойчивое равновесие без хищника" if all(eivalues_Without < 0) else "Неустойчивое равновесие без хищника")

print("==============================")
#рассмотрим систему без первой жертвы
A = np.array([[b2, d2], 
            [k2, 0]])
u2, u3 = np.linalg.solve(A, np.array([a2, -1]))
print("Равновесие без первой жертвы: ", u2, u3)
eivalues_Without, eivectors_Without = np.linalg.eig(A)
print("Собственные числа без первой жертвы: ", eivalues_Without)
print("Устойчивое равновесие без первой жертвы" if all(eivalues_Without < 0) else "Неустойчивое равновесие без первой жертвы")

print("==============================")
#рассмотрим систему без второй жертвы
A = np.array([[b1, d1], 
            [k1, 0]])
u1, u3 = np.linalg.solve(A, np.array([a1, -1]))
print("Равновесие без второй жертвы: ", u1, u3)
eivalues_Without, eivectors_Without = np.linalg.eig(A)
print("Собственные числа без второй жертвы: ", eivalues_Without)
print("Устойчивое равновесие без второй жертвы" if all(eivalues_Without < 0) else "Неустойчивое равновесие без второй жертвы")