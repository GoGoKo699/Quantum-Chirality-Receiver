"""The test averages explicit rotation matrices around the signed coordinate axes and checks the worst-axis visibility of the robust observable at two angle budgets."""
from math import cos, sin, pi, sqrt

def rotation(j, t):
    a = [[0.]*3 for _ in range(3)]
    k,l = (j+1)%3, (j+2)%3
    a[j][j] = 1.
    a[k][k] = a[l][l] = cos(t)
    a[k][l],a[l][k] = -sin(t), sin(t)
    return a

for theta, gain in [(pi/3, True),(pi/2,False)]:
    family = [rotation(j,t) for j in range(3) for t in (theta,-theta)]
    avg = [[sum(x[i][j] for x in family)/6 for j in range(3)] for i in range(3)]
    norm = sqrt(sum(v*v for row in avg for v in row))
    assert abs(norm-(1+2*cos(theta))/sqrt(3)) < 1e-12
    assert (norm > 1) == gain
    for x in family+[rotation(0,0.)]:
        assert sum(avg[i][j]*x[i][j] for i in range(3) for j in range(3)) >= norm*norm-1e-12
print("OK")
