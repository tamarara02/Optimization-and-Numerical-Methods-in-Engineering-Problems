import math

def funkcija(U):
    I0 = 4.72e-9
    a = 1.22
    IL = 7.24
    Rsh = 144.2

    f = -IL + I0 * (math.exp(U / a) - 1) + (U / Rsh)
    return f


Ua=0.0
Ub=30.0

while(1):
    fUa = funkcija(Ua)
    fUb = funkcija(Ub)
    if(fUa*fUb<0):

        U_new = (Ua * fUb - Ub * fUa) / (fUb - fUa)

        fnew = funkcija(U_new)

        if(fnew<=1e-6 and fnew>=-1e-6):
            print(f"Napon je: {U_new:.6f}")
            break

        if (fUa * fnew)<0:
            Ub=U_new
        if(fnew*fUb)<0:
            Ua=U_new
