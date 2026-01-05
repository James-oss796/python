def insertion():
    array=[2, 9, 1, 3, 4, 6, 0, 7, 8]
    for i in range(len(array)):
        key=array[i]
        j=i-1
        while j>=0 and array[j] > key:
            array[j+1] = array[j]
            j=j-1
        array[j+1] = key
    print(array)

insertion()