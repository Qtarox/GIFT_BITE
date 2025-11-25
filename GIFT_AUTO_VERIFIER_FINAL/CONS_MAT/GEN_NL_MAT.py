import numpy as np
import config.config as config
from VTools.TOOL import is_strict_active_GIFT,x_info,x_info2
from VTools.Visual import show_L_equ_GIFT4
from Preprocess.CHAR2DIC import load_dic
from CONS_MAT.ANF_equ_new import get_4ANF
np.set_printoptions(linewidth=400)
np.set_printoptions(threshold=np.inf)

round_num=config.round_num
x_dic=load_dic(config.file_path+"new_x.json")
y_dic=load_dic(config.file_path+"new_y.json")
active_bit_dic=load_dic(config.file_path+"act_bit.json")
Add_list=[[0],[1],[2],[3],[0,1],[0,2],[0,3],[1,2],[1,3],[2,3],[0,1,2],[0,1,3],[0,2,3],[1,2,3],[0,1,2,3]]

def gen_nl_mat():
    SB_num=16*(round_num+1)#total number of SBox of round_num rounds
    NL_mat=np.zeros((4*SB_num,(288)*(round_num+1)),dtype=int)
    
    for i in range(SB_num):# do the procedure one SBox by one Sbox
        rn=i//16
        SBind=i%16
        x=[]
        try:
            info_list=x_info2(rn,SBind,active_bit_dic,x_dic)
            x=x_dic['x_'+str(rn)+'_'+str(SBind)]
            # print()
            # print("SBOX_"+str(rn)+"_"+str(SBind),info_list)
            
        except KeyError:
            info_list=[-1,-1,-1,-1]
        print('x_'+str(rn)+'_'+str(SBind))
        print(info_list)

        ANF_list=get_4ANF(info_list,x)# LIST includes [active x bits and nonlinear x bits], length is 12
        # if('x_'+str(rn)+'_'+str(SBind) in x_dic):      
        print("ANF LIST: ")
        print(ANF_list)
        print("============================================")
        for equ_ind in range(len(ANF_list)):
            equ_ind_list=ANF_list[equ_ind]
            # y_ind_list=equ_ind_list[0]
            # x_ind_list=equ_ind_list[1]
            x_ind_base=(rn)*128+SBind*4
            y_ind_base=(rn)*128+64+SBind*4
            x_nl_base=128*(round_num+1)+SBind*8
            if(str(y_ind_base+equ_ind) not in active_bit_dic):#write y bit
                NL_mat[equ_ind+i*4][y_ind_base+equ_ind]=1
            for x_ind in range(len(equ_ind_list)):# write x bit
                if(x_ind<4):#linear
                    NL_mat[equ_ind+i*4][x_ind_base+x_ind]=equ_ind_list[x_ind]
                else:
                    NL_mat[equ_ind+i*4][x_nl_base+x_ind]=equ_ind_list[x_ind]
        # else:# we have no information about x cells


            
    return NL_mat

if __name__=="__main__":
    NL_mat=gen_nl_mat()
    show_L_equ_GIFT4(NL_mat)
    