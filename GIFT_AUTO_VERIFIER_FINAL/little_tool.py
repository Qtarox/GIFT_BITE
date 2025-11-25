def Bubble_sort(lst):
    n=len(lst)
    k=0
    while(k<n):
        for i in range(n-1):
            if(lst[i]>lst[i+1]):
                # swap(lst[i],lst[i+1])
                tmp=lst[i]
                lst[i]=lst[i+1]
                lst[i+1]=tmp
        k=k+1
    return lst
lst=[10,9,8,7,6,7,11,0]
print(Bubble_sort(lst))