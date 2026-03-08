#In this project,we will build a mini AI charbot that can interact with users.the chatbot will understand simple messages like "hello ","motivate",or,any question that user want to ask to this chartbot....
#[this is rule-based chartbot, doesn't use real AI models yet,but it behaves intelligently using python topic........]


#date time function to use this project 
import datetime
import time

username = input("Enter your name:")
presenttime = datetime.datetime.now().hour


if 5 <= presenttime < 12:
    print("good morning!",username)
elif 12 <= presenttime < 17:
    print("good after noon!",username)
elif 17 <= presenttime < 22:
    print("good evening!",username)
else:
    print("good night!",username)


print("   (:  Hello! I am your chatbot. Type 'bye' to exit.   ")


#creating memory of this chatbot

memory ={
    "hello":"hii,welcome.. how can i help you?",
    "how are you":"I am very fine. Thanks for asking!",
    "what is your name?":"I am a simple Python chatbot..",
    "motivate me":" Sure !Great programmers aren’t born. They are built one line of code at a time.",

}
#get response of chatbot
def getmemory(userquestion):
    username = userquestion.lower()
    for eachquesiton in memory:
        if eachquesiton in userquestion:
            return memory[eachquesiton]
    return "sorry! i don't understand that....."
    


#take user input 
while True:
    user = input("You can ask any question:: ")
   

    if "bye" in user.lower():
        print("Bot Responses:","Goodbye ! have a nice day!")
        break
   
    callmemory = getmemory(user)
    print("Bot Responses:",callmemory)