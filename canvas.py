"""Ask nine questions and write a one-page lean canvas."""

SECTIONS = ["Problem", "Customer segments", "Unique value proposition", "Solution", "Channels",
            "Revenue streams", "Cost structure", "Key metrics", "Unfair advantage"]


def render(name, answers):
    body = "".join(f"## {s}\n{answers.get(s) or '_To be decided_'}\n\n" for s in SECTIONS)
    return f"# Lean canvas: {name}\n\n{body}"


if __name__ == "__main__":
    name = input("Idea name: ")
    answers = {s: input(f"{s}: ") for s in SECTIONS}
    with open("lean_canvas.md", "w", encoding="utf-8") as f:
        f.write(render(name, answers))
    print("saved lean_canvas.md")
