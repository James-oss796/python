def Merge(array):

    length = len(array)

    if length<=1:
        return
    
    middle = length/2
    leftArray = [len(array)/2]
    rightArray = [length - middle]
    

    for i in range(length):
        if i<int(middle):
            leftArray[i] = array[i]

        else:
            rightArray[j] = array[i]
            j=j+1

    Merge(leftArray)
    Merge(rightArray)
    MergeSort(leftArray, rightArray, array)

    return array



def MergeSort(leftArray, rightArray, array):
    leftSize = len(array)/2
    rightSize = len(array) - leftSize
    i=0
    l=0
    r=0

    while l<leftSize and r<rightSize:
        if leftArray[l]<rightArray[r]:
            array[i]=leftArray[l]
            i=i+1
            l=l+1
        else:
            array[i]=rightArray[r]
            i=i+1
            r=r+1

    while l<leftSize:
        array[i] = leftArray[l]
        i=i+1
        l=l+1
    while r<rightSize:
        array[i] = rightArray[r]
        i=i+1
        r=r+1






array=[9,8,7,6,5,4,3,2,1,0]

Merge(array)

print(array)








