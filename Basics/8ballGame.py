import random

def getAnswer(num):
    if num == 1:
        return 'It is certain'
    elif num==2:
        return 'it is decidedly so'
    elif num ==3:
        return 'Yes'
    elif num==4:
        return 'Reply hazy try again'
    elif num==5:
        return 'Ask again later'
    elif num ==6:
        return 'Concentrate and try again'
    elif num == 7:
        return 'My reply is a no'
    elif num == 8:
        return 'Outlook not so good'
    elif num == 9:
        return 'very doubtful'
    
r = random.randint(1, 9)
fortune = getAnswer(r)
print(fortune)