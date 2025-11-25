import numpy as np


def MatPrepro(pmat):
    dic_var_row={}
    for j in range(np.shape(pmat)[1]):
        tmp_list=[]
        for i in range(np.shape(pmat)[0]):
            if(pmat[i][j]==1):
                tmp_list.append(i)
        dic_var_row[j]=tmp_list.copy()
    
    return dic_var_row.copy()
def is_valid(sum_vec):# test if equation set is valid
    if(np.all(sum_vec==0)):
        return True
    return False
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

def equation_xor1(arr1,arr2):# merge 2 arrays according to different rules
    res=np.zeros(np.shape(arr1))
    # print(arr1)
    for i in range(np.shape(arr1)[0]):
        res[i]=int(arr1[i])^int(arr2[i])
    return res

def get_row_lst(EQU_SET,vec,dic_row):
    lst=[]
    for i in range(np.shape(vec)[0]):
        if(vec[i]==1):
            tmp_lst=dic_row[i]
            for j in tmp_lst:
                if(j in EQU_SET or j in lst):
                    pass
                else:
                    lst.append(j)
    return lst
#########################################################
#                     MAIN DFS                          #
#########################################################
def DFS_S(gmat,EQU_SET,cur_ind, sum_vec1, dic_row):# get one used_list EQU_SET and sum_vec1, so that selected vector's xor sum equals to sum_vec1
    # gmat: format of the equation x0,x1,x2,x3, x0,
    # EQU_SET: record used equation index
    # used_list: abandon
    # cur_ind: the row index of current row
    # sum_vec: get the xor_sum by equation_merge function
    sum_vec=sum_vec1.copy()
    sum_vec=equation_xor(sum_vec,gmat[cur_ind])
    EQU_SET.append(cur_ind)
    list_rows=[]
    list_rows=get_row_lst(EQU_SET,sum_vec,dic_row)

    if(is_valid(sum_vec)):# base case 1: sum_vec all zero
        return EQU_SET,True
    if(len(list_rows)==0):# base case 2: if no next possible row to be added
        EQU_SET.pop()
        return EQU_SET, False
    for i in list_rows:# i is the next possible index
        EQU_SET,flg=DFS_S(gmat,EQU_SET,i,sum_vec,dic_row)
        if(flg):
            return EQU_SET, flg
    EQU_SET.pop()
    return EQU_SET,flg

def DFS_S1(gmat,EQU_SET1,cur_ind, sum_vec1,dic_row):# get one used_list EQU_SET and sum_vec1, so that selected vector's xor sum equals to sum_vec1
    # gmat: format of the equation x0,x1,x2,x3, x0,
    # EQU_SET: record used equation index
    # used_list: abandon
    # cur_ind: the row index of current row
    # sum_vec: get the xor_sum by equation_merge function
    EQU_SET=EQU_SET1.copy()
    sum_vec=sum_vec1.copy()
    sum_vec=equation_xor1(sum_vec,gmat[cur_ind])
    tmp_lst=[]
    tmp_lst.append(cur_ind)
    EQU_SET.append(cur_ind)
    list_rows=get_row_lst(EQU_SET,sum_vec,dic_row)

    if(is_valid(sum_vec)):# base case 1: sum_vec all zero
        return tmp_lst, True
    if(len(list_rows)==0):# base case 2: if no next possible row to be added
        EQU_SET.pop()
        tmp_lst.pop()
        return tmp_lst,False
    for i in list_rows:# i is the next possible index
        list1,flg=DFS_S1(gmat,EQU_SET,i,sum_vec,dic_row)
        tmp_lst=merge_list(tmp_lst,list1)
        if(flg):
            return tmp_lst,flg
    # flg== False, means this branch has no feasible solution
    EQU_SET.pop()
    tmp_lst.pop()
    return tmp_lst,flg

def DFS_S2(gmat,EQU_SET1,cur_ind, sum_vec1,dic_row):# get one used_list EQU_SET and sum_vec1, so that selected vector's xor sum equals to sum_vec1
    # gmat: format of the equation x0,x1,x2,x3, x0,
    # EQU_SET: record used equation index
    # used_list: abandon
    # cur_ind: the row index of current row
    # sum_vec: get the xor_sum by equation_merge function
    EQU_SET=EQU_SET1.copy()
    sum_vec=sum_vec1.copy()
    sum_vec=equation_xor(sum_vec,gmat[cur_ind])
    tmp_lst=[]
    tmp_lst.append(cur_ind)
    EQU_SET.append(cur_ind)
    list_rows=get_row_lst(EQU_SET,sum_vec,dic_row)

    if(is_valid(sum_vec)):# base case 1: sum_vec all zero
        return tmp_lst
    if(len(list_rows)==0):# base case 2: if no next possible row to be added
        EQU_SET.pop()
        tmp_lst.pop()
        return tmp_lst
    for i in list_rows:# i is the next possible index
        list1=DFS_S2(gmat,EQU_SET,i,sum_vec,dic_row)
        print(list1)
        tmp_lst=merge_list(tmp_lst,list1)
        print(tmp_lst)

    return tmp_lst



if __name__=="__main__":
    pmat=[[0,0,0,0,0],
          [1,1,1,1,1],
          [1,1,1,0,0],
          [1,1,0,1,0],
          [1,1,1,1,0],
          [0,0,1,0,0],
          [1,1,1,0,1],
          [0,0,0,1,0]]
    dic_var_row=MatPrepro(pmat)
    
    pmat=np.array(pmat)
    sum_vec=[0,0,0,0,0]
    RES=[]
    EQU_SET,_= DFS_S1(pmat,[],1,sum_vec,dic_var_row)
    # EQU_SET  = DFS_S2(pmat,[],1,sum_vec,dic_var_row)
        
    print(EQU_SET)
    # print(nl)