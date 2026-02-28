def scramble(word:str) -> int:
    dic = {} # for the store the value of alphabet helpful data structure 
    score = 0 # To calculate the score
    # to open the file
    with open("data.txt","r") as file :

        for line in file : # to iterate throught the file line by line
            clean_line = line.strip() # split is used to remove any unwanted space

            if not clean_line :
                continue

            key,value = clean_line.split(':')

            dic[key.strip()] = value.strip() # to store the value of alphabet in the dictionary
 # to iterate through the dictionary and calculate the score
        for key in word:
            if key in dic :
                score += int(dic[key]) # to add the value of the alphabet to the score
            else :
                score += 0
    special_name = "PUNEETH"
    if word == special_name :
        return score + 100 # to add 100 points if the word is "PUNEETH"
    return score

player1 = str(input("player1: ")).strip().upper()
player2 = str(input("player2: ")).strip().upper()

a = scramble(player1)
b = scramble(player2)
if a > b :
    print(f"player1 wins ! with {a} than player2:{b}")
elif a == b :
    print(f"Tie with of player1:{a} and player2:{b}")
else :
    print(f"player2 wins ! with {b} than player1:{a}")


