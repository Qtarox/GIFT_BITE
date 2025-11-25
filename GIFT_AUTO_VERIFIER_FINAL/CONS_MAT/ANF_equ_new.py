# The task for this package is to return all simplified 15 equations, but need the info_list for x bits
# y0 = 1+x0+x1+x2+x3+x0x1
# y1 = x0+x2+x3+x0x1+x0x2
# y2 = x1+x2+x0x3+x1x3+x1x2x3
# y3 = x0+x1x3+x0x2x3
from itertools import combinations

def all_combinations(lst):
    result = []
    for r in range(2, len(lst) + 1):  # r is the combination size
        result.extend(combinations(lst, r))
    return result
# list of variable [x0,x1,x2,x3,x0x1,x0x2,x0x3,x1x2,x1x3,x2x3,x1x2x3,x0x2x3]
Add_list=[[0],[1],[2],[3]]
VAR_list=[[0],[1],[2],[3],[0,1],[0,2],[0,3],[1,2],[1,3],[2,3],[0,2,3],[1,2,3]] # 12 
#     [x0,x1,x2,x3,x0x1,x0x2,x0x3,x1x2,x1x3,x2x3,x0x2x3,x1x2x3]
y0  =  [1, 1, 1, 1, 1, 0 ,0 ,0 ,0 ,0 ,0 ,0]
y1  =  [1, 0, 1, 1, 1, 1 ,0 ,0 ,0 ,0 ,0 ,0]
y2  =  [0, 1, 1, 0, 0, 0 ,1, 0, 1, 0, 0, 1]
y3  =  [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0]

def xor_list(l1,l2):
    l0=[]
    for i in range(len(l1)):
        l0.append(l1[i]^l2[i])
    return l0

def subtit_value_equ(equ1,info_list,x):# info list record the active condition of x0-x3, equ is one of the 15 equ
    equ=equ1.copy()
    if(info_list==[-1,-1,-1,-1] or x==[]): 
        return equ
    for ind_x in range(len(info_list)):
        if(info_list[ind_x]==1):
            for var_ind in range(len(VAR_list)):
                if(ind_x in VAR_list[var_ind] and equ[var_ind]==1):
                    equ[var_ind]=0
                    tmp_list=VAR_list[var_ind].copy()
                    tmp_list.remove(ind_x)
                    if(len(tmp_list)==0):
                        pass
                    else:
                        
                        for i in range(len(VAR_list)):
                            if(tmp_list==VAR_list[i]):
                                next_ind=i
                                break
                        equ[next_ind]=equ[next_ind]^1      
        elif(info_list[ind_x]==0):
            for var_ind in range(len(VAR_list)):
                if(ind_x in VAR_list[var_ind]):
                    equ[var_ind]=0
        else:
            pass
    #eliminate the neq eliment
    for i in range(4):
        for j in range(i+1,4):
            if(info_list[i]^info_list[j]==1):#not equal
                for var_ind in range(len(VAR_list)):
                    if(i in VAR_list[var_ind] and j in VAR_list[var_ind] and equ[var_ind]==1):
                        equ[var_ind]=0
    for i in range(4):
        for j in range(i+1,4):
            if(info_list[i]==info_list[j] and info_list[i]>1):
                for var_ind in range(len(VAR_list)):
                    if((i in VAR_list[var_ind]) and (j in VAR_list[var_ind]) and equ[var_ind]==1):
                        print("check",i,j)
                        equ[var_ind]=0
                        tmp_l=VAR_list[var_ind].copy()
                        tmp_l.remove(j)
                        print(tmp_l)
                        for c in range(len(VAR_list)):
                            if(tmp_l==VAR_list[c]):
                                next_ind=c
                                equ[next_ind]^=1
                                break

    #check if can eliminate any of the remaining combination of the nonlinear components  
    nl_ind_lst=[]                  
    for var_ind in range(4,len(VAR_list)):
        if(equ[var_ind]==1):
            nl_ind_lst.append(var_ind)
    n=len(nl_ind_lst)
    x_val=[]
    for val in x:
        tmp=[0,0,0,0]
        for j in range(4):
            tmp[j]=(val>>j)&1
        x_val.append(tmp.copy())
    combin_lst=all_combinations(nl_ind_lst)
    elimin_lst=[]
    for i in range(len(combin_lst)-1,-1,-1):
        sum=[]
        combin_vars=combin_lst[i]
        for x_v in x_val:
            t_sum=0
            for var_ind in combin_vars:
                tmp_val=1
                for multi in VAR_list[var_ind]:
                    tmp_val*=x_v[multi]
                t_sum^=tmp_val
            sum.append(t_sum)
        flg=True
        for s in sum:
            if(s!=sum[0]):
                flg=False
                break
        if(flg):  
            elimin_lst.append(combin_vars) 
    print("To be eliminated :",elimin_lst) 
    for sub_lst in elimin_lst:
        flg=True
        for j in sub_lst:
            if(equ[j]==0):
                flg=False
                break
        if(flg):# all are 1s
            for j in sub_lst:
                equ[j]=0
    return equ.copy()

def get_4ANF(info_list,x):
    y0_s=subtit_value_equ(y0,info_list,x)
    y1_s=subtit_value_equ(y1,info_list,x)
    y2_s=subtit_value_equ(y2,info_list,x)
    y3_s=subtit_value_equ(y3,info_list,x)
    
    basic=[y0_s,y1_s,y2_s,y3_s]
    # print("basic: ",basic)
    # RES=[]
    # for add_equs in Add_list:
    #     tmp_res=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    #     for ind in add_equs:
    #         tmp_res=xor_list(tmp_res,basic[ind])
    #     RES.append(tmp_res.copy())
    return basic

def NL2LINEAR(ANF_LIST):
    RES=[]
    for i in range(len(Add_list)):
        equ=ANF_LIST[i]
        tmp=[]
        x_l=[equ[0]|equ[4]|equ[5]|equ[6]|equ[10],\
             equ[1]|equ[4]|equ[7]|equ[8]|equ[11],\
             equ[2]|equ[5]|equ[7]|equ[9]|equ[10]|equ[11],\
             equ[3]|equ[6]|equ[8]|equ[9]|equ[10]|equ[11]]
        x_list=[]
        for j in range(len(x_l)):
            if(x_l[j]==1):
                x_list.append(j)
        tmp.append(Add_list[i].copy())
        tmp.append(x_list)
        RES.append(tmp.copy())
    return RES

def get_NL_equ(info_list):
    ANF_List=get_4ANF(info_list)
    show_4NL(ANF_List[0:4])
    RES=NL2LINEAR(ANF_List)
    return RES

def show_4NL(ANF_List):
    var_lst=["x0","x1","x2","x3","x0x1","x0x2","x0x3","x1x2","x1x3","x2x3","x0x2x3","x1x2x3"]
    for i in range(4):
        str_y="y"+str(i)+" = "
        tmp=ANF_List[i]
        for j in range(len(tmp)):
            if(tmp[j]==1):
                str_y=str_y+ "+ "+var_lst[j]
        print(str_y)
        



if __name__=="__main__":
    info_list=[-1,-1,-1,-1]

            



