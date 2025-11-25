import numpy as np
import config.config as config
from VTools.TOOL import is_strict_active_GIFT
from Preprocess.CHAR2DIC import load_dic
from CONS_MAT.GEN_DDT_MAT import DDT_MAT
from CONS_MAT.GEN_NL_MAT import gen_nl_mat
from VTools.Visual import show_L_equ_GIFT,show_L_equ_GIFT2,show_L_equ_GIFT4
np.set_printoptions(linewidth=400)
np.set_printoptions(threshold=np.inf)
file_path=config.file_path
round_num=config.round_num
x_dic=load_dic(config.file_path+"act_x.json")
y_dic=load_dic(config.file_path+"act_y.json")

Sbox=[1,10, 4, 12, 6, 15, 3, 9, 2, 13, 12, 7, 5, 0, 8, 14]

#################################### MAPPING AND KEY-SCHEDULE #####################################################
def map_array():
    MAP=[]
    for i in range(64):
        map_i=4*(i//16)+16*((3*((i%16)//4)+i%4)%4)+i%4
        MAP.append(map_i)
    P_MAP=np.array(MAP)
    revP_MAP=np.zeros(np.shape(P_MAP),dtype=int)
    for i in range(64):
        revP_MAP[P_MAP[i]]=i
    return P_MAP,revP_MAP

def key_schedule(rn):
    l6=[12,13,14,15,0,1,2,3,4,5,6,7,8,9,10,11]
    l7=[18,19,20,21,22,23,24,25,26,27,28,29,30,31,16,17]
    MAP_key=[]
    for i in range(96):
        MAP_key.append(32+i)
    for i in range(16):
        MAP_key.append(l6[i])
    for i in range(16):
        MAP_key.append(l7[i])
    # print(MAP_key)
    Tmp_Key=list(range(128))
    Tmp_Key2=list(range(128))
    for i in range(rn):
        Tmp_Key2=Tmp_Key.copy()
        for j in range(128):
            Tmp_Key2[j]=Tmp_Key[MAP_key[j]]
        Tmp_Key=Tmp_Key2.copy()
    print(Tmp_Key)
    U=Tmp_Key2[16:32]
    V=Tmp_Key2[0:16]
    return U,V

def key_sch_mat(gmat):# reform the gmat into key schedule
    G_mat=np.zeros((np.shape(gmat)[0],256*(round_num+1)+128),dtype=int)
    for i in range(np.shape(G_mat)[0]):
        for j in range(np.shape(gmat)[1]):
            if(gmat[i][j]==1):
                if(j<256*(round_num+1)):
                    G_mat[i][j]=1
                else:
                    key=j-256*(round_num+1)
                    k_rn=key//32
                    k_ind=key%32
                    U,V=key_schedule(k_rn)
                    if(k_ind%2==0):
                        G_mat[i][256*(round_num+1)+V[k_ind//2]]=1
                    else:
                        G_mat[i][256*(round_num+1)+U[k_ind//2]]=1
    return G_mat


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
#################### GENERATE THE FRAMEWORK FOR MAT & FILL IN THE FIRST PART ##################################
# 1st part of the matrix
# to represent the linear mat for GIFT-64
# in a bitwise manner, first 256*roundnum
# bits are used for x_i_(r+1) and y_i_r ,
# last 32*roundnum bits are for subkeys.
# Total size: [64*roundnum][160*roundnum]

#2nd part should be 15*SB_NUM(MOST CRITICAL)

#for each 288 bits in a row, the order is: first 128*(round_num+1), (64 x and 64 y)*(round_num+1), second 128*(round_num+1) used to store the nonlinear components
# the last 32*(round_num+1) used to store the 32 round keys
def gen_Linear_Mat(round_num,revP_MAP):
    L_mat=np.zeros((64*(round_num),256*(round_num+1)+32*(round_num+1)),dtype=int)
    for i in range(np.shape(L_mat)[0]):
        round=i//64
        ind=i%64# original ind of x
        ind_x=ind      
        L_mat[i][(round+1)*128+ind_x]=1#x_r_i
        L_mat[i][round*128+64+revP_MAP[ind_x]]=1 #y_(r-1)_j
        if((ind%4)<2):
            k_ind=(ind//4)*2+ind%4
            # print(round_num,round,k_ind)
            L_mat[i][256*(round_num+1)+32*round+k_ind]=1
    # print(L_mat)
    return L_mat
def assemble_3blk(blk1,blk2,blk3):
    len1=np.shape(blk1)[0]
    len2=np.shape(blk2)[0]
    len3=np.shape(blk3)[0]
    res=np.zeros((len1+len2+len3,np.shape(blk1)[1]),dtype=int)
    for i in range(np.shape(res)[0]):
        if(i<len1):
            res[i]=blk1[i]
        elif(i<len2+len1):
            res[i]=blk2[i-len1]
        else:
            res[i]=blk3[i-len1-len2]
    return res

def assemble_2blk(blk1,blk2):
    len1=np.shape(blk1)[0]
    len2=np.shape(blk2)[0]
    res=np.zeros((len1+len2,np.shape(blk1)[1]),dtype=int)
    for i in range(np.shape(res)[0]):
        if(i<len1):
            res[i]=blk1[i]
        elif(i<len2+len1):
            res[i]=blk2[i-len1]
    return res
def linear_mat():
    P_MAP,revP_MAP=map_array()
    blk1=gen_Linear_Mat(round_num,revP_MAP)
    return blk1

def create_GMat(file_path):
    P_MAP,revP_MAP=map_array()
    # print(P_MAP)
    # print(revP_MAP)
    blk1=gen_Linear_Mat(round_num,revP_MAP)
    show_L_equ_GIFT4(key_sch_mat(blk1))
    blk2=gen_nl_mat()
    # blk3=DDT_MAT()
    res=assemble_2blk(blk1,blk2)
    # res=assemble_3blk(blk1,blk2,blk3)
    G_mat=key_sch_mat(res)
    np.save(file_path+"GIFT_GMAT.npy",G_mat)
    
    return G_mat

if __name__=="__main__":
    create_GMat(file_path)
    # show_L_equ_GIFT3(blk)
    # key_schedule(6)