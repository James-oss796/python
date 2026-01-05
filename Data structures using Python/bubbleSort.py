def bubble():
    arrayL = [2, 0, 3 ,4 ,1, 9 ,5 ,6 ,7 ,8, 8, 4, 0]

    for i in range(len(arrayL)):
        for j in range(len(arrayL)-1-i):
            if arrayL[j] > arrayL[j+1]:
                temp = arrayL[j]
                arrayL[j]=arrayL[j+1]
                arrayL[j+1]=temp
    print(arrayL)

bubble()



