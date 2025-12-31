#Bu program Gauss-Seidel yöntemi ile lineer denklem sistemini çözer
import numpy as np

# A katsayısı matrisi ve sabit vektör B tanımlanır
A = np.array([[7, -2, -4], 
              [-2, 10, -5], 
              [-4, -5, 9]], dtype=float)
B = np.array([3, 0, 2], dtype=float)  # başlangıç değerleri

# parametreler
iter = 50
n = len(B)

# Çözüm vektörü başlatılır
V = np.zeros((iter, n), dtype=float)

# Gauss-Seidel iterasyonları
for k in range(1, iter):
    for i in range(n):
        V[k, i] = B[i] / A[i, i]
        V[k, i] -= np.sum(A[i, :i] * V[k, :i]) / A[i, i]
        V[k, i] -= np.sum(A[i, i+1:] * V[k-1, i+1:]) / A[i, i]

    # durdurma koşulu
    if np.all(np.abs((V[k, :] - V[k-1, :]) / V[k, :]) < 1e-4):
        print("İterasyon sayısı:")
        print(k)
        print("Çözüm değerleri:")
        print(V[k, :])
        break

# son çözüm
print("Son çözüm:")
print(V[k, :])

"""
%Bu program Gauss-Seidel yöntemi ile lineer denklem sistemini çözer
clc
clear all

A=[7 -2 -4; -2 10 -5; -4 -5 9];
B=[3 0 2]'; %başlangıç değerleri
iter=50;
n=length(B);

for k=2:iter
    for i=1:n
        V(k,i)=B(i)/A(i,i);
        V(k,i)= V(k,i)-sum(A(i,(1:i-1)).*V(k, (1:i-1)))./A(i,i)-sum(A(i,(i+1:n)).*V(k-1, (i+1:n)))./A(i,i);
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