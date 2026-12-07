#!/usr/bin/env python3
"""Open Source Quest: a choose-your-own-adventure about a first contribution."""


def choose(prompt, options):
    """Display numbered options and return the selected option's index."""
    print(f"\n{prompt}")
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")

    while True:
        answer = input("Choose an option: ").strip()
        if answer.isdigit():
            selection = int(answer)
            if 1 <= selection <= len(options):
                return selection
        print(f"Please enter a number from 1 to {len(options)}.")


def play():
    print("=" * 54)
    print("                 OPEN SOURCE QUEST")
    print("=" * 54)
    print(
        "\nYou are Riley, a developer ready to make your first open source "
        "contribution. A friendly project called TinyTasks needs help."
    )

    start = choose(
        "How will you find a good first issue?",
        [
            "Read the contributing guide and look for a beginner-friendly issue.",
            "Pick a random issue and start changing code immediately.",
        ],
    )
    if start == 2:
        print(
            "\nThe issue depends on an unreleased feature, and your change "
            "conflicts with the project's conventions. Frustrated, you give up."
        )
        return bad_ending()

    print(
        "\nThe guide points you to a small bug with clear steps to reproduce. "
        "You set up the project and confirm the bug."
    )

    approach = choose(
        "What do you do before editing?",
        [
            "Ask a focused question in the issue and check how the project tests code.",
            "Rewrite several nearby modules so the fix is more impressive.",
        ],
    )
    if approach == 2:
        print(
            "\nYour huge change is difficult to review and introduces new bugs. "
            "The maintainers ask you to start over, but you abandon the effort."
        )
        return bad_ending()

    print(
        "\nA maintainer confirms the intended behavior. You make a small fix "
        "and add a test for the bug."
    )

    review = choose(
        "The tests pass locally. How do you prepare your pull request?",
        [
            "Review the diff, describe the change, and link the issue.",
            "Skip the review and submit with the title 'stuff'.",
        ],
    )
    if review == 2:
        print(
            "\nReviewers cannot tell what changed or why. They request basic "
            "information, but you ignore the feedback and close the pull request."
        )
        return bad_ending()

    print(
        "\nThe pull request is clear and easy to review. A maintainer suggests "
        "a tiny naming change."
    )

    response = choose(
        "How do you respond to the review?",
        [
            "Thank the reviewer, make the change, and push an update.",
            "Take the feedback personally and refuse to make any changes.",
        ],
    )
    if response == 2:
        print(
            "\nThe discussion stalls, and the pull request is closed without "
            "being merged. You decide the project is not for you."
        )
        return bad_ending()

    print(
        "\nThe update looks good. Your pull request is merged, and the bug is "
        "fixed for everyone using TinyTasks."
    )
    return good_ending()


def good_ending():
    print("\n" + "-" * 54)
    print("GOOD ENDING: FIRST CONTRIBUTION MERGED!")
    print(
        "You learned the project workflow, collaborated with maintainers, "
        "and made a useful contribution. Your open source journey has begun."
    )
    print("-" * 54)


def bad_ending():
    print("\n" + "-" * 54)
    print("BAD ENDING: CONTRIBUTION ABANDONED")
    print(
        "This attempt did not work out, but every contributor starts somewhere. "
        "Take a breath, read the project guidance, and try a smaller step next time."
    )
    print("-" * 54)


def main():
    try:
        play()
    except (EOFError, KeyboardInterrupt):
        print("\n\nQuest ended early. Your next contribution is still out there!")


if __name__ == "__main__":
    main()