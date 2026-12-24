# Practical 21: Uncertain Reasoning

rules = {
    "Fever": 0.8,
    "Cough": 0.7,
    "Headache": 0.6
}

fever = input("Do you have fever? (yes/no): ").lower()
cough = input("Do you have cough? (yes/no): ").lower()
headache = input("Do you have headache? (yes/no): ").lower()

confidence = 0

if fever == "yes":
    confidence += rules["Fever"]

if cough == "yes":
    confidence += rules["Cough"]

if headache == "yes":
    confidence += rules["Headache"]

confidence = (confidence / sum(rules.values())) * 100

print("Confidence Level:", round(confidence, 2), "%")

if confidence >= 60:
    print("Recommendation: Consult a doctor.")
else:
    print("Recommendation: Insufficient evidence for this rule.")