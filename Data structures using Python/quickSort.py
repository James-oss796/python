def Quick(array, start, end):
    if end<=start:
        return
    
    pivot = partition(array, start, end)
    Quick(array, start, pivot-1)
    Quick(array, pivot+1, end)

    return array

def partition(array, start, end):
    pivot = array[end]
    i=start-1

    for j in range(start, end):
        if array[j]<pivot:
            i=i+1
            temp = array[j]
            array[j] = array[i]
            array[i] = temp

    i=i+1
    temp = array[i]
    array[i] = array[end]
    array[end] = temp

    return i





array = [9,8,7,6,5,4,3,2,1,0]

Quick(array, 0, len(array)-1)

print(array)