#!/usr/bin/env python
# -*- encoding: utf-8 -*-


import numpy as np
import math

import scipy


c = 3.0*100000000 # speed of the llght

N = 12
τ_n_2 = []
τ_n = []
P_n = []
θ_n_AOA_2 = []
θ_n_AOD_2 = []
θ_n_ZOA_2 = []
θ_n_ZOD_2 = []

P_n_2 = []
Z_n = []

K_R = 1 #TODO my default value = 1

#7.6.4.1	Blockage model A


# For self-blocking    the blocking region in UT LCS
Portrait_mode = {
    'φ_sb_2': 260,
    'x_sb': 120,
    'θ_sb_2': 100,
    'y_sb': 80
}

Landscape_mode = {
    'φ_sb_2': 40,
    'x_sb': 160,
    'θ_sb_2': 110,
    'y_sb': 75
}

if Portrait_mode['θ_sb_2'] - Portrait_mode['y_sb']/2 <= θ and θ <= Portrait_mode['θ_sb_2'] + Portrait_mode['y_sb']/2:
    if Portrait_mode['φ_sb_2'] - Portrait_mode['x_sb']/2 <= θ and θ <= Portrait_mode['φ_sb_2'] + Portrait_mode['x_sb']/2:
        if abs(φ_AOA_2 - Portrait_mode['φ_sb_2']) < Portrait_mode['x_sb']/2 and abs(φ_ZOA_2 - Portrait_mode['θ_sb_2']) < Portrait_mode['y_sb']/2:
            is_blocked = True
            attenuation = 30


# For non-self-blocking k = 1, …, 4, the blocking region in GCS
InH_scenario = {
    'φ_k': np.random.uniform(0,360),
    'x_k': np.random.uniform(15,45),
    'θ_k': 90,
    'y_k': np.random.uniform(5,15),
    'r': 2
}

UMi_UMa_RMa_scenarios = {
    'φ_k': np.random.uniform(0,360),
    'x_k': np.random.uniform(5,15),
    'θ_k': 90,
    'y_k': 5,
    'r': 10
}
status = 'UMi_UMa_RMa_scenarios'
if status == 'UMi_UMa_RMa_scenarios':
    φ_k = UMi_UMa_RMa_scenarios['φ_k']
    x_k = UMi_UMa_RMa_scenarios['x_k']
    θ_k = UMi_UMa_RMa_scenarios['θ_k']
    y_k = UMi_UMa_RMa_scenarios['y_k']
    r = UMi_UMa_RMa_scenarios['r']

if -y_k <θ_ZOA-θ_k and φ_ZOA-θ_k <= -y_k/2:
    if x_k/2 < φ_AOA-φ_k and φ_AOA-φ_k <= x_k:
        symbol_A1 = -1
        symbol_A2 = 1
        symbol_Z1 = 1
        symbol_Z2 = -1
    elif -x_k/2 < φ_AOA-φ_k and φ_AOA-φ_k <= x_k/2:
        symbol_A1 = 1
        symbol_A2 = 1
        symbol_Z1 = 1
        symbol_Z2 = -1        
    elif -x_k < φ_AOA-φ_k and φ_AOA-φ_k <= -x_k/2:
        symbol_A1 = 1
        symbol_A2 = -1
        symbol_Z1 = 1
        symbol_Z2 = -1
elif -y_k/2 <θ_ZOA-θ_k and φ_ZOA-θ_k <= y_k/2:
    if x_k/2 < φ_AOA-φ_k and φ_AOA-φ_k <= x_k:
        symbol_A1 = -1
        symbol_A2 = 1
        symbol_Z1 = 1
        symbol_Z2 = 1
    elif -x_k/2 < φ_AOA-φ_k and φ_AOA-φ_k <= x_k/2:
        symbol_A1 = 1
        symbol_A2 = 1
        symbol_Z1 = 1
        symbol_Z2 = 1        
    elif -x_k < φ_AOA-φ_k and φ_AOA-φ_k <= -x_k/2:
        symbol_A1 = 1
        symbol_A2 = -1
        symbol_Z1 = 1
        symbol_Z2 = 1
elif y_k/2 <θ_ZOA-θ_k and φ_ZOA-θ_k <= y_k:
    if x_k/2 < φ_AOA-φ_k and φ_AOA-φ_k <= x_k:
        symbol_A1 = -1
        symbol_A2 = 1
        symbol_Z1 = -1
        symbol_Z2 = 1
    elif -x_k/2 < φ_AOA-φ_k and φ_AOA-φ_k <= x_k/2:
        symbol_A1 = 1
        symbol_A2 = 1
        symbol_Z1 = -1
        symbol_Z2 = 1        
    elif -x_k < φ_AOA-φ_k and φ_AOA-φ_k <= -x_k/2:
        symbol_A1 = 1
        symbol_A2 = -1
        symbol_Z1 = -1
        symbol_Z2 = 1

if θ_k - y_k/2 <= θ and θ <= θ_k + y_k/2:
    if  φ_k - x_k/2 <= θ and θ <= φ_k + x_k/2:
        
        A1 = φ_AOA - (φ_k + x_k/2)
        F_A1 = 1/math.tan(symbol_A1*math.pi/2*math.sqrt(math.pi/lambda_*r*(1-math.cos(A1)-1)))
        A2 = φ_AOA - (φ_k - x_k/2)
        F_A1 = 1/math.tan(symbol_A2*math.pi/2*math.sqrt(math.pi/lambda_*r*(1-math.cos(A2)-1)))
        
        Z1 = θ_ZOA - (θ_k + y_k/2)
        F_Z1 = 1/math.tan(symbol_Z1*math.pi/2*math.sqrt(math.pi/lambda_*r*(1-math.cos(Z1)-1)))
        Z2 = θ_ZOA - (θ_k - y_k/2)
        F_Z2 = 1/math.tan(symbol_Z2*math.pi/2*math.sqrt(math.pi/lambda_*r*(1-math.cos(Z2)-1)))
                
        L_dB = -20*math.log10(1 - (F_A1 + F_A2)*(F_Z1 + F_Z2))
        is_blocked = True
    
# Spatial and temporal consistency of each blocker.
d_corr_UMi_LOS = 10
d_corr_UMi_NLOS = 10
d_corr_UMi_O2I = 5

d_corr_UMa_LOS = 10
d_corr_UMa_NLOS = 10
d_corr_UMa_O2I = 5

d_corr_RMa_LOS = 10
d_corr_RMa_NLOS = 10
d_corr_RMa_O2I = 5

d_corr_InH_LOS = 5
d_corr_InH_NLOS = 5

t_corr = d_corr/v  #v is the speed of the moving blocker.
R_datle_x_and_datle_t = math.exp(-abs(datle_x)/d_corr+abs(datle_t)/t_corr) #TODO


if __name__=='__main__':
    pass