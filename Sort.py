import math

def insertSort(arr,l,r):
    snapshots = [{"values":arr[:],"keyIndex":-1}]
    for i in range(l+1, r+1):
        snapshots.append({"values":arr[:],"keyIndex":i})   
        for j in range(i, l, -1):
            snapshots.append({"values":arr[:],"keyIndex":j})   
            if arr[j-1] > arr[j]:
                arr[j],arr[j-1] = arr[j-1],arr[j]               
            else:
                break
    return snapshots


def selectSort(arr):
    snapshots = [{"values":arr[:],"keyIndex":-1}]
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            snapshots.append({"values":arr[:],"keyIndex":min_idx})
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        snapshots.append({"values":arr[:],"keyIndex":i})
    return snapshots


def mergeSort(arr, l, r):
    if r == l:
        return [{"values":arr[:],"keyIndex":l}]

    mid = (l + r) >> 1
    snapshots = [{"values":arr[:],"keyIndex":mid}]  # 初始化快照列表
    snapshots += mergeSort(arr, l, mid)
    snapshots += mergeSort(arr, mid+1, r)

    i, j = l, mid+1
    sorted_res = []
    while i <= mid and j <= r:
        if arr[i] < arr[j]:
            sorted_res.append(arr[i])
            snapshots.append({"values":arr[:],"keyIndex":i})
            i += 1
        else:
            sorted_res.append(arr[j])
            snapshots.append({"values":arr[:],"keyIndex":j})
            j += 1
            
    while i <= mid:
        sorted_res.append(arr[i])
        snapshots.append({"values":arr[:],"keyIndex":i})
        i += 1
    while j <= r:
        sorted_res.append(arr[j])
        snapshots.append({"values":arr[:],"keyIndex":j})
        j += 1
        
    arr[l:r+1] = sorted_res
    snapshots.append({"values":arr[:],"keyIndex":mid})
    return snapshots

def bubbleSort(arr):
    snapshots = [{"values":arr[:],"keyIndex":-1}]
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
            snapshots.append({"values":arr[:],"keyIndex":j+1})
    return snapshots

def insertMergeSort(arr,l,r):
    if r - l + 1 < math.log(len(arr)):
        return insertSort(arr,l,r)

    mid = (l + r) >> 1
    snapshots = [{"values":arr[:],"keyIndex":mid}]  # 初始化快照列表
    snapshots += insertMergeSort(arr, l, mid)
    snapshots += insertMergeSort(arr, mid+1, r)

    i, j = l, mid+1
    sorted_res = []
    while i <= mid and j <= r:
        if arr[i] < arr[j]:
            sorted_res.append(arr[i])
            snapshots.append({"values":arr[:],"keyIndex":i})
            i += 1
        else:
            sorted_res.append(arr[j])
            snapshots.append({"values":arr[:],"keyIndex":j})
            j += 1
            
    while i <= mid:
        sorted_res.append(arr[i])
        snapshots.append({"values":arr[:],"keyIndex":i})
        i += 1
    while j <= r:
        sorted_res.append(arr[j])
        snapshots.append({"values":arr[:],"keyIndex":j})
        j += 1
        
    arr[l:r+1] = sorted_res
    snapshots.append({"values":arr[:],"keyIndex":mid})
    return snapshots