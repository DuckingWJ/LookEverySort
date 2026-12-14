
def insertSort(arr):
    snapshots = [{arr[:]:-1}]
    for i in range(1, len(arr)):
        for j in range(i, 0, -1):
            if arr[j-1] > arr[j]:
                arr[j],arr[j-1] = arr[j-1],arr[j]
                snapshots.append({arr[:]:j})                
                break
    return snapshots


def selectSort(arr):
    snapshots = [{arr[:]:-1}]
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
                snapshots.append({arr[:]:min_idx})
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        snapshots.append({arr[:]:i})
    return snapshots


def mergeSort(arr, l, r):
    if r == l:
        return [arr[:]]

    snapshots = [arr[:]]  # 初始化快照列表

    mid = (l + r) >> 1
    snapshots += mergeSort(arr, l, mid)
    snapshots += mergeSort(arr, mid+1, r)

    i, j = l, mid+1
    sorted_res = []
    while i <= mid and j <= r:
        if arr[i] < arr[j]:
            sorted_res.append(arr[i])
            i += 1
        else:
            sorted_res.append(arr[j])
            j += 1
    while i <= mid:
        sorted_res.append(arr[i])
        i += 1
    while j <= r:
        sorted_res.append(arr[j])
        j += 1
    arr[l:r+1] = sorted_res
    snapshots.append(arr[:])
    return snapshots

def bubbleSort(arr):
    snapshots = [arr[:]]
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                snapshots.append(arr[:])
    return snapshots