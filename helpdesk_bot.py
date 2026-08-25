"""
CSC-128 Assignment 1 starter: Rule-based help desk bot
Krista Balling

Run:  streamlit run helpdesk_bot.py
"""
import streamlit as st

# TODO 1: add at least five topics. Each one needs a topic name, a list of
# keywords, and the response text. Two are done for you as a pattern.
RULES = [
    {
        "topic": "hours",
        "keywords": ["hours", "open", "close", "closing"],
        "response": "The library is open Monday through Saturday. Check the library website for current hours.",
    },
    {
        "topic": "library card",
        "keywords": ["card", "library card", "account", "register"],
        "response": "You can get a library card by registering at the front desk with a valid photo ID.",
    },
    {
        "topic": "borrowing",
        "keywords": ["borrow", "book", "renew", "return", "checkout"],
        "response": "Books can be checked out with your library card and renewed through your library account.",
    },
    {
        "topic": "printing",
        "keywords": ["print", "printer", "printing", "copy"],
        "response": "Printing and copying are available at the library using the public computers.",
    },
    {
        "topic": "study rooms",
        "keywords": ["study", "room", "reserve", "reservation", "meeting"],
        "response": "Study rooms can be reserved at the library or through the library website.",
    },
]

# TODO 2: write a fallback that names what the bot can actually do
FALLBACK = "I can help with library hours, library cards, borrowing books, printing, and study rooms. What do you need help with?"

GREETING = "Welcome to the Library Help Desk! I can help with hours, library cards, borrowing books, printing, and study rooms."


def normalize(text):
    """TODO 3: lowercase the text and collapse extra whitespace."""
    return " ".join(text.lower().split())



def match_rule(text):
    """Return the rule whose keywords appear most often in the message."""
    cleaned = normalize(text)
    best_rule = None
    best_score = 0

    for rule in RULES:
        score = sum(1 for word in rule["keywords"] if word in cleaned)

        if score > best_score:
            best_score = score
            best_rule = rule

    return best_rule


def get_response(text):
    """Return the best matching response or the fallback."""
    rule = match_rule(text)

    if rule is None:
        return FALLBACK

    return rule["response"]

def main():
    st.title("Library Help Desk Bot")
    st.caption("You are chatting with an automated assistant, not a person.")

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": GREETING}
        ]

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    user_text = st.chat_input("What do you need help with?")

    if user_text:
        st.session_state.messages.append(
            {"role": "user", "content": user_text}
        )

        with st.chat_message("user"):
            st.write(user_text)

        reply = get_response(user_text)

        st.session_state.messages.append(
            {"role": "assistant", "content": reply}
        )

        with st.chat_message("assistant"):
            st.write(reply)

# TODO 6: store the message history in st.session_state, remembering the
# first-run guard, then redraw it, then handle new input.


if __name__ == "__main__":
    main()
