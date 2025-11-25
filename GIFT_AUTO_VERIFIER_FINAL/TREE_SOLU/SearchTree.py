import numpy as np
import config.config as config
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

def merge_new_var(row, var_chk_list):# get the active vars, and merge these variables into original list
    row=np.reshape(row,(1,-1))
    tmp_list=[]
    for j in range(np.shape(row)[1]):
        if(row[0][j]==1):
            tmp_list.append(j)
    # merge the possible variables
    for j in tmp_list:
        flg=True # flg to denote if j appear in the equation already
        # print(var_chk_list)
        for i in range((len(var_chk_list))):

            if(var_chk_list[i][1]>0):
                continue
            else:
                if(var_chk_list[i][0]==j):
                    var_chk_list[i][1]=var_chk_list[i][1]+1
                    flg=False
                    break
        if(flg):
            var_chk_list.append([j,0])
            # print(var_chk_list)
    return var_chk_list
# def get_next_var_lst(row):
#     var_ind_lst=[]
#     for i in range(np.shape(row)[0]):
#         if()

def DFS_RECUR2(equ_mat, equ_index,dic_var_row,list_rowind, var_chk_row=None,visited_equ=None,find_flg=False):
    
    if visited_equ is None:
        visited_equ = []  # Initialize visited set if not provided
    if(var_chk_row is None):
        var_chk_row=np.zeros((np.shape(equ_mat)[1],),dtype=int)
    visited_equ.append(equ_index)  # Mark the node as visited
    list_rowind[equ_index]=1
    var_chk_row=np.bitwise_xor(var_chk_row,np.array(equ_mat[equ_index]))
    if(np.all(var_chk_row == 0)):
        print("ok! return: ", visited_equ)
        find_flg=True
        return visited_equ, list_rowind,find_flg
    # search for next possible row to add
    for i in range(np.shape(equ_mat)[0]):
        if(list_rowind[i]==1 or i<=visited_equ[-1]):
            pass
        else:
            print("visited_equ: ",visited_equ)
            print("now check row: ", i)
            visited_equ,list_rowind,find_flg=DFS_RECUR2(equ_mat, i,dic_var_row,list_rowind, var_chk_row, visited_equ,find_flg)
        if(find_flg):
            return visited_equ, list_rowind,find_flg
    # if no next equ_row to be added
    print("pop last element: ", visited_equ[-1])
    visited_equ.pop()
    list_rowind[equ_index]=0
    var_chk_row=np.bitwise_xor(var_chk_row,np.array(equ_mat[equ_index]))
    return visited_equ,list_rowind, find_flg


def dfs_recursive(equ_mat, equ_index,dic_var_row, list_rowind,  var_chk_list=None,visited_equ=None):
    if visited_equ is None:
        visited_equ = []  # Initialize visited set if not provided
    if(var_chk_list is None):
        var_chk_list=[]

    visited_equ.append(equ_index)  # Mark the node as visited
    list_rowind[equ_index]=1
    # print("add equation: ",equ_index)  # Process the node (e.g., print or perform some operation)
    var_chk_list=merge_new_var(equ_mat[equ_index],var_chk_list)
    # check the current row: equ_mat[equ_index]
    for ind in range(len(var_chk_list)):
        if (var_chk_list[ind][1]==0):
            next_var_ind=var_chk_list[ind][0]
            next_equ_list=dic_var_row[next_var_ind]
            for equ_ind in next_equ_list:
                if((equ_ind in visited_equ) or (list_rowind[equ_ind]==1)):
                    pass
                else:
                    # visited_equ.append(equ_ind)
                    visited_equ,list_rowind=dfs_recursive(equ_mat, equ_ind,dic_var_row,list_rowind,  var_chk_list,visited_equ)
                    break
        else:
            pass
    return visited_equ,list_rowind


def extra_ind(row1):
    res=[]
    row1=np.reshape(row1,(1,-1))
    for i in range(np.shape(row1)[1]):
        if(row1[0][i]==1):
            res.append([i,0])
    
    return res.copy()


def serach_var_tree(pmat):
    # gamt shape: i * (256*(round_num+1)+128)
    dic_var_row=MatPrepro(pmat)
    
    # index_list=recursive_search(pmat)
    list_rowind=[0 for _ in range(np.shape(pmat)[0])]# use this list to record which row has been used
    linear_constraint_lst=[]
    for i in range(np.shape(pmat)[0]):
        if(all(element == 0 for element in pmat[i])):
            list_rowind[i]=1
            linear_constraint_lst.append([i])
    non_linear_cons=[]
    garbage=[]
    for i in range(len(list_rowind)):
        if(list_rowind[i]==0):
            tmp_non_linear_cons,list_rowind,_=DFS_RECUR2(pmat, i,dic_var_row,list_rowind)#dfs_recursive(pmat,i,dic_var_row,list_rowind)
            print("nonlinear:", tmp_non_linear_cons)
            if(len(tmp_non_linear_cons)<1):
                garbage.append(i)
            else:
                non_linear_cons.append(tmp_non_linear_cons.copy())
            for j in tmp_non_linear_cons:
                list_rowind[j]=1
            
    non_linear_cons.append(garbage.copy())
    return linear_constraint_lst,non_linear_cons

if __name__=="__main__":
    pmat=[[0,0,0,0,0],
          [1,1,1,1,1],
          [1,1,1,0,0],
          [1,1,0,1,0],
          [1,1,1,1,0],
          [0,0,1,0,0],
          [1,1,1,0,1],
          [0,0,0,1,0]]
    # dic_var_row=MatPrepro(pmat)
    ll,nl=serach_var_tree(pmat)
        
    print(ll)
    print(nl)
    


