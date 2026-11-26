def detect_patterns(password):
    patterns = []

    # Check repeated characters
    if len(password) >= 3 and len(set(password)) == 1:
        patterns.append("Repeated characters detected.")

    # Check common number sequences
    sequences = [
        "0123456789",
        "9876543210",
        "abcdefghijklmnopqrstuvwxyz",
        "zyxwvutsrqponmlkjihgfedcba",
    ]

    lowered = password.casefold()

    for sequence in sequences:
        if any(
            sequence[i:i + 4] in lowered
            for i in range(len(sequence) - 3)
        ):
            patterns.append("A predictable sequence was detected.")
            break

    # Check common keyboard patterns
    keyboard_patterns = [
        "qwerty",
        "asdfgh",
        "zxcvbn",
    ]

    if any(pattern in lowered for pattern in keyboard_patterns):
        patterns.append("A predictable keyboard pattern was detected.")

    return patterns
