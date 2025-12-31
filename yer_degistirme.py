#yer degistirme yöntemi
import numpy as np

# fonksiyon tanımlanır
def f(x):
    return 4.5 * x - 2 * np.cos(x)

# ilk iki tahmin değeri tanımlanır
a = 0
b = 1

# a ve b aralığında kök olup olmadığını kontrol et
if f(a) * f(b) > 0:
    print("Bu aralıkta kök yoktur")
elif f(a) * f(b) == 0:
    print("a veya b fonksiyonun köküdür")
else:
    print("Bu aralıkta kök vardır")

# iterasyon sayısı tanımlanır
iter = 2

# yer değiştirme yöntemi uygulanır
for i in range(iter):
    x = (a * f(b) - b * f(a)) / (f(b) - f(a))
    print(f"Iteration {i+1}: x = {x}")
    if f(a) * f(x) < 0:
        b = x
    elif f(a) * f(x) > 0:
        a = x
    else:  # f(a) * f(x) == 0
        print("x fonksiyonun köküdür")
        break


"""
%yer degistirme yöntemi
clc
clear all
a=0;
b=1;
f=inline('4.5*x-2*cos(x)');
if f(a)*f(b)>0
    disp('bu aralıkta kök yoktur')
else if f(a)*f(b)==0
            disp('a veya b fonksiyonun köküdür')
    else f(a)*f(b)<0
            disp('bu aralıkta kök vardır')
    end
end
iter=2
for i=1:iter
    x=(a*f(b)-b*f(a))/(f(b)-f(a))   
    if f(a)*f(x)<0
        b=x
    else if f(a)*f(x)>0
            a=x;
        else f(a)*f(x)==0
            disp('x fonksiyonun köküdür')
        end
    end
end
"""