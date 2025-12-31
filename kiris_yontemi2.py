#kiriş yöntemi ile verilen bir tolerans değeri için kök bulma
import numpy as np

# fonksiyon tanımlanır
def f(x):
    return 4.5 * x - 2 * np.cos(x)

# ilk iki tahmin değeri tanımlanır
x = [0, 1]

# iterasyon sayısı tanımlanır
iter = 10
epsilon = 1e-6

# kiriş yöntemi uygulanır
for i in range(1, iter):
    x_next = x[i] - (f(x[i]) * (x[i-1] - x[i])) / (f(x[i-1]) - f(x[i]))
    x.append(x_next)
    print(f"Iteration {i+1}: x = {x_next}")
    
    # değişim oranı kontrol eder
    if abs((x_next - x[i]) / x_next) < epsilon:
        print("Fonksiyonun istenen hassasiyetteki kökü:")
        print(f"x = {x_next}")
        print("İterasyon sayısı:")
        print(i + 1)
        break


"""
%kiriş yöntemi ile verilen bir tolerans değeri için kök bulma
clc
clear all
f=inline('4.5*x-2*cos(x)');

x(1)=0;
x(2)=1;
iter=10;
epsilon=1e-6;
for i=2:iter
    x(i+1)=x(i)-(f(x(i))*(x(i-1)-x(i)))/(f(x(i-1))-f(x(i)))
        if abs((x(i+1)-x(i))/x(i+1))<epsilon
            disp('fonsiyonun istenen hassasiyetteki kökü')
            x(end)
            disp('iterasyon sayısı')
            i
            break
    end
end
"""