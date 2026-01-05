
from router import route
from brain import decide_action

while True:
    user_input = input(">> ")
    try:
        decision = decide_action(user_input)
        result = route(decision)
        print(result)
    except Exception as e:
        print("Error:", e)
