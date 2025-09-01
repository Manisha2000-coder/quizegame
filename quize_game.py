print("Welcome to my computer quiz! ")

playing = input("Do you went to play? ")
if playing != "yes":
    quit()
print("okay! Let`s play:)")
score = 0
answer = input("what does cpu stand for? ")

if answer == "center processing unit":
    print("correct")
    score += 1
else:
    print("incorrect")
answer = input("what does gpu stand for? ")     
if answer == "graphic processing unit":
    print("correct")
    score += 1
else:
    print("incorrect")
answer = input("what does ram stand for? ")     
if answer == "random access memory":
    print("correct")
    score += 1
else:
    print("incorrect") 
answer = input("what does rom stand for? ")     
if answer == "read only memory":
    print("correct")
    score += 1
else:
    print("incorrect")
print("You got "+ str(score) + "question correct!") 
print("You got " +str((score/4)*100)+"%.")                   
    
