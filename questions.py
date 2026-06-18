
ques = ["q1",
        "q2",
        "q3","q4","q5"]
ans = ["a1","a2","a3","a4","a5"] # enter only in lower cap


def match():
    for i in range(len(ques)):    #range can be changed to list name too with few more changes
        print(ques[i],"\n")
        answer = input("Enter your response: ")
        if answer.lower() != ans[i]:
            print("you lost!")
            break
        elif answer.lower() == ans[len(ans)-1]:
            print("Congratulations!!! You won", (i+1)*1000, "and completed the game!")
        else:
            print("You won", (i+1)*1000, "rs. Congratulations!\nHere is your next question\n" )








