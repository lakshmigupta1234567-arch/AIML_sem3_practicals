# Practical 22: Weather Prediction

temperature = float(input("Enter temperature: "))
humidity = float(input("Enter humidity: "))
cloud = input("Is it cloudy? (yes/no): ").lower()

if humidity > 80 and cloud == "yes":
    print("Prediction: Rainy Weather")

elif temperature > 30 and humidity < 50:
    print("Prediction: Hot and Dry Weather")

elif cloud == "yes":
    print("Prediction: Cloudy Weather")

else:
    print("Prediction: Normal Weather")