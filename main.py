string = input ("Please enter your own word : ")
#take input of character
char = input("Please enetr your own character : ")
i = 0
count = 0
#loop will to find the occurence of character
while(i < len(string)): #condition 1
    count = count +1
    i = i +1
#Display the result
print("the total number of times ",char, "has occured = " , count)

