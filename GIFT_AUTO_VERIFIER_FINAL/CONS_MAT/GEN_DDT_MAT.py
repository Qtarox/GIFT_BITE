import numpy as np
import config.config as config
from VTools.TOOL import is_strict_active_GIFT
from Preprocess.CHAR2DIC import load_dic
from VTools.Visual import show_L_equ_GIFT2
np.set_printoptions(linewidth=400)
np.set_printoptions(threshold=np.inf)

round_num=config.round_num
x_dic=load_dic(config.file_path+"act_x.json")
y_dic=load_dic(config.file_path+"act_y.json")

def get_para(key):
    rn=''
    ind=''
    cnt=0
    rn_flg=False
    ind_flg=False
    for i in range(len(key)):
        if(ind_flg):
            if(key[i]!=''):
                ind=ind+key[i]
        if(rn_flg):
            if(key[i]!='_'):
                rn=rn+key[i]
            else:
                rn_flg=False
                ind_flg=True
        if(key[i]=='_' and cnt==0):
            rn_flg=True
            cnt=1

    return int(rn),int(ind)
# 0011, 0101, 1001, 1111
def find_cons(ddt_list,cons_num):# given a XDDT or YDDT (like [8,13]), print the linear equations in list form
    cnt=0
    res=[]
    ind_l0=[[0],[1],[2],[3]]
    ind_l1=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]
    ind_l2=[[0,1,2],[0,1,3],[0,2,3],[1,2,3]]

    list_1bit=[]
    for i in range(len(ind_l0)):
        #check bit ind_l0
        bit_ind0=ind_l0[i][0]
        flg=True
        for j in range(len(ddt_list)):
            if(j==0):
                tmp_rec=num_bit(ddt_list[j],bit_ind0)
            else:
                if(tmp_rec!=num_bit(ddt_list[j],bit_ind0)):
                    flg=False
                    break
        if(flg):
            list_1bit.append(bit_ind0)
            tmp_res=[]
            tmp_res.append(bit_ind0)
            res.append(tmp_res.copy())
            cnt=cnt+1

    if(cnt == cons_num):
        return res
    for i2 in range(len(ind_l1)):
        flg2=True
        for u in list_1bit:
            if(u in ind_l1[i2]):
                flg2=False
                break
        if(flg2==False):
            continue
        
        bit_ind0=ind_l1[i2][0]
        bit_ind1=ind_l1[i2][1]
        flg=True
        for j in range(len(ddt_list)):
            if(j==0):
                tmp_rec=num_bit(ddt_list[j],bit_ind0)^num_bit(ddt_list[j],bit_ind1)
            else:
                if(tmp_rec!=(num_bit(ddt_list[j],bit_ind0)^num_bit(ddt_list[j],bit_ind1))):
                    flg=False
                    break   
        if(flg):
            tmp_res=[]
            tmp_res.append(bit_ind0)  
            tmp_res.append(bit_ind1)   
            res.append(tmp_res.copy())
            cnt=cnt+1  
        if(cnt== cons_num):
            return res 
    if(cnt== cons_num):
        return res 
    for i3 in range(len(ind_l2)):
        flg3=True
        for u in list_1bit:
            if(u in ind_l2[i3]):
                flg3=False
                break
        if(flg3==False):
            continue
        print("ok")
        bit_ind0=ind_l2[i3][0]
        bit_ind1=ind_l2[i3][1]
        bit_ind2=ind_l2[i3][2]
        flg=True
        for j in range(len(ddt_list)):
            if(j==0):
                tmp_rec=(num_bit(ddt_list[j],bit_ind0)^num_bit(ddt_list[j],bit_ind1))^num_bit(ddt_list[j],bit_ind2)
            else:
                if(tmp_rec!=(num_bit(ddt_list[j],bit_ind0)^num_bit(ddt_list[j],bit_ind1))^num_bit(ddt_list[j],bit_ind2)):
                    flg=False
                    break   
        if(flg):
            tmp_res=[]
            tmp_res.append(bit_ind0)  
            tmp_res.append(bit_ind1)   
            tmp_res.append(bit_ind2) 
            res.append(tmp_res.copy())
            cnt=cnt+1  
        if(cnt== cons_num):
            return res 

    if(cnt == cons_num):
        
        return res       


def num_bit(val,ind):
    tmp=val//(2**ind)
    tmp=tmp%2
    return tmp

def DDT_MAT():
    x_dic=load_dic(config.file_path+"act_x.json")
    y_dic=load_dic(config.file_path+"act_y.json")
    sum=0
    for key in x_dic:
        rn_x,ind_x=get_para(key)

        tmp_len=len(x_dic[key])
        num=np.log2(16//tmp_len)
        sum=sum+num
    for key in y_dic:
        rn_y,ind_y=get_para(key)

        tmp_len=len(y_dic[key])
        num=np.log2(16//tmp_len)
        sum=sum+num
    sum=int(sum)
    print(sum)
    DDT_mat=np.zeros((sum,288*(round_num+1)),dtype=int)
    equ3_cnt=0
    for key in x_dic:
        rn_x,ind_x=get_para(key)

        tmp_len=len(x_dic[key])
        cons_num=np.log2(16//tmp_len)
        lcons_list=find_cons(x_dic[key],cons_num)
        x_base_ind=(rn_x)*256+ind_x*12
        print(x_dic[key])
        for l in range(len(lcons_list)):
            for bit_cons in lcons_list[l]:
                DDT_mat[equ3_cnt][x_base_ind+bit_cons]=1
            equ3_cnt=equ3_cnt+1
    for key in y_dic:
        rn_y,ind_y=get_para(key)

        tmp_len=len(y_dic[key])
        cons_num=np.log2(16//tmp_len)
        # print(y_dic[key])
        lcons_list=find_cons(y_dic[key],cons_num)
        # print("lcons: ",lcons_list)
        y_base_ind=(rn_y)*256+192+ind_y*4
        for l in range(len(lcons_list)):
            for bit_cons in lcons_list[l]:
                DDT_mat[equ3_cnt][y_base_ind+bit_cons]=1
            equ3_cnt=equ3_cnt+1
    return DDT_mat

if __name__=="__main__":
    mat3=DDT_MAT()
    # show_L_equ_GIFT(mat3)
    