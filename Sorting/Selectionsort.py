#Selection Sort
def selection_sort(arr):
    for i in range(len(arr)):
        min=i
        for j in range(i+1,len(arr)):
            if arr[j]<arr[min]:
                min=j
        arr[i],arr[min]=arr[min],arr[i]
    return arr
arr=[36,22,90,4,50,20,30,40,1]
selection_sort(arr)
print(arr)