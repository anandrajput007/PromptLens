def generate_suggestions(prompt):

    suggestions = []

    if len(prompt.split()) < 10:
        suggestions.append("Add more context to your prompt.")

    if "example" not in prompt.lower():
        suggestions.append("Consider adding an example.")

    if "step" not in prompt.lower():
        suggestions.append("Ask the model to respond step-by-step.")

    if "format" not in prompt.lower():
        suggestions.append("Specify the output format.")

    return suggestions