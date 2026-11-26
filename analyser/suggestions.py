def get_suggestions(feedback):
    if not feedback:
        return ["No basic issues detected."]

    suggestions = []

    for item in feedback:
        if item not in suggestions:
            suggestions.append(item)

    return suggestions
