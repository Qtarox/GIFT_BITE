import numpy as np
from MERGE.Merge2 import MAT_XOR
from MERGE.Merge import MAT_XOR
import config.config as config
from Preprocess.CHAR2DIC import load_dic, creat_dic_GIFT
x_dic=load_dic(config.file_path+"new_x.json")
y_dic=load_dic(config.file_path+"new_y.json")
round_num=config.round_num
SBOX=config.Sbox
file_path=config.file_path

# This File will mainly do 2 jobs:
# 1. Get the key space from the given equation set
# 2. 
def generate_solu_set(arr1,rhs_list):#return all possible combination of the variables in this list
    #arr1 stands for the 0,1 vector of the left hand side of equation
    #rhs_list stands for the possible result for the equation
    if(np.all(arr1) and rhs_list!=[]):
        return -1
    elif(np.all(arr1)==False and rhs_list==[]):
        return -1
    elif(np.all(arr1)==False and rhs_list!=[]):
        # solu_set is two dimension array the first row is the index of 
        ind_arr=extract(arr1)
        res=ind_arr
        for i in rhs_list:
            tmp=tranverse(res,[],i,ind_arr,0,0)
            res=tmp

        return res
    
def extract(arr):
    list_tmp=[]
    for i in range(len(arr)):
        if(arr[i]==1):
            list_tmp.append(i)
    ind_arr=np.array(list_tmp)
    return ind_arr

def tranverse(res,tmp_row,num,ind_arr,curr_ind,curr_sum):
    #1.extract the index of the first row
    #num corresponding to the number value of the rhs_list

    if(curr_ind==len(ind_arr)-1):
        rest_sum=curr_sum^num
        tmp_row.append(rest_sum)
        res = np.vstack([res, np.array(tmp_row.copy())])
        tmp_row.pop(-1)
        return res
    for i in range(2):
        tmp_sum=curr_sum^i
        tmp_row.append(i)
        
        res=tranverse(res,tmp_row,num,ind_arr,curr_ind+1,tmp_sum)
        tmp_row.pop(-1)
    return res

def GIFT_MAT_B(poss_x,poss_y,SB_inf):
    rn=SB_inf[0]
    ind=SB_inf[1]
    if(rn==0):#only y needed
        res=np.zeros((len(poss_y)+1,4),dtype=int)
        for i in range(4):
            res[0][i]=rn*128+64+ind*4+i
        for i in range(len(poss_y)):
            for j in range(4):
                res[i+1][j]=(poss_y[i]//(2**j))%2
    elif(rn==round_num):#only x needed
        res=np.zeros((len(poss_x)+1,4),dtype=int)
        for i in range(4):
            res[0][i]=(rn)*128+ind*4+i
        for i in range(len(poss_x)):
            for j in range(4):
                res[i+1][j]=(poss_x[i]//(2**j))%2
    else:
        res=np.zeros((len(poss_x)+1,8),dtype=int)
        for i in range(4):
            res[0][i]=(rn)*128+ind*4+i
            res[0][4+i]=(rn)*128+64+ind*4+i
        for i in range(len(poss_x)):
            for j in range(4):
                res[i+1][j]=(poss_x[i]//(2**j))%2
                res[i+1][j+4]=(poss_y[i]//(2**j))%2
    return res
def extract_col(mat,ind_list):
    res=np.zeros((np.shape(mat)[0],len(ind_list)),dtype=int)
    mat_ind=[]
    for j in range(np.shape(mat)[1]):
        for i in ind_list:
            if(i==mat[0][j]):
                mat_ind.append(j)
                break
    for cnt in range(len(mat_ind)):
        for i in range(np.shape(mat)[0]):
            res[i][cnt]=mat[i][mat_ind[cnt]]
    res=simplify(res)
    return res

def simplify(mat):
    ind=np.zeros((1,np.shape(mat)[1]))
    ind=mat[0]
    tmp=np.unique(mat[1:][:],axis=0)
    res=np.vstack([ind,tmp])

    return res

def is_independent(mat1,mat2):
    arr1=mat1[0]
    arr2=mat2[0]
    for i in range(np.shape(arr1)[0]):
        for j in range(np.shape(arr2)[0]):
            if(arr1[i]==arr2[j]):
                return False
    return True

def get_relate_list(MAT_AB,len_linear):
    res=[]
    for i in range(len_linear):
        tmp=[]
        for j in range(len_linear,len(MAT_AB)):
            if(is_independent(MAT_AB[i],MAT_AB[j])):
                pass
            else:
                tmp.append(j)
        res.append(tmp.copy())
    return res.copy()


def get_new_mat(LEQU_MAT):
    NEW_MAT=[np.copy(LEQU_MAT[0])]
    cnt=1
    equ_ind=0
    final_order=[]
    remain_list=list(range(len(LEQU_MAT)))
    final_order.append(0)
    
    while(cnt<len(LEQU_MAT)):
        for ind in remain_list:
            # print(equ_ind,ind)
            if(ind in final_order):
                continue
            if(is_independent(NEW_MAT[equ_ind],LEQU_MAT[ind])):
                pass
            else:

                NEW_MAT.append(np.copy(LEQU_MAT[ind]))
                cnt=cnt+1
                
                final_order.append(ind)
        equ_ind=equ_ind+1
    return NEW_MAT



def GIFT_EQU_SOL(linear_mat):
    # 1. get the MAT_A for linear equations
    MAT_AB=[]
    for i in range(np.shape(linear_mat)[0]):
        tmp_mat=generate_solu_set(linear_mat[i],[0])
        MAT_AB.append(tmp_mat.copy())
    # 2. get the MAT_B for nonlinear equations
    # 2.1 list out all the variables according their Sbox
    var_list_Sbox=[]
    for i in range(np.shape(linear_mat)[0]):
        for j in range((round_num+1)*128):
            tmp=[]
            if(linear_mat[i][j]==1):
                rn=j//128
                ind=j%128
                if(ind<64):# is x
                    x_rn=rn
                    x_ind=ind//4
                    tmp.append(x_rn)
                    tmp.append(x_ind)
                else:# is y
                    y_rn=rn
                    y_ind=(ind-64)//4
                    tmp.append(y_rn)
                    tmp.append(y_ind)
            
            if(tmp in var_list_Sbox or tmp==[]):
                pass
            else:
                var_list_Sbox.append(tmp.copy())           
    # 2.2 For each Sbox, generate all x_i,x_i+1,x_i+2,x_i+3,y_i,y_i+1,relationship from var_name: rind_Sind
    for ele in var_list_Sbox:
        if(('x_'+str(ele[0])+"_"+str(ele[1])) in x_dic):
            poss_x=x_dic['x_'+str(ele[0])+"_"+str(ele[1])]
            poss_y=[]
            for i in range(len(poss_x)):
                poss_y.append(SBOX[poss_x[i]])
            # print('y_'+str(ele[0])+"_"+str(ele[1])+": ",poss_y)
        else:
            poss_x=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
            poss_y=[]
            for i in range(len(poss_x)):
                poss_y.append(SBOX[poss_x[i]])
        tmp_mat=GIFT_MAT_B(poss_x,poss_y,ele)
        print("MatB: ",tmp_mat)
        MAT_AB.append(tmp_mat.copy())

    # 3. SOLVE MAT_AB
    # 3.1 for each row, merge all the sbox variables
    return solve_cluster2(MAT_AB,linear_mat)


def solve_cluster2(MAT_AB,linear_mat):
    #1 merge all linear and nonlinear constraints
    len_linear=np.shape(linear_mat)[0]
    relate_list=get_relate_list(MAT_AB,len_linear)
    print(relate_list)
    LEQU_MAT=[]
    print(MAT_AB)
    for equ_ind in range(len_linear):
        MAT_tmp=MAT_AB[equ_ind]
        for j in relate_list[equ_ind]:
            MAT_tmp=MAT_XOR(MAT_tmp,MAT_AB[j])
        LEQU_MAT.append(np.copy(MAT_tmp)) 
    #2 merge all the equations
    print("final solving:")
    NEW_MAT=get_new_mat(LEQU_MAT)
    Final_mat=NEW_MAT[0]
    for i in NEW_MAT:
        print("mat:")
        print(i)
    # NEW_MAT=[LEQU_MAT[0],LEQU_MAT[1],LEQU_MAT[3],LEQU_MAT[4],LEQU_MAT[2]]
    for i in range(len_linear):
        if(i==0):
            pass
        else:
            Final_mat=MAT_XOR(Final_mat,NEW_MAT[i])
    key_list=[]
    print("Final mat shape: ",np.shape(Final_mat))
    print(Final_mat)
    for i in range(np.shape(Final_mat)[1]):
        if(Final_mat[0][i]>=128*(round_num+1)):
            key_list.append(Final_mat[0][i])
    print("key involved: ")
    for i in key_list:
        print("k_"+str(i-128*(round_num+1)))
    key_rows=extract_col(Final_mat,key_list)
    print(np.shape(key_rows))
    print(key_rows)
    count_list=GIFT_key_distribute(Final_mat,key_list)
            
    return np.shape(key_rows),count_list,key_list

def GIFT_key_distribute(mat,ind_list):
    res=np.zeros((np.shape(mat)[0],len(ind_list)),dtype=int)
    mat_ind=[]
    for j in range(np.shape(mat)[1]):
        for i in ind_list:
            if(i==mat[0][j]):
                mat_ind.append(j)
                break
    for cnt in range(len(mat_ind)):
        for i in range(np.shape(mat)[0]):
            res[i][cnt]=mat[i][mat_ind[cnt]]
    count_list=np.zeros((1,(2**len(mat_ind))),dtype=int)
    sum=0
    for i in range(np.shape(res)[0]):
        tmp_ind=0
        if(i==0):# skip the index row
            pass
        else:
            sum+=1
            for j in range(np.shape(res)[1]):
                tmp_ind=tmp_ind*2+res[i][j]
            count_list[0][tmp_ind]+= 1 
    # res=simplify(res)
    dic_list=[]
    for i in range(len(count_list[0])):
        dic_list.append([i,str(count_list[0][i]/sum*100)+"%"])
    return dic_list


def Check_linear(linear_list,L_mat):
    cnt=0
    for i in range(len(linear_list)):
        equ=L_mat[linear_list[i]]
        equ=np.reshape(equ,(1,-1))
        flg=False
        
        for j in range(128*round_num,np.shape(equ)[1]):
            if(equ[0][j]==1):
                flg=True
                break
        if(flg):
            # print("=============================================")
            print("key matrix shape: ",GIFT_EQU_SOL(equ))
            print("=============================================")
            cnt=cnt+1
        else:
            print("no key invovled for equation:",linear_list[i])
    print("number of contraints:",cnt)

if __name__=="__main__":
    test_mat=np.load(file_path+"Linear_GMAT.npy")
    print(np.shape(test_mat))
    res=[]
    res9=[[452, 454, 484, 486, 513, 2768, 2887, 2992, 3811, 3813]]
    RES_T1= [[728, 730, 760, 762, 1572, 1574, 1580, 1582, 1626, 1658], [728, 730, 760, 762, 1572, 1574, 1580, 1582, 1624, 1658], [604, 606, 636, 638, 1460, 1462, 1468, 1470, 1500, 1503, 1532, 1535], [336, 370, 405, 413, 470, 485, 564, 568, 606, 607, 1164, 1166, 1233, 1234, 1265, 1302, 1309, 1364, 1380, 1382, 1462, 1467, 1500], [453, 470, 560, 564, 636, 639, 1301, 1302, 1348, 1350, 1364, 1459, 1460, 1535], [336, 338, 368, 370, 1156, 1158, 1164, 1166, 1234, 1266], [336, 338, 368, 370, 1156, 1158, 1164, 1166, 1234, 1264], [468], [605], [637]]
        # [[453, 470, 560, 564, 636, 639, 1301, 1302, 1348, 1350, 1364, 1459, 1460, 1535], [336, 338, 368, 370, 405, 413, 470, 485, 564, 568, 606, 607, 1156, 1158, 1164, 1166, 1233, 1265, 1302, 1309, 1364, 1380, 1382, 1462, 1467, 1500], [336, 338, 368, 370, 405, 413, 470, 485, 564, 568, 606, 607, 1156, 1158, 1164, 1166, 1233, 1265, 1302, 1309, 1364, 1380, 1382, 1462, 1467, 1502], [338, 368, 1156, 1158, 1234, 1235, 1267], [336, 338, 368, 370, 1156, 1158, 1164, 1166, 1234, 1266], [336, 338, 368, 370, 1156, 1158, 1164, 1166, 1234, 1264], [468], [605], [637]]
    # [[821, 1625, 1626, 1716, 1717], [829, 1657, 1658, 1724, 1725], [728, 762, 1580, 1582, 1627, 1658, 1659], [728, 730, 760, 762, 1572, 1574, 1580, 1582, 1626, 1658], [453, 470, 560, 564, 604, 606, 638, 639, 1301, 1302, 1348, 1350, 1364, 1459, 1462, 1468, 1470, 1502, 1503, 1534], [604, 606, 636, 638, 1460, 1462, 1468, 1470, 1502, 1503, 1534, 1535], [405, 413, 470, 485, 564, 568, 606, 607, 1233, 1234, 1265, 1266, 1302, 1309, 1364, 1380, 1382, 1462, 1467, 1502], [468], [605], [637]]
    #[ [408, 442, 940, 942, 987, 1018, 1019], [408, 410, 440, 442, 932, 934, 940, 942, 986, 1018], [133, 150, 240, 244, 284, 286, 318, 319, 661, 662, 708, 710, 724, 819, 822, 828, 830, 862, 863, 894], [284, 286, 316, 318, 820, 822, 828, 830, 862, 863, 894, 895], [85, 93, 150, 165, 244, 248, 286, 287, 592, 593, 624, 625, 662, 669, 724, 740, 742, 822, 827, 862,284, 286, 316, 318, 820, 822, 828, 830, 862, 863, 894, 895],[85, 93, 150, 165, 244, 248, 286, 287, 592, 593, 624, 625, 662, 669, 724, 740, 742, 822, 827, 862], [148], [285], [317]]

    #[[148], [285], [317],[408, 940, 942, 442, 984, 986, 1018, 440, 932, 934, 410, 987]]
    # [[4, 263], [16], [32], [36, 295], [44], [48], [54, 309, 77, 222], [61, 319]]
    # [[268],[270, 826, 825, 317, 844, 336, 913, 912, 388, 965, 391, 927, 348, 892, 894], [417, 909]]
    # [[78, 442, 441, 125, 460, 144, 529, 528, 196, 581, 199, 543, 156, 508, 510], [225, 525],[76]]#[[4, 263], [16], [32], [36, 295], [44], [48], [54, 309, 77, 222], [61, 319]]
    res_linear=[[16], [32], [44], [48]]
    res_nonlinear=[[4], [36], [53], [61]]
    res_nonlinear=[[752]]
    RESDC6=[[22, 23, 69, 662, 667, 725, 727], [30, 31, 101, 694, 699, 733, 735]]#,[68, 70, 100, 102, 720, 722, 728, 730, 774, 806], [324, 326, 356, 358, 976, 978, 984, 986, 1030, 1062],[192, 194, 224, 226, 832, 834, 840, 842, 898, 930]]
    # 
    # for i in RES_T1:
    #     tmp=[]
    #     for j in i:
    #         if(j<64*round_num):
    #             tmp.append(j)
    #     res.append(tmp.copy())
    RESDC8=[[64, 66, 96, 98, 960, 962, 968, 970, 1026, 1058], [6, 7, 65, 922, 927, 965, 967], [14, 15, 97, 954, 959, 973, 975], [196, 198, 228, 230, 1104, 1106, 1112, 1114, 1158, 1190], [752]]

    res_dic={}
    for lst in RESDC8:
        test_ind= [] #nonlin[6]
        for i in lst:
            if(i<64*round_num):
                test_ind.append(i)
        Lmat=test_mat[test_ind,:]
        # print(np.shape(Lmat))
        Fmat,cnt_lst,key=GIFT_EQU_SOL(Lmat)
        str_key=[]
        strk=""
        print("key: ",key)
        for k in key:
            strk+="k_"+str(k-128*(round_num+1))+"  "
            
        res_dic[strk]=cnt_lst

    # Check_linear(linear_list,test_mat)
    print("FINAL RESULTS: \n",res_dic)