#sabit nokta iterasyon yöntemi
import numpy as np

# fonlsiyon tanımlanır
def g(x):
    return 0.444 * np.cos(x)

# ilk tahmin değeri tanımlanır
x = [0.1]

# iterasyon sayısı tanımlanır
iter = 4

# sabit nokta iterasyon yöntemi uygulanır
for i in range(iter):
    x_next = g(x[i])
    x.append(x_next)
    print(f"Iteration {i+1}: x = {x_next}")



"""
%sabit nokta iterasyon yöntemi
clc
clear all
g=inline('0.444*cos(x)');
x(1)=0.1;
iter=4;
for i=1:iter
    x(i+1)=g(x(i))
end
"""