import config.config as config
import numpy as np
from VTools.Visual import show_L_equ_GIFT4, show_linear_mat
file_pth=config.file_path
round_num=config.round_num

#     [x0,x1,x2,x3,x0x1,x0x2,x0x3,x1x2,x1x3,x2x3,x0x2x3,x1x2x3]
list_0=[4,5,6,10]
list_1=[4,7,8,11]
list_2=[5,7,9,10,11]
list_3=[6,8,9,10,11]
map_L=[list_0,list_1,list_2,list_3]
def XOR(MAT,r1,r2):
    for j in range(np.shape(MAT)[1]):
        MAT[r1][j]^=MAT[r2][j]
def judge_nonlinear(MAT,pivot,target_row):
    #judge if pivot can be absorbed
    cur_ind=pivot
    rn=cur_ind//128
    ind=cur_ind%128
    if(ind<64):#is x
        bit_ind=ind%4
        x_ind=ind//4
        x_base=128*(round_num+1)+rn*128+x_ind*8
        list_t=map_L[bit_ind]
        for t in list_t:
            if(MAT[target_row][x_base+t]==1):
                return True
        return False   
    else:# is y, then we don't care about it, because nolinear part cannot absorb it
        return False
def swapRow(MAT,r1,r2):
    MAT[[r1, r2]] = MAT[[r2, r1]]

def up_triangle(MAT,ROW_IND_MAT,N):
    for i in range(np.shape(MAT)[0]-1,-1,-1):
        ref(MAT,ROW_IND_MAT,i,N)
        print(i)
def ref(MAT, ROW_IND_MAT,cur_row,N):
    cur_ind=cur_row
    while(cur_ind<np.shape(MAT)[0]-1 and findPivot(MAT,cur_ind,N)>findPivot(MAT,cur_ind+1,N)):
        swapRow(MAT,cur_ind,cur_ind+1)
        swapRow(ROW_IND_MAT,cur_ind,cur_ind+1)
        cur_ind+=1
def findPivot1(MAT, curRow):
    for c in range(np.shape(MAT)[1]-128):       
        ind=c%256
        if(MAT[curRow][c]==1):
            if(ind>=192 or (ind<192 and (ind%12)<4)): 
                return c
    return -1 
def findPivot(MAT,curRow,N):
    for c in range(N):       
        if(c<128*(round_num+1) or c>=256*(round_num+1)):
            if(MAT[curRow][c]==1):
                return c
    return 999999
# def up_triangle(mat):
#     list_ind=[[0,i] for i in range(np.shape(mat)[0])]
#     res=mat.copy()
#     for i in range(np.shape(mat)[0]):
#         for j in range(np.shape(mat)[1]):
#             if(mat[i][j]==1):
#                 list_ind[i][0]=j
#                 break
#     sorted_tuples = sorted(list_ind, key=lambda x: x[0])
#     for i in range(np.shape(mat)[0]):
#         res[i]=mat[sorted_tuples[i][1]]
#     return res
def check_MAT(MAT,row_ind_mat):
    row_list=[]
    for i in range(np.shape(MAT)[0]):
        for j in range(np.shape(MAT)[1]):
            if(MAT[i][j]==1 and j>np.shape(MAT)[1]-128):
                row_list.append(i)
                break
    print(row_list)
    EQU_LST=[]
    for i in row_list:
        tmp=[]
        for j in range(np.shape(row_ind_mat)[1]):
            if(row_ind_mat[i][j]==1):
                tmp.append(j)
        EQU_LST.append(tmp.copy())
    return EQU_LST
        
def Row_improve(MAT,r1):
    for j in range(128*(round_num+1)):
        if(MAT[r1][j]==1):
            if(judge_nonlinear(MAT,j,r1)):
                MAT[r1][j]=0

def Guass_Elimin(MAT,N=None):
    cur_row=1
    M=np.shape(MAT)[0]
    if(N):
        pass
    else:
        N=np.shape(MAT)[1]#-128
    ROW_IND_MAT=np.zeros((M,M),dtype=int)
    for i in range(M):
        ROW_IND_MAT[i][i]=1
    for i in range(M):
        Row_improve(MAT,i)
    up_triangle(MAT,ROW_IND_MAT,N)
    
    # print(MAT)
    # show_L_equ_GIFT3(MAT)
    while(cur_row<M and findPivot(MAT,cur_row,N)<N):
        #check the cur_row
        while(findPivot(MAT,cur_row,N)<=findPivot(MAT,cur_row-1,N)):
            # print("stuck")
            XOR(MAT,cur_row,cur_row-1)
            XOR(ROW_IND_MAT,cur_row,cur_row-1)
            Row_improve(MAT,cur_row)
            ref(MAT,ROW_IND_MAT,cur_row,N)
            # print(MAT)
        cur_row+=1
    np.save("ROW_MAT.npy",ROW_IND_MAT)
    lst=check_MAT(MAT,ROW_IND_MAT)
    return lst

if __name__=="__main__":
    # MAT=[[1,0,0,0,1,1,0,0],
    #      [1,1,0,0,1,0,0,1],
    #      [0,1,1,1,0,1,1,0],
    #      [1,0,0,0,0,1,0,0],
    #      [0,0,1,1,0,0,0,1],
    #      [1,1,0,0,1,0,0,1]]
    # MAT=np.array(MAT)
    # Guass_Elimin(MAT,4)
    # print(MAT)
    
    gmat=np.load(file_pth+"GIFT_PMAT_full.npy")
    # show_L_equ_GIFT3(gmat)
    # ok
    res=Guass_Elimin(gmat,np.shape(gmat)[1])
    show_L_equ_GIFT4(gmat)
    print(res)