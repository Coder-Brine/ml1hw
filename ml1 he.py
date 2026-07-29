from nltk.chat.util import Chat, reflections

reflections = {
    "i am": "you are",
    "i was": "you were",
    "i": "you",
    "i'm": "you are",
    "i'd": "you would",
    "i've": "you have",
    "i'll": "you will",
    "my": "your",
    "you are": "I am",
    "you were": "I was",
    "you've": "I have",
    "your": "my",
    "you": "me",
    "me": "you"
}

chats = [

    [
        r"hi|hello|hey",
        ["Hello!", "Hi there!", "Welcome!"]
    ],

    [
        r"what is your name ?",
        ["My name is Jaruvis Bot."]
    ],

    [
        r"how are you ?",
        ["I am doing well."]
    ],

    [
        r"(.*) python(.*)",
        ["Python is one of my favorite programming languages."]
    ],

    [
        r"bye",
        ["Goodbye!", "See you later!"]
    ]

]

chatbot = Chat(chats, reflections)

print("Type 'bye' to quit.")
chatbot.converse()