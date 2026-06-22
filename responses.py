def get_bot_response(user_message):
    message = user_message.lower().strip()

    responses = {
        "hello": "Hi! How can I help you today?",
        "hi": "Hello! Welcome to our chatbot.",
        "hey": "Hey! How can I assist you?",
        "how are you": "I am doing great. Thanks for asking!",
        "what is your name": "I am an AI-powered chatbot built using Python and Flask.",
        "who are you": "I am a simple customer support chatbot.",
        "services": "We provide customer support and answer FAQs.",
        "contact": "You can contact us at support@example.com.",
        "email": "Our support email is support@example.com.",
        "timing": "Our working hours are 9 AM to 6 PM, Monday to Saturday.",
        "hours": "We are available from 9 AM to 6 PM.",
        "location": "We are located in Bangalore, India.",
        "help": "Sure! Ask me about services, timings, contact, or location.",
        "bye": "Goodbye! Have a nice day."
    }

    for key in responses:
        if key in message:
            return responses[key]

    return "Sorry, I didn't understand that. Please ask something else."