import numpy as np
from CONS_MAT.GEN_L_MAT import linear_mat
import config.config as config
import json
from Preprocess.CHAR2DIC import load_dic
from VTools.TOOL import is_strict_active_GIFT, get_bit_val
from VTools.Visual import show_L_equ_GIFT
from Preprocess.CHAR2DIC import save_dic
round_num=config.round_num
file_path=config.file_path
Sbox=config.Sbox
inv_Sbox=config.inv_Sbox
# this code generate the list of active bits and their value in the form of dictionary: {ind1:0,ind2:1,ind3:1,...,ind1000:0}
# we first get the bit value from the x_dic and y_dic, using calculate_active_bits
# then we propoagate the bits using the linear mat
def calculate_active_bits(x_dic,y_dic):#calculate the active bits accoring to x_dic and y_dic
    ind_lim=(round_num+1)*128
    dic_active_var={}
    for i in range(ind_lim):
        if(is_strict_active_GIFT(i,x_dic,y_dic)):
            rn=i//128
            ind=i%128
            if(ind>=64):# is y
                tmp_str='y_'+str(rn)+'_'+str((ind-64)//4)
                tmp_l=y_dic[tmp_str]
                dic_active_var[i]=get_bit_val(tmp_l,ind%4) 
            elif(ind<64):# is x variable
                tmp_str='x_'+str(rn)+'_'+str(ind//4)
                tmp_l=x_dic[tmp_str]
                dic_active_var[i]=get_bit_val(tmp_l,ind%4)        
    return dic_active_var


def get_constant(round):
    c_l=[0x01,0x03,0x07,0x0F,0x1F,0x3E,0x3D,0x3B,0x37,0x2F,0x1E,0x3C,0x39,0x33,0x27,0x0E]
    c_bits=[]
    cons_var=c_l[round%16]
    for i in range(6):
        c_bits.append(cons_var%2)
        cons_var=cons_var//2
    return c_bits.copy()


def propogate_linear(dic_var):
    tmp_dic=dic_var.copy()
    l_mat=linear_mat()
    ind2add_cnst=[3,7,11,15,19,23]
    for i in range(np.shape(l_mat)[0]):
        rn=i//64
        c_bits=get_constant(rn)
        tmp_var=[]
        know_var=[]
        for j in range(np.shape(l_mat)[1]):
            if(l_mat[i][j]==1):
                if(j not in dic_var):
                    tmp_var.append(j)
                else:
                    know_var.append(j)
        if(len(tmp_var)==1 and len(know_var)==1): #if only one unkown element
            var_ind=tmp_var[0]
            var_ind2=know_var[0]
            if(var_ind%128<64): #var_ind is x
                tmp_ind=var_ind%128
            else:
                tmp_ind=var_ind%128
            if((tmp_ind in ind2add_cnst) or tmp_ind==63):
                # print("indexs: ", var_ind, var_ind2)
                if(tmp_ind==63):
                    if(tmp_var[0]<(round_num)*128):
                        tmp_dic[tmp_var[0]]=tmp_dic[know_var[0]]^1
                else:
                    for index1 in range(len(c_bits)):
                        if(tmp_ind==ind2add_cnst[index1]):
                            break
                    if(tmp_var[0]<(round_num)*128):
                        tmp_dic[tmp_var[0]]=tmp_dic[know_var[0]]^c_bits[index1]
                    # print(c_bits[index1],index1,c_bits)
                    # show_L_equ_GIFT(l_mat[i].reshape(1,-1))
            else:
                if(tmp_var[0]<(round_num)*128):
                    tmp_dic[tmp_var[0]]=tmp_dic[know_var[0]]
            # show_L_equ_GIFT(l_mat[i].reshape(1,-1))
    return tmp_dic

def get_val_list(list1):
    tmp=[i for i in range(16)]
    # base_sum=0
    l2=[]
    for i in range(len(list1)):
        
        if(list1[i]!=-1):
            for val in tmp:
                if((val//(2**i))%2==list1[i]):
                    l2.append(val)
            tmp=l2.copy()
            l2=[]
    return tmp



def gen_dic_bit(x_dic,y_dic):
    dic1=calculate_active_bits(x_dic,y_dic)
    dic2=propogate_linear(dic1)# propogate along the linear route
    file_x= file_path+"act_bit.json"
    with open(file_x, 'w') as json_file1:
        # Redirect the standard output to the file
        json.dump(dic2, json_file1)

def dics_update(ind_active_dic):
    dic2=ind_active_dic
    new_x={}
    new_y={}
    for SB_ind in range(16*round_num):
        x_list=[-1,-1,-1,-1] # record x bits
        y_list=[-1,-1,-1,-1] # record y bits
        tmp_rn=SB_ind//16 # the SBOX cell round
        tmp_ind=SB_ind%16 # the SBOX index
        for i in range(4):
            # 1. check x input
            x_bit_ind=tmp_rn*128+tmp_ind*4+i
            y_bit_ind=tmp_rn*128+64+tmp_ind*4+i
            if(x_bit_ind in dic2):
                x_list[i]=dic2[x_bit_ind]
            if(y_bit_ind in dic2):
                y_list[i]=dic2[y_bit_ind]
        x_str='x_'+str(tmp_rn)+'_'+str(tmp_ind)
        y_str='y_'+str(tmp_rn)+'_'+str(tmp_ind)
        if(x_list!=[-1,-1,-1,-1] or y_list!=[-1,-1,-1,-1]):
            # print("adding new")
            x_val=get_val_list(x_list)
            y_val=get_val_list(y_list)
            map_y=S_MAP(x_val,Sbox)
            map_x=S_MAP(y_val,inv_Sbox)
            x_val=joint_list(x_val,map_x)
            y_val=joint_list(y_val,map_y)
            #TODO: get the joint of lists
            new_x[x_str]=x_val.copy()
            new_y[y_str]=y_val.copy()
    
    save_dic(file_path+"new_x.json",new_x)
    save_dic(file_path+"new_y.json",new_y)
    return new_x, new_y

def get_refreshed_dics(x_dic,y_dic):
    dic1=calculate_active_bits(x_dic,y_dic)
    print("active_bit dic: ",dic1)
    dic2=propogate_linear(dic1)# propogate along the linear route
    print("dic2:",dic2)
    # print(dic2)
    len2=len(dic2)
    len1=len(dic1)
    print(len2)
    print(len1)
    cnt=0
    while(len2>len1):
        print("iteration no.: ",cnt)
        cnt=cnt+1
        new_x,new_y=dics_update(dic2)
        # new_x=load_dic(config.file_path+"new_x.json")
        # new_y=load_dic(config.file_path+"new_y.json")
        dic1=calculate_active_bits(new_x,new_y)
        # print(dic1)
        dic2=propogate_linear(dic1)
        len2=len(dic2)
        len1=len(dic1)
        print(len2)
        print(len1)
        check_diff(dic2,dic1)
        # break
    return new_x, new_y

def check_diff(dic1,dic2):
    for i in dic1:
        if(i not in dic2):
            print("difference:", i,": ",dic1[i])

def joint_list(x_val,map_x):
    res=[]
    for  i in x_val:
        if(i in map_x):
            res.append(i)
    return res.copy()   


def S_MAP(var_list, mapping):
    res=[]
    for i in var_list:
        try:
            res.append(mapping[i])
        except IndexError:
            print("list ind: ",i)
    return res.copy()





if __name__=="__main__":
    x_dic=load_dic(config.file_path+"act_x.json")
    y_dic=load_dic(config.file_path+"act_y.json")
    new_x,new_y=get_refreshed_dics(x_dic,y_dic)
    print(new_x)
    print(new_y)
    # gen_dic_bit(x_dic,y_dic)