# ======================================
# DECODELABS RULE-BASED AI CHATBOT
# ======================================

print("=" * 55)
print("🤖AI CHATBOT")
print("Type 'bye' to exit")
print("=" * 55)

# KNOWLEDGE BASE

knowledge_base = {

    # Greetings
    ("hi", "hello", "hey", "good morning", "good evening"):
        "Hello! Nice to meet you.",

    # Name
    ("name", "your name"):
        "My name is DecodeLabs AI Bot.",

    # Status
    ("how are you", "how are you doing"):
        "I am doing great. Thanks for asking!",

    # Course
    ("course", "ai project", "artificial intelligence"):
        "This is a Rule-Based AI Chatbot project.",

    # Help
    ("help",):
        "You can ask me about AI, Python, jokes, time, date, motivation, and more.",

    # Thanks
    ("thanks", "thank you"):
        "You're welcome!",

    # Joke
    ("joke", "funny"):
        "Why do programmers hate nature? Too many bugs.",

    # Motivation
    ("motivate me", "motivation", "inspire me"):
        "Success comes from consistency, not perfection.",

    # Python
    ("python",):
        "Python is a powerful programming language used in AI, Web Development, and Data Science.",

    # AI
    ("what is ai", "artificial intelligence"):
        "Artificial Intelligence enables machines to simulate human intelligence.",

    # Machine Learning
    ("machine learning",):
        "Machine Learning is a branch of AI where systems learn from data.",

    # Data Science
    ("data science",):
        "Data Science involves extracting insights from data using statistics and programming.",

    # College
    ("college",):
        "I hope your projects and internships are going well!",

    # Internship
    ("internship",):
        "Internships help you gain real-world experience and improve your skills.",

    # Skills
    ("skills",):
        "Python, AI, Machine Learning, SQL, Web Development, and Communication are valuable skills.",

    # Career
    ("career",):
        "Building projects and maintaining a strong GitHub profile can improve career opportunities.",

    # GitHub
    ("github",):
        "GitHub is a platform used to host and manage code repositories.",

    # Weather
    ("weather",):
        "I cannot check live weather yet, but you can connect a Weather API later.",

    # Favorite Language
    ("favorite language",):
        "As an AI bot, I like Python because it is beginner-friendly.",

    # Creator
    ("who created you", "creator"):
        "I was created using Python and rule-based logic.",

    # AI Engineer
    ("ai engineer",):
        "An AI Engineer builds intelligent systems using machine learning and software engineering.",

    # DecodeLabs
    ("decodelabs",):
        "DecodeLabs provides industrial training and project-based learning.",

    # Time
    ("time",):
        "I cannot show live time yet, but this feature can be added.",

    # Date
    ("date",):
        "I cannot show today's date yet, but this can be added using Python datetime.",

    # Bye
    ("bye", "exit", "quit"):
        "Goodbye! Have a great day."
}

# ==========================
# CHAT LOOP
# ==========================

while True:

    user = input("\nYou: ").lower().strip()

    matched = False

    for keywords, response in knowledge_base.items():

        if any(keyword in user for keyword in keywords):

            print("Bot:", response)

            matched = True

            if user in ["bye", "exit", "quit"]:
                exit()

            break

    if not matched:
        print("Bot: Sorry, I don't understand that. Try asking something else.")