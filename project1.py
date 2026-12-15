print("hlo wlcm to your  chatbot")

#chatbot memory creation { dictionary of responses}

responses = {
    "hello": "Hi, welcome. How can i help you?",
    "how are you":"i am very fine .Thankyou",
    "who are you":" i am smart AI chatbot",
    "motivate me": "keep going!!",
    "happy": "great to hear that",
    "functions ky hote hai": "jakr ch 7 padho",
}


#Method/Function to get response of ChatBot

def getResponseOfBot(userQuestion):
    userQuestion= userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]

        return "I am not able to tell that yet. i am still in learning mod."


#take user input

while True:
    userInput= input("please ask your questions:")
    reply= getResponseOfBot(userInput)
    print("Bot response : ", reply)

    if  "bye" in userInput.lower():
        break