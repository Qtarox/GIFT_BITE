def Merge_sort(lst,first,last):
    if(last>first):
        middle=(last+first)//2
        sorted_left_sublist=Merge_sort(lst,first,middle)
        sorted_right_sublist=Merge_sort(lst,middle+1,last)
        whole_sorted_list=Merge(sorted_left_sublist,sorted_right_sublist)
        return whole_sorted_list
    else:
        return lst[first:first+1]

def Merge(lst1,lst2):
    l1=len(lst1)
    l2=len(lst2)
    pointer1=0
    pointer2=0
    final_lst=[]
    while(pointer1<l1 or pointer2<l2):
        if(pointer1<l1 and pointer2<l2):
            if(lst1[pointer1]<lst2[pointer2]):
                final_lst.append(lst1[pointer1])
                pointer1+=1
            else:
                final_lst.append(lst2[pointer2])
                pointer2+=1
        elif(pointer1>=l1):
            final_lst.append(lst2[pointer2])
            pointer2+=1
        else:
            final_lst.append(lst1[pointer1])
            pointer1+=1
    return final_lst

lst=[10,9,8,7,6,7,11,0]

print(Merge_sort(lst,0,len(lst)-1))