# This algorithm is dependent on the data structure of the pmat
# in our mat, we have 64*round rows
# there are (256*(round_num+1)) in each row
# for each SBOX we have 16 variables:  [x0,x1,x2,x3,x0x1,x0x2,x0x3,x1x2,x1x3,x2x3,x0x2x3,x1x2x3]
# The eliminating rule is as follow:
# 1. The nonlinear part doesn't  affect the information entropy flow, as themselves would contain informtion.
#    So we do not eliminate these nonlinear parts;
# 2. Linear free variables must be eliminated, they are noise, covering all information;
# 3. Linear variables can be eliminated/absob by the related nonlinear variables, such as: x0 -> x0x1 or x0x2;
# 4. If there is no linear elements left in vec_sum, then it's a valid solution
# 5. When merge equation together, we should consider the relation between linear elements and nonlinear components
# 6. Now, let us do this, WE WILL MAKE IT WORK!  Ok, let us do this.
from VTools.Visual import show_L_equ_GIFT3
import numpy as np
import config.config as config
file_pth=config.file_path
round_num=config.round_num
def MatPrepro(pmat):
    dic_var_row={}
    for j in range(np.shape(pmat)[1]):
        tmp_list=[]
        for i in range(np.shape(pmat)[0]):
            if(pmat[i][j]==1):
                tmp_list.append(i)
        dic_var_row[j]=tmp_list.copy()
    
    return dic_var_row.copy()
#     [x0,x1,x2,x3,x0x1,x0x2,x0x3,x1x2,x1x3,x2x3,x0x2x3,x1x2x3]
list_0=[4,5,6,10]
list_1=[4,7,8,11]
list_2=[5,7,9,10,11]
list_3=[6,8,9,10,11]
map_L=[list_0,list_1,list_2,list_3]

def CC_dic(dic_var_row):
    CC_DIC=dic_var_row.copy()
    for ind_i in dic_var_row:
        ind=ind_i%256
        if((ind%12)<4 and ind<192):# x linear variable
            new_var_list=[]
            for added in map_L[ind%12]:
                new_var_list.append(added+ind_i-ind%12)
            new_row_list=[]
            for var in new_var_list:
                new_row_list=list(set(new_row_list + dic_var_row[var]))
            CC_DIC[ind_i]=list(set(CC_DIC[ind_i]+new_row_list))
        elif(ind>=192):
            pass
        else:#x nonlinear variables
            CC_DIC[ind_i]=[]
    return CC_DIC

def is_valid(sum_vec):# sum_vec shape (256*(roundnum+1)), only the first 4 variables and last 4 variables are linear 
    for i in range(np.shape(sum_vec)[0]):
        ind=i%256
        if((ind%12)<4 or ind>=192):
            if(sum_vec[i]!=0):
                return False
    return True

def merge_list(lst1,lst2):
    lst=lst1.copy()
    for i in lst2:
        if(i not in lst1):
            lst.append(i)
    return lst


def equation_xor(arr1,arr2):# merge 2 arrays according to different rules
    res=np.zeros(np.shape(arr1))
    # print(arr1)
    res=np.bitwise_xor(np.array(arr1),np.array(arr2))
    return res

def equation_absorb(arr1,arr2):
    # print(np.shape(arr1))
    # print("arr1: ",arr1)
    # print("arr2: ",np.array(arr2,dtype=int))
    res=np.zeros(np.shape(arr1),dtype=int)
    for i in range(np.shape(arr1)[0]):
        ind=i%256
        if(ind<192 and (ind%12)>=4):# x nonlinear variables
            res[i]=int(arr1[i]) | int(arr2[i]) # need to be checked
        elif(ind>=192):# y linear
            res[i]=int(arr1[i]) ^ int(arr2[i])
    for i in range(np.shape(arr1)[0]):
        ind=i%256
        if(ind<192 and (ind%12)<4):#i is x linear index
            ind_base=i-ind%12
            flg=True

            for chk_var in map_L[ind%12]:
                if(res[ind_base+chk_var]==1):
                    res[i]=0
                    flg=False
                    break
            if(flg):
                res[i]=int(arr1[i]) ^ int(arr2[i])
    return res
def show_dic(dic_row):
    for i in dic_row:
        if(dic_row[i]!=[]):
            print(i,": ",dic_row[i])
def get_row_lst(visited,vec,dic_row):
    lst=[]

    for i in range(np.shape(vec)[0]):
        if(vec[i]==1):
            tmp_lst=dic_row[i]
            for j in tmp_lst:
                if(j in visited or j in lst):
                    pass
                else:
                    lst.append(j)
    return lst

def impossible(visited,vec,dic_row):
    for i in range(np.shape(vec)[0]):
        if(vec[i]==1):
            tmp_lst=[]
            for j in dic_row[i]:
                if(j in visited):
                    pass
                else:
                    tmp_lst.append(j)
            if(len(tmp_lst)<1):
                print("impossible case")
                return True
    return False
        


##################################################
def show_sumvec(sum_vec1):
    list_var=[]
    for i in range(np.shape(sum_vec1)[0]):
        if(sum_vec1[i]==1):
            rn=i//256
            ind=i%256
            if(ind>=192):#is y
                tmp_str="y_"+str(rn)+"_"+str((ind-192))
                list_var.append(tmp_str)
            elif(ind%12<4):#is x
                tmp_str="x_"+str(rn)+"_"+str((ind//12)*4+ind%12)
                list_var.append(tmp_str)
    print("list of variables: ", list_var)     
##################################################
def DFS_S1(gmat,cur_ind, sum_vec1,dic_row,visited):# get one used_list and sum_vec1, so that selected vector's xor sum equals to sum_vec1
    # gmat: format of the equation x0,x1,x2,x3, x0,
    # used_list: record used equation index
    # cur_ind: the row index of current row
    # sum_vec: get the xor_sum by equation_merge function
    # show_dic(dic_row)
    sum_vec=sum_vec1.copy()
    sum_vec=equation_absorb(sum_vec,gmat[cur_ind])
    tmp_lst=[]
    tmp_lst.append(cur_ind)
    visited.append(cur_ind)
    list_rows=get_row_lst(visited,sum_vec,dic_row)
    
    # show_sumvec(sum_vec)
    # print("next row to be checked: ",list_rows)
    # print("used rows: ",used_list)

    if(is_valid(sum_vec)):# base case 1: sum_vec all zero
        return tmp_lst, True
    if(len(list_rows)==0 or impossible(visited,sum_vec,dic_row)):# base case 2: if no next possible row to be added,
        tmp_lst.pop()
        visited.pop()
        # print(tmp_lst)
        return tmp_lst,False
    flg=False
    for i in list_rows:# i is the next possible index
        lr,flg=DFS_S1(gmat,i,sum_vec,dic_row,visited)
        tmp_lst=list(set(tmp_lst+lr))
        print(tmp_lst,visited)
        if(flg):
            print("FOUND IT")
            return tmp_lst,flg
    # flg== False, means this branch has no feasible solution
    if(not flg):
        tmp_lst.pop()
        visited.pop()
        # print(tmp_lst)
        return tmp_lst,flg
    else:
        return tmp_lst,flg
#########################################################################
LIMIT=12
def DFS_S2(gmat,cur_ind, sum_vec1,dic_row,visited,sub_solu):# get one used_list and sum_vec1, so that selected vector's xor sum equals to sum_vec1
    # gmat: format of the equation x0,x1,x2,x3, x0,
    # used_list: record used equation index
    # cur_ind: the row index of current row
    # sum_vec: get the xor_sum by equation_merge function
    # show_dic(dic_row)
    sum_vec=sum_vec1.copy()
    sum_vec=equation_absorb(sum_vec,gmat[cur_ind])
    sub_solu.append(cur_ind)
    visited.append(cur_ind)
    list_rows=get_row_lst(visited,sum_vec,dic_row)
    
    # show_sumvec(sum_vec)
    # print("next row to be checked: ",list_rows)
    # print("used rows: ",used_list)

    if(is_valid(sum_vec)):# base case 1: sum_vec all zero
        return sub_solu, True
    if(len(list_rows)==0 or impossible(visited,sum_vec,dic_row) or len(sub_solu)>LIMIT):# base case 2: if no next possible row to be added,
        print(sub_solu)
        sub_solu.pop()
        visited.pop()
        # print(tmp_lst)
        return sub_solu,False
    flg=False
    for i in list_rows:# i is the next possible index
        lr,flg=DFS_S2(gmat,i,sum_vec,dic_row,visited,sub_solu)
        if(flg):
            print("FOUND IT")
            return sub_solu,flg
    # flg== False, means this branch has no feasible solution
    if(not flg):
        sub_solu.pop()
        visited.pop()
        # print(tmp_lst)
        return sub_solu,flg
    else:
        return sub_solu,flg
    
#################################################################


def serach_var_tree(pmat):
    # gamt shape: i * (256*(round_num+1)+128)
    dic_var_row=MatPrepro(pmat)
    cc_dic=CC_dic(dic_var_row)
    show_dic(cc_dic)
    list_rowind=[0 for _ in range(np.shape(pmat)[0])]# use this list to record which row has been used
    linear_constraint_lst=[]
    visited=[]
    for i in range(64*round_num):
        if(all(element == 0 for element in pmat[i])):
            list_rowind[i]=1
            visited.append(i)
            linear_constraint_lst.append([i])
    print("linear equations: ",linear_constraint_lst)
    non_linear_cons=[]
    garbage=[]
    sum_vec=np.zeros(np.shape(pmat[0]),dtype=int)
    
    for i in range(len(list_rowind)):
        if(i not in visited and i<round_num*64):# row is not used
            print("now check row ", i)
            tmp_non_linear_cons=[]
            tmp_non_linear_cons,flg=DFS_S2(pmat,i,sum_vec,cc_dic,visited,tmp_non_linear_cons)#dfs_recursive(pmat,i,dic_var_row,list_rowind)
            print("nonlinear:", tmp_non_linear_cons)
            if(not flg):
                garbage.append(i)
                list_rowind[i]=1
                visited.append(i)
                # print(garbage)
            else:
                non_linear_cons.append(tmp_non_linear_cons.copy())
            for used in tmp_non_linear_cons:
                if(used not in visited):
                    visited.append(used)
    return linear_constraint_lst,non_linear_cons,garbage

if __name__=="__main__":
    pmat1=[[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],
          [1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0]]
    pmat= [[0,0,1,0,0,0,0,0,0,0,0,0],
          [1,0,0,0,0,0,0,0,0,0,0,0],
          [1,0,0,0,0,0,0,0,0,0,0,0],
          [0,1,0,0,0,0,0,0,0,0,0,0],
          [1,0,1,1,0,0,0,0,0,0,0,0],
          [0,1,0,1,0,0,0,0,0,0,0,0]]
    # dic_var_row=MatPrepro(pmat)
    # cc_dic=CC_dic(dic_var_row)
    # print(cc_dic)
    # EQU_SET,_= DFS_S1(pmat,[],1,sum_vec,cc_dic,used_list=None)
    p_test=np.load(".\\DC6\\"+'test_mat.npy')
    # p_test=p_test[[0,1,2,3,4,5,7,8,9,10,11],:]
    
    linear_constraint_lst,non_linear_cons,_=serach_var_tree(p_test)
    show_L_equ_GIFT3(p_test)
    print("result: ",linear_constraint_lst,non_linear_cons)
    # EQU_SET  = DFS_S2(pmat,[],1,sum_vec,dic_var_row)
        