import string 
import sys
#importing string allows us to use string.punctuation
#this lets us identify punctuation characters easily

#load a text file as a string
def loadTextFile(file):
    with open(file) as f:
        return f.read().strip()

#this function verifies if user wants to exit the program
def verifyExit(inputString):
    if inputString.lower().strip() == 'q':
        sys.exit(0)

#this function finds the hidden message in the text
#it removes whitespace and puts all letters into a single string
#it then loops through the letters looking for punctuation
def findMessage(text,numLetters):
    text = ''.join(text.split())
#loop through the letters by the amount specified

#i tells us how many letters after the punctuation to look for
#so if i = 1, we take the first letter after each punctuation, and so on
#we loop through the text character by character
#we store the letters we find in translation based on the value of i
    for i in range(1,numLetters + 1):
        translation = ' '
        count = 0
        foundPunc = False
        for character in text:
            if character in string.punctuation:
                count = 0
                foundPunc = True
            elif foundPunc:
                count += 1
            if count == i:
                translation += character 
    return translation

#this function displays the final message to the user
def display(fullMessageList):
    message = ' '.join(fullMessageList)
    assert message != ""
    print(message)

#main function
#this loads the ciphertext from the file in the folder
def main():
    CIPHER_TEXT_ADDRESS = "./message.txt"
    cipherText = loadTextFile(CIPHER_TEXT_ADDRESS)
    print("The message is:\n\n")
    print(cipherText)
    print()
    
    #main loop
    #this asks the user how many letters after punctuation to examine
    #numLetters controls which ltter after punctuation we look for
    while True:
        print("Enter 'Q' into the program if you wish to exit")
        numLetters = input("How many letters after the punctuation marks would you like to examine? ")
        
        #verify if user wants to exit
        verifyExit(numLetters)
        if numLetters.isdigit():
            numLetters = int(numLetters)
        else:
            print("\nPlease Try again and Input a Whole Number")
            continue
        
        #this calls the function to find the hidden message
        #and then prints the message it to the user
        messageList = findMessage(cipherText,numLetters)
        print("The message from this is:\n\n")
        display(messageList)
        print()

main()