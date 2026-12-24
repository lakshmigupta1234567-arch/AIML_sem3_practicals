# Practical 18: Fault Diagnosis

battery = input("Is the battery weak? (yes/no): ").lower()
fuel = input("Is fuel available? (yes/no): ").lower()
engine = input("Is the engine overheating? (yes/no): ").lower()

if battery == "yes":
    print("Diagnosis: Battery problem")

elif fuel == "no":
    print("Diagnosis: Fuel problem")

elif engine == "yes":
    print("Diagnosis: Engine overheating")

else:
    print("Diagnosis: No common fault detected")