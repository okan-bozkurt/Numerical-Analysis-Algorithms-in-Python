#kiriş yöntemi
import numpy as np

# fonksiyon tanımlanır
def f(x):
    return 4.5 * x - 2 * np.cos(x)

# ilk iki tahmin değeri tanımlanır
x = [0, 1]

# iterasyon sayısı tanımlanır
iter = 4

# kiriş yöntemi uygulanır
for i in range(1, iter):
    x_next = x[i] - (f(x[i]) * (x[i-1] - x[i])) / (f(x[i-1]) - f(x[i]))
    x.append(x_next)
    print(f"Iteration {i+1}: x = {x_next}")


"""
%kiriş yöntemi
clc
clear all
f=inline('4.5*x-2*cos(x)');

x(1)=0;
x(2)=1;
iter=4;
for i=2:iter
    x(i+1)=x(i)-(f(x(i))*(x(i-1)-x(i)))/(f(x(i-1))-f(x(i)))
end
"""