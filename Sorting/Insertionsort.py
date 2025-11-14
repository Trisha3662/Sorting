#Insertion sort
def insertion_sort(arr):
    for i in range(len(arr)):
        k=arr[i]
        j=i-1
        while j>=0 and arr[j]>k:
            arr[j+1]=arr[j]
            j=j-1
        arr[j+1]=k
    return arr
arr=[36,22,90,4,50,20,30,40,1]
insertion_sort(arr)
print(arr)