# Practical 16: Semantic Network and Forward Chaining

knowledge = {
    "Dog": ["Animal"],
    "Animal": ["Living Thing"],
    "Cat": ["Animal"],
    "Bird": ["Animal"]
}

facts = ["Dog"]

def forward_chaining(facts, knowledge):
    new_facts = facts.copy()

    while True:
        added = False

        for fact in new_facts.copy():
            if fact in knowledge:
                for item in knowledge[fact]:
                    if item not in new_facts:
                        new_facts.append(item)
                        added = True

        if not added:
            break

    return new_facts

result = forward_chaining(facts, knowledge)

print("Initial Fact:", facts)
print("Inferred Facts:", result)