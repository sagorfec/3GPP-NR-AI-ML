import numpy as np
import math
import cmath

def Friis_Transmission_Model_Loss(dist,fre,Gt=2.15,Gr=2.15):
    distance=dist/1e3
    freq=fre/1e6
    Loss_dB=-32.44-20*math.log10(distance)-20*math.log10(freq)+Gt+Gr #Pr(dBm = Pt - Loss_dB)
    #Loss_dB=-20*math.log10(4*math.p1*distance*freq)+Gt+Gr  #Another form
    return Loss_dB


def Two_Ray_Ground_Reflection_Transmission_Simple_Model_Loss(ds,ht,hr,G=2.15):
    Loss_dB=-40*math.log10(ds)+10*math.log10(G)-20*math.log10(ht*hr)
    return Loss_dB


def Two_Ray_Ground_Reflection_Transmission_Accuate_Model_Loss(wave_longth,d1,d2,ds,ht,hr,epsilon,Gl=2.15,Gr=2.15):
    cos_a = ds/(d1+d2)
    sin_a = (ht+hr)/(d1+d2)
    Rgf = (sin_a-pow(epsilon-cos_a*cos_a,0.5))/(sin_a+pow(epsilon-cos_a*cos_a,0.5))
    data_phase = 4*math.pi*ht*hr/(wave_longth*ds)#d->ds?
    Loss_dB=-20*math.log10(4*math.pi/wave_longth)+20*math.log10(abs(pow(Gl,0.5)/wave_longth)+Rgf*pow(Gr,0.5)*(math.log((complex(0,0-data_phase))))/((d1+d2)))
    return Loss_dB

def V2I_Foliage_Extra_Loss(n,f,Ltc,d,ht,hr,wr,wh,wto,wtt,A=0.2,B=0.3,C=0.6):
    if n%2==0:
        d_ir = n/2*Ltc*((pow((ht+hr)*(ht+hr)+wr*wr+d*d)),0.5)+(pow((hr-ht)*(hr-ht)+wr*wr+d*d),0.5)/d 
    else:       
        d_ir = (wh/wr*d-wto-(n-1)/2*wtt)*((pow((ht+hr)*(ht+hr)+wr*wr+d*d)),0.5)+(pow((hr-ht)*(hr-ht)+wr*wr+d*d),0.5)/d
    Loss_dB=A*pow(f,B)*pow(d_ir,C)
    return Loss_dB

def Log_Distance_Path_Loss_Model(link_type,H):
    if link_type == 'LOS-B':
        n = 0.5743*H + 3.389/H - 1.012
        # X ~ N (0.533,0.497)
    if link_type == 'NLOSF':
        n = 0.44808*H + 0.43814    
        # X ~ N (0.124,2.865)
    if link_type == 'LOS-A':
        n = -0.02849*H*H + 0.51577*H + 0.63977
        # X ~ N (0.6,0.78)
    return n

if __name__=='__main__':
    pass