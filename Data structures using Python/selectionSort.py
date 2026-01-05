def selection():
    arr=[9,8,7,6,5,4,3,2,1,0]

    for i in range(len(arr)-1):
        minIndex=i
        
        for j in range(i+1, len(arr)):
            
            if arr[j]<arr[minIndex]:
                minIndex=j

        temp = arr[minIndex]
        arr[minIndex] = arr[i]
        arr[i] = temp

    print(arr)


selection()


