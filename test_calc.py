def fac(n):
    f = 1 
    fibs = []
    for i in range(1,n+1):
        f *= i
        fibs.append(f)
    return fibs
def add(a,b):
    return a+b 


def test_add():
    assert add(2, 3) == 5
