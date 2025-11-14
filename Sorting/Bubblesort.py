#Bubble Sort
def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr=[35,22,90,4,50,20,30,40,1]
bubble_sort(arr)
print(arr)