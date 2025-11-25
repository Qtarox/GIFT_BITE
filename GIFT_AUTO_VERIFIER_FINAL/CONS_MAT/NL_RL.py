import numpy as np

# 1. first generate all the combination of x0-x7 and y0-y7, as a table of size m *(8 cols)
# 2. use func test all combination among these 16 variables and got the realtionship list
#    2.1 func: given a list of variable index [0-15], return if they are independent from each other or not


def judg_dependency(var_table):
    # var_table is of shape m*(comb_spc)
    # return True; when not independent
    # return False when uniform, means no relationship between variables
    comb_num=np.shape(var_table)[0]
    comb_spc=2**np.shape(var_table)[1]
    if(np.shape(var_table)[0]<(comb_spc)):
        return True
    else:
        # 1.generate the all possible combination
        if(comb_num%(comb_spc)!=0):
            return True
        cnt_lst=[0 for i in range(comb_spc)]
        for i in range(np.shape(var_table)[0]):
            cur_ind=get_combval(var_table[i])
            cnt_lst[cur_ind]+=1
            if(cnt_lst[cur_ind]>comb_num/comb_spc):
                return True
    comp=cnt_lst[0]
    print(cnt_lst)
    for i in range(1,len(cnt_lst)):
        if(cnt_lst[i]!=comp):
            return True
    return False

def get_combval(vec):
    sum=0
    for i in range(np.shape(vec)[0]):
        sum=sum*2+vec[i]
    return sum

if __name__=="__main__":
    tst=[[0,1,0],
         [1,0,0],
         [0,0,0],
         [0,0,0],
         [0,1,1],
         [1,0,1],
         [0,0,1],
         [0,0,1]]
    tst=[[0,1,0],
         [1,0,0],
         [0,0,1],
         [0,0,1],
         [0,1,0],
         [1,0,0],
         [0,0,1],
         [0,0,1]]
    tst=np.array(tst)
    res=judg_dependency(tst)
    print("not uniform ?: ", res)