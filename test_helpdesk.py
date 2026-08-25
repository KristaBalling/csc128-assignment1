from helpdesk_bot import get_response, FALLBACK

CASES = [
    (
        "When does the library CLOSE?",
        "The library is open Monday through Saturday. Check the library website for current hours.",
    ),
    (
        "How do I get a library card?",
        "You can get a library card by registering at the front desk with a valid photo ID.",
    ),
    (
        "Can I renew a book?",
        "Books can be checked out with your library card and renewed through your library account.",
    ),
    (
        "Can I print something here?",
        "Printing and copying are available at the library using the public computers.",
    ),
    (
        "Can I reserve a study room?",
        "Study rooms can be reserved at the library or through the library website.",
    ),
    (
        "What are your hours?",
        "The library is open Monday through Saturday. Check the library website for current hours.",
    ),
    (
        "Where is the printer?",
        "Printing and copying are available at the library using the public computers.",
    ),
    (
        "I need to print a book for my study room reservation",
        "Study rooms can be reserved at the library or through the library website.",
    ),
    ("Do you sell coffee?", FALLBACK),
    ("Where are the elevators?", FALLBACK),
    ("Do you have computers for gaming?", FALLBACK),
]


def run_tests():
    passed = 0

    for message, expected in CASES:
        actual = get_response(message)

        if actual == expected:
            passed += 1
        else:
            print("FAILED")
            print("Message:", message)
            print("Expected:", expected)
            print("Actual:", actual)
            print()

    print(f"{passed} of {len(CASES)} tests passed.")


if __name__ == "__main__":
    run_tests()