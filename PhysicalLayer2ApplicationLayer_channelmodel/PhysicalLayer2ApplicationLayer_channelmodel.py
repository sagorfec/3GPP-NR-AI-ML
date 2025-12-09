#!/usr/bin/env python
# -*- encoding: utf-8 -*-

#Latency time and PRR(Packet Reception Ratio) will be the ultimate goals.


import numpy as np
import math
import cmath
import random
import operator


c = 3.0*100000000 # speed of the llght







def get_Numerologies(μ):
    N_slot_symbol = 14                 
    N_frame_μ_slot = 10*math.pow(2,μ)    
    N_subframe_μ_slot = 1*math.pow(2,μ)   
    
    delt_f = math.pow(2,μ)*15            
    slot_time = 1/delt_f                
    return N_slot_symbol,N_frame_μ_slot,N_subframe_μ_slot,delt_f



def Wireless_Resource_Configure():
    
    
    
    pass 



def Latency_time_Calculate (now_time,TTI,SDS,slot_time,tx_time):
    circulation = int(now_time/TTI) + 1   
    wait_to_send_time = int(tx_time)%TTI 
    
    
    latency_for_SDS = 2 * slot_time 
    
    
    latency_time = wait_to_send_time + latency_for_SDS + 1
    return latency_time

def Latency_time_Calculate_2 (now_time,TTI,SDS,slot_time,tx_time, wireless_resource_condition, ):
    circulation = int(now_time/TTI) + 1   
    wait_to_send_time = int(tx_time)%TTI  
    
    
    latency_for_SDS = 2 * slot_time   
    
    
    latency_time = wait_to_send_time + latency_for_SDS + 1
    return latency_time
 
 
def get_wireless_resource_condition(UE_num, now_time,TTI, resource_configuration):  
    wireless_resource_condition = []
    for i in range(UE_num):
        generate_time = random.uniform(0,TTI)
        PHY_packet_size = random.random(200,30000)
        level = random.random(1,3)
        
        PHY_packet_id = i*10000 + now_time 
        wireless_resource_condition.append({'UE_id':i+1,'level':level, 'generate_time':generate_time, 'PHY_packet_id':PHY_packet_id,'PHY_packet_size':PHY_packet_size})
    
    return wireless_resource_condition
    
    
def wireless_resource_configuration(total_resources,UE_num,base_single_resource_size):  
    resource_configuration = []
    for i in range(UE_num):
        average_single_resource = total_resources/UE_num
        if base_single_resource_size < average_single_resource:
            resources_acquired = base_single_resource_size
            resource_configuration.append({'id':i, 'resources_acquired':resources_acquired})
        else:
            resources_acquired = average_single_resource
            resource_configuration.append({'id':i, 'resources_acquired':resources_acquired})
    return resource_configuration 
   

def PRR_Calculate(Antenna_recv_threshold_value,Antenna_send_power_value,Antenna_send_gain,Antenna_recv_gain,fast_fading_model_vaule):   #2023 10 11
    if Antenna_send_power_value + Antenna_send_gain + Antenna_recv_gain + fast_fading_model_vaule>Antenna_recv_threshold_value:
        PRR = 1
    else:
        PRR = 0

    return PRR




#Note:	The LOS probability is derived with assuming antenna heights of 3m for indoor, 10m for UMi, and 25m for UMa
    
    

if __name__=='__main__':
    SDS = 30        
    TTI = 1        
    
    
    
    Antenna_recv_threshold_value = -65      
    Antenna_send_power_value = 30        
    Antenna_send_gain = 6                   
    Antenna_recv_gain = 0                  
    
    
    
    

    UE_num = 20     
    modulation_type = '256_QAM'     
    modulation_result = {'128_QAM':4, '256_QAM':8}
    total_resources = 10000 * modulation_result['256_QAM']    #
    base_single_resource_size = 30000   

    result = [] 
    fast_fading_model_vaule = result
    Latency_time_Calculate_2()
    PRR_Calculate(Antenna_recv_threshold_value,Antenna_send_power_value,Antenna_send_gain,Antenna_recv_gain,fast_fading_model_vaule)
    
    current_send_resources_zise = []      
    current_resources_left = []           
    current_PHY_packet_left_to_send = []   
    total_PHY_packet_sent = []           
    
    for i in range(1000): 
        now_time = i
        resource_configuration = wireless_resource_configuration(total_resources, UE_num, base_single_resource_size)
        wireless_resource_condition = get_wireless_resource_condition(UE_num, now_time, TTI, resource_configuration)
        total_PHY_packet_size = 0
        

        
        current_send_resources_zise.append(0)          
        current_resources_left.append(80000)            
        current_PHY_packet_left_to_send.append(0)     
        
        wireless_resource_condition  = wireless_resource_condition + current_PHY_packet_left_to_send  
        sorted(wireless_resource_condition, key = operator.itemgetter('level'))    
        #{'UE_id':i+1,'level':level, 'generate_time':generate_time, 'PHY_packet_id':PHY_packet_id,'PHY_packet_size':PHY_packet_size}
        PHY_packet_size_list = []
        PHY_packet_size_accumulation = []
        
        # 依次累加当前时刻的各 UE 的 PHY_packet_size
        for i in range(len(wireless_resource_condition)):     
            PHY_packet_size_list.append(wireless_resource_condition[i]['PHY_packet_size'])
        for i in range(len(PHY_packet_size_list)): 
            PHY_packet_size_accumulation.append(sum(PHY_packet_size_list[:i]))
            
        # for UE_attributes in wireless_resource_condition: 
        #     total_PHY_packet_size += UE_attributes['PHY_packet_size']
        for i in range(len(PHY_packet_size_accumulation)): 
            if PHY_packet_size_accumulation[i] > total_resources:
                current_PHY_packet_left_to_send.append(wireless_resource_condition[i])
            else:
                PHY_packet_size_accumulation[i]['send_time'] = i
                total_PHY_packet_sent.append(PHY_packet_size_accumulation[i])          
                
            
            

    

