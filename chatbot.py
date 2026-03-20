import os

print("Starting script...")

# Load template safely
def load_template(path):
    full_path = os.path.join(os.getcwd(), path)
    print("Loading:", full_path)
    with open(full_path, "r", encoding="utf-8") as f:
        return f.read()

# Load prompts
zero_template = load_template("prompts/zero_shot_template.txt")
one_template = load_template("prompts/one_shot_template.txt")

queries = [
"How do I track my order?",
"My discount code is not working",
"Can I cancel my order?"
]

# Fake responses
def get_response(q):
    return "Please check your account or contact support."

# Write results
output_file = "eval/results.md"

with open(output_file, "w", encoding="utf-8") as f:
    print("Writing file...")

    f.write("| Query | Method | Response |\n")
    f.write("|-------|--------|----------|\n")

    for q in queries:
        f.write(f"| {q} | Zero-Shot | {get_response(q)} |\n")
        f.write(f"| {q} | One-Shot | {get_response(q)} |\n")

print("Done  Check eval/results.md")