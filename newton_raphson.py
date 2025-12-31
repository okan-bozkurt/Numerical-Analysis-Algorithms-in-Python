#Newton-Raphson yöntemi ile verilen bir tolerans değeri için kökü bulma
import numpy as np

# fonksiyon ve türevi tanımlanır
def f(x):
    return 4.5 * x - 2 * np.cos(x)

def df(x):
    return 4.5 + 2 * np.sin(x)

# ilk tahmin değeri tanımlanır
x = [0]

# iterasyon sayısı ve tolerans değeri tanımlanır
iter = 10
epsilon = 1e-6

# Newton-Raphson yöntemi uygulanır
for i in range(iter):
    x_next = x[i] - f(x[i]) / df(x[i])
    x.append(x_next)
    print(f"Iteration {i+1}: x = {x_next}")
    
    # değişim oranını kontrol eder
    if abs((x_next - x[i]) / x_next) < epsilon:
        print("Fonksiyonun istenen hassasiyetteki kökü:")
        print(f"x = {x_next}")
        print("İterasyon sayısı:")
        print(i + 1)
        break



"""
%Newton-Raphson yöntemi ile verilen bir tolerans değeri için kökü bulma
clc
clear all
a=0;
b=1;
f=inline('4.5*x-2*cos(x)');
df=inline('4.5+2*sin(x)');
x(1)=0;
iter=10;
epsilon=1e-6;
for i=1:iter
    x(i+1)=x(i)-f(x(i))/df(x(i));
        if abs((x(i+1)-x(i))/x(i+1))<epsilon
        disp('fonksiyonun istenen hassasiyetteki kökü')
        x(end)
        disp('iterasyon sayısı')
        i
        break
    end
end
"""