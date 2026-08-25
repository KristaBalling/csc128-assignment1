# Library Help Desk Bot

A rule-based Streamlit chatbot that helps users with library hours, library cards, borrowing books, printing, and study rooms.

## How to Run

Install Streamlit:

pip install streamlit

Run the bot:

streamlit run helpdesk_bot.py

Run the tests:

python test_helpdesk.py

## Failure Cases

### 1. Bathroom mistaken for study room

Message: Where is the bathroom?

Bot response: Study rooms can be reserved at the library or through the library website.

Why it failed: The matcher found the keyword "room" inside the word "bathroom" and incorrectly classified the message as a study room question.

### 2. Different wording for library hours

Message: What time do you shut?

Bot response: I can help with library hours, library cards, borrowing books, printing, and study rooms. What do you need help with?

Why it failed: The user asked about closing time without using any of the keywords the hours rule recognizes.

### 3. Different form of a printing keyword

Message: Where can I make copies?

Bot response: I can help with library hours, library cards, borrowing books, printing, and study rooms. What do you need help with?

Why it failed: The printing rule contains the keyword "copy," but simple substring matching does not recognize "copies" as the same word.

## What I Would Improve

With more time, I would improve the matching so the bot understands variations of words and avoids matching keywords that only appear inside unrelated words.