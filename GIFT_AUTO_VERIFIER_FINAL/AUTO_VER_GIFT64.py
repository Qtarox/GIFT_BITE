import numpy as np
from VTools.TOOL import create_folder,is_strict_active_GIFT,is_in_active_dic
from CONS_MAT.GEN_L_MAT import create_GMat
from Preprocess.COMP_CHAR import comp_char
import config.config as config
from Preprocess.CHAR2DIC import load_dic, creat_dic_GIFT
from PROPOGATE.propogate import gen_dic_bit,get_refreshed_dics
from VTools.Visual import show_L_equ_GIFT3, show_linear_mat
# from TREE_SOLU.SearchTree import serach_var_tree
from TREE_SOLU.DFS_CC import serach_var_tree
from VTools.ModMat import prune_mat,get_linear
from GIFT_SHOW import show_cons_set2
import sys
sys.setrecursionlimit(10000)
DC=config.DC
round_num=config.round_num
file_path=config.file_path

# x_dic=load_dic(config.file_path+"act_x.json")
# y_dic=load_dic(config.file_path+"act_y.json")

Sbox=config.Sbox

def prune_mat1(G_mat,active_bit):
    print(np.shape(G_mat))
    Gmat=G_mat[:,:256*(round_num+1)].copy()# prune keys
    P3=[]
    for i in range(np.shape(Gmat)[0]):
        for j in range(256*(round_num+1)):
            if(str(j) in active_bit):
                # print(str(j)+" is active")
                Gmat[i][j]=0

    return Gmat
def prune_mat4(G_mat,active_bit):
    print(np.shape(G_mat))
    Gmat=G_mat.copy()# prune keys
    P3=[]
    for i in range(np.shape(Gmat)[0]):
        for j in range(256*(round_num+1)):
            if(str(j) in active_bit):
                # print(str(j)+" is active")
                Gmat[i][j]=0

    return Gmat
def prune_mat2(G_mat,active_bit):
    print(np.shape(G_mat))
    Gmat=G_mat.copy()# prune keys
    P3=[]
    for i in range(np.shape(Gmat)[0]):
        for j in range(256*(round_num+1)):
            ind=j%256
            if(ind<192 and (ind%12)>3):
                Gmat[i][j]=0
            if(str(j) in active_bit):
                # print(str(j)+" is active")
                Gmat[i][j]=0       

    return Gmat

def prune_mat3(G_mat,active_bit):
    print(np.shape(G_mat))
    Gmat=G_mat.copy()# prune keys
    P3=[]
    for i in range(np.shape(Gmat)[0]):
        for j in range(256*(round_num+1)):
            ind=j%256
            if(ind<192 and (ind%12)>3 and Gmat[i][j]==1):
                Gmat[i][:]=0
                continue
            if(str(j) in active_bit):
                # print(str(j)+" is active")
                Gmat[i][j]=0

            

    return Gmat
def valid_cons(ll,nl,Gmat):
    v_l=[]
    v_nl=[]
    for i_lst in ll:
        i=i_lst[0]
        if(i>64*round_num):
            continue
        tmp_equ=Gmat[i]
        for j in range(256*(round_num+1),np.shape(tmp_equ)[0]):
            if(tmp_equ[j]>0):
                v_l.append(i)
                break
    for n_lst in nl:
        flg=False
        for equ in n_lst:
            for j in range(256*(round_num+1),np.shape(G_mat[equ])[0]):
                if(G_mat[equ][j]>0):
                    flg=True
                    break
        if(flg):
            v_nl.append(n_lst.copy())
        
    return v_l,v_nl

if __name__=="__main__":
    # 1. Get the full differential path
    # U=[]
    # V=[]
    # trail=comp_char2(DC,U,V,0)
    
    # print(trail)

    trail=DC
    trail=comp_char(DC,0)
    # 2. create the active x, y list
    create_folder(file_path)
    creat_dic_GIFT(file_path,trail)
    
    x_dic=load_dic(config.file_path+"act_x.json")
    y_dic=load_dic(config.file_path+"act_y.json")
    get_refreshed_dics(x_dic,y_dic)
    x_dic=load_dic(config.file_path+"new_x.json")
    y_dic=load_dic(config.file_path+"new_y.json")
    # print("ok",x_dic)
    #TODO: propogate all bits and regenerate the x_dic and y_dic 
    gen_dic_bit(x_dic,y_dic)
    active_bit_dic=load_dic(config.file_path+"act_bit.json")
    print(len(active_bit_dic))
    # 3. create the CONS_MAT
    # 3.1 Create Linear MAT_PART 1 FROM LINEAR EQUATIONS
    # 3.2 MOST CRITICAL!! Create part 2, bits constraints equation from the ANF equations after propagation:\
    #  More details to consider, what if we dont propagate first? What kind of results will we get?
    # 3.3 Create Linear Mat_Part 3 from active x, y lists

    #================================#
    G_mat=create_GMat(file_path)
    Linear_var_mat=get_linear(G_mat)
    show_L_equ_GIFT3(G_mat)
    
    pmat=prune_mat1(G_mat,active_bit_dic)
    p2=prune_mat4(G_mat,active_bit_dic)
    p3=prune_mat2(G_mat,active_bit_dic)
    np.save(file_path+"GIFT_PMAT_full.npy",p2)
    np.save(file_path+"GIFT_LMAT.npy",p3)
    
    test_lst=[68,70,100,101,102,708,68,740,656,658,664,666]
    # G_test=G_mat[test_lst, :]
    # p_test=prune_mat1(G_test,active_bit_dic)
    # # 
    # np.save(file_path+'test_mat.npy', p_test)
    # print(np.shape(Linear_var_mat))
    
    print(np.shape(Linear_var_mat))
    show_linear_mat(Linear_var_mat)
    
    np.save(file_path+"Linear_GMAT.npy",Linear_var_mat)

    print(np.shape(pmat), round_num)
    ll,nl,garbage=serach_var_tree(pmat)
    # ll=[]
    # nl= [[19], [27], [42], [51], [59], [68, 272, 274, 102, 326, 70, 282, 280, 100, 356], [71], [87], [103], [119]]
    print("linear cons: ",ll)
    print("non linear cons: ",nl)
    #================================#

    v_l,v_nl=valid_cons(ll,nl,G_mat)
    print("valid linear cons: ",v_l)
    print("valid nonlinear cons: ",v_nl)

    #===================================#
    #         show constraint           #
    cnt=0
    for i in v_l:
        print("the "+str(cnt)+" equation set is:")
        show_cons_set2(G_mat,[i])
        cnt+=1
    for n_lst in v_nl:
        print("the "+str(cnt)+" equation set is:")
        show_cons_set2(G_mat,n_lst)
        cnt+=1
