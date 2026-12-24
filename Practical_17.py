# Practical 17: Legal Eligibility Checker

age = int(input("Enter your age: "))

print("\nEligibility Results:")

if age >= 18:
    print("Voting: Eligible")
else:
    print("Voting: Not Eligible")

if age >= 18:
    print("Driving: Eligible (subject to licence requirements)")
else:
    print("Driving: Not Eligible")

if age >= 18:
    print("Employment: Adult employment eligibility")
else:
    print("Employment: Minor-specific rules apply")