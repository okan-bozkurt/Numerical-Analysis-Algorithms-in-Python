#Newton-Raphson yöntemi
import numpy as np

# fonksiyon ve türevi tanımlanır
def f(x):
    return 4.5 * x - 2 * np.cos(x)

def df(x):
    return 4.5 + 2 * np.sin(x)

# başlangıç tahmin değeri tanımlanır
x = [0]

# iterasyon sayısı tanımlanır
iter = 3

# Newton-Raphson yöntemi uygulanır
for i in range(iter):
    x_next = x[i] - f(x[i]) / df(x[i])
    x.append(x_next)
    print(f"Iteration {i+1}: x = {x_next}")


"""
%Newton-Raphson yöntemi
cl
clear all
a=0;
b=1;
f=inline('4.5*x-2*cos(x)');
df=inline('4.5+2*sin(x)');
x(1)=0;
iter=3;
for i=1:iter
    x(i+1)=x(i)-f(x(i))/df(x(i))
end
"""