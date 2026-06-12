from nltk.chat.util import Chat, reflections

pairs = [
    ["hello", "Hi there!"],
    ["how are you", "I'm just a bot, but I'm fine!"],
    ["quit", "Bye! Have a great day!"]
]

chatbot = Chat(pairs, reflections)
chatbot.converse()
