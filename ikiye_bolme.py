#ikiye bölme yöntemi
import numpy as np

# fonksiyon tanımlanır
def f(x):
    return 4.5 * x - 2 * np.cos(x)

# a ve b aralığı tanımlanır
a = 0
b = 1

# a ve b aralığında kök olup olmadığını kontrol eder
if f(a) * f(b) > 0:
    print("Bu aralıkta kök yoktur")
elif f(a) * f(b) == 0:
    print("a veya b fonksiyonun köküdür")
else:
    print("Bu aralıkta kök vardır")

# iterasyon sayısı tanımlanır
iter = 5

# ikiye bölme yöntemi uygulanır
for i in range(iter):
    x = (a + b) / 2
    print(f"Iteration {i+1}: x = {x}")
    if f(a) * f(x) < 0:
        b = x
    elif f(a) * f(x) > 0:
        a = x
    else:  # f(a) * f(x) == 0
        print("x fonksiyonunun köküdür")
        break

"""
%Bu program Jacobi yöntemi ile lineer denklem sistemini çözer
clc
clear all

A=[7 -2 -4; -2 10 -5; -4 -5 9];
B=[3 0 2]'; %başlangıç değerleri
iter=50;
n=length(B);

for k=2:iter
    for i=1:n
        V(k,i)=B(i)/A(i,i);
        V(k,i)= V(k,i)-sum(A(i,(1:i-1)).*V(k-1, (1:i-1)))./A(i,i)-sum(A(i,(i+1:n)).*V(k-1, (i+1:n)))./A(i,i);
    end
    
    %Durdurma kriteri
    if (V(k,:)-V(k-1,:))./V(k,:)<1e-4;
        disp('iterasyon sayısı')
        k
        disp('çözüm değerleri')
        V(k,:)
        break
    end
end
V
"""