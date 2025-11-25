import numpy as np
from Preprocess.CHAR2DIC import *
import config.config as config
x_dic1=load_dic(config.file_path+"act_x.json")
y_dic1=load_dic(config.file_path+"act_y.json")
active_bit_dic=load_dic(config.file_path+"act_bit.json")
import os

# Define the name of the new folder

def create_folder(pth):
# Create the new folder if it doesn't already exist
    if not os.path.exists(pth):
        os.makedirs(pth)
    # Verify if the folder has been created
    os.path.exists(pth)

def is_in_active_dic(num,active_bit_dic):
    
    if(str(num) in active_bit_dic):
        return True
    else:
        return False

def is_strict_active_GIFT(num,x_dic=x_dic1,y_dic=y_dic1):#INPUT var(num): column index only consider x and y variables, bitwise
    rn=num//128
    ind=num%128

    if(ind<64):#is x
        x_ind=ind//4 #cell's ind, [0,15]
        bit_ind=ind%4
        x_rn=rn
        # print(x_dic)
        # print("ok")
        if(("x_"+str(x_rn)+"_"+str(x_ind)) in x_dic):
            
            x_list=x_dic["x_"+str(x_rn)+"_"+str(x_ind)]
            if(is_bit_active(x_list,bit_ind)):
                return True
            else:
                return False
            # print("x_"+str(x_rn)+"_"+str(ind))
        else:
            return False
    elif(ind>=64):
        y_rn=rn
        bit_ind=(ind-64)%4
        y_ind=(ind-64)//4
        if(("y_"+str(y_rn)+"_"+str(y_ind)) in y_dic):
            y_list=y_dic["y_"+str(y_rn)+"_"+str(y_ind)]
            # print("y_"+str(y_rn)+"_"+str(y_ind))
            if(is_bit_active(y_list,bit_ind)):
                return True
            else:
                return False
        else:
            return False

def is_bit_active(x_list,bit_ind):
    sum=0
    for i in x_list:
        tmp=i//(2**bit_ind)
        b=tmp%2
        sum=sum+b
    if(sum==0 or sum==len(x_list)):
        return True
    return False
def get_bit_val(list_t, ind):
    # print(list_t)
    ele=list_t[0]
    ele=ele//(2**ind)
    bit=ele%2
    return bit
def x_info2(rn, SB_ind,active_dic,x_dic):
    X_list=[-1,-1,-1,-1]
    strt_ind=rn*128+SB_ind*4
    for i in range(4):
        tmp_x_ind=strt_ind+i
        try:
            value=active_dic[str(tmp_x_ind)]
            # print(tmp_x_ind)
            X_list[i]=value
        except:
            # print(tmp_x_ind)
            pass
    try:
        x_lst=x_dic["x_"+str(rn)+"_"+str(SB_ind)]
        print()
        print(x_lst)
        for i in range(4):
            for j in range(i+1,4):
                eq_flg=0
                neq_flg=0
                for x in x_lst:
                    x_val=int(x)
                    bit_i=(x_val>>i)&1
                    bit_j=(x_val>>j)&1
                    if(bit_i==bit_j):
                        eq_flg+=1
                    if(bit_i!=bit_j):
                        neq_flg+=1
                if(eq_flg==len(x_lst)):
                    if(X_list[i]==-1):
                        X_list[i]=2
                        X_list[j]=2
                    elif(X_list[j]==-1):
                        X_list[j]=X_list[i]
                if(neq_flg==len(x_lst)):
                    if(X_list[i]==-1):
                        X_list[i]=2
                        X_list[j]=X_list[i]^1
                    elif(X_list[j]==-1):
                        X_list[j]=X_list[i]^1   
    except:
        pass     

    return X_list.copy()

def x_info(x_list):
    res=[]
    for i in range(4):
       tmp_bit=(x_list[0]//(2**i))%2
       flg=True
       for x in x_list:
            if(tmp_bit==(x//(2**i))%2):
                pass
            else:
                res.append(-1)
                flg=False
                break
       if(flg):
           res.append(tmp_bit)
    return res

if __name__=="__main__":
    x_l=[8,13]
    print(x_info(x_l))