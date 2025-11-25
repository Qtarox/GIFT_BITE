import numpy as np
from config.config import DC
def map_array(input): #get the input for next round, calculate the output value for former round SBox
    MAP=[]
    output1=[]
    for i in range(64):
        map_i=4*(i//16)+16*((3*((i%16)//4)+i%4)%4)+i%4
        MAP.append(map_i)
    P_MAP=np.array(MAP)
    revP_MAP=np.zeros(np.shape(P_MAP),dtype=int)
    for i in range(64):
        revP_MAP[P_MAP[i]]=i
    # print(P_MAP)
    # print(output)
    for i in range(64):
        output1.append(input[63-P_MAP[i]])
    output1.reverse()
    return output1

def normal_map(output_r):#input is the y_r, output is x_r+1, and input is in the order of left-most-significant 64,63,62,...,0
    MAP=[]
    output1=[]
    for i in range(64):
        map_i=4*(i//16)+16*((3*((i%16)//4)+i%4)%4)+i%4
        MAP.append(map_i)
    P_MAP=np.array(MAP)
    output_r.reverse()
    input_r1=list(0 for _ in range(64))

    for i in range(64):
        input_r1[P_MAP[i]]=output_r[i]
    # print(P_MAP)
    input_r1.reverse()
    return input_r1

def get_bit(num,i):
    ind=3-i 
    num=num//(2**(ind))
    bit=num%2
    return bit

def compress(output):
    res=[]
    sum=0
    for i in range(64):
        if(i%4==0 and i>0):
            res.append(sum)
            sum=0
        sum=sum*2+output[i]
    res.append(sum)
    return res

def get_input_next(vec):
    output=[]
    # expand
    for i in range(64):
        ind=i//4
        output.append(get_bit(vec[ind],i%4))
    output1=normal_map(output)
    # print(output1)
    output2=compress(output1)
    # hex_out = [hex(num) for num in output2]
    # print(output2)
    return output2

def get_output(vec):# vec 16 element list
    output=[]
    # expand
    for i in range(64):
        ind=i//4
        output.append(get_bit(vec[ind],i%4))
    output1=map_array(output)
    output2=compress(output1)
    # hex_out = [hex(num) for num in output2]
    return output2

def comp_char(DC,print_flg=0):
    res=[]
    len_DC=len(DC)
    for i in DC:
        tmp=[]
        tmp.append(i.copy())
        tmp.append(get_output(i).copy())
        res.append(tmp.copy())
    FINAL_RES=[]
    for i in range(len_DC-1):
        tmp=[]
        tmp.append(res[i][0])
        tmp.append(res[i+1][1])
        FINAL_RES.append(tmp.copy())
    if(print_flg==1):
        print("the full path is:")
        for i in FINAL_RES:
            print(i)    
    return FINAL_RES

def comp_char2(DC,U,V,print_flg=0, ):
    res=[]
    DC1=DC.copy()
    len_DC=len(DC1)
    cnt=0
    for i in DC1:
        tmp=[]
        cnt+=1
        for j in range(16):
            bit=j%4
            ind=j//4
            if((U[cnt][ind]>>bit)&1):
                i[j]^=2
            if((V[cnt][ind]>>bit)&1):
                i[j]^=1
        tmp.append(i.copy())
        tmp.append(get_output(i).copy())
        res.append(tmp.copy())
    FINAL_RES=[]
    for i in range(len_DC-1):
        tmp=[]
        tmp.append(res[i][0])
        tmp.append(res[i+1][1])
        FINAL_RES.append(tmp.copy())
    if(print_flg==1):
        print("the full path is:")
        for i in FINAL_RES:
            print(i)    
    return FINAL_RES
if __name__=="__main__":
    # l1=[0,8,0,8, 0,4,0,4, 0,2,0,2, 0,1,0,1]
    # comp_char(DC)
    print(get_input_next([0, 0, 2, 0, 5,5,0,5, 0,0,0,0, 6,6,0,6]))
    # get_output(l1)