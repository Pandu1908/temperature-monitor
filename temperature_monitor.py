print("🌡️ TEMPERATURE MONITOR")

temperature = float(input("Enter temperature in °C: "))

if temperature < 15:
    print("❄️ Temperature is LOW")
elif temperature <= 30:
    print("😊 Temperature is NORMAL")
else:
    print("🔥 Temperature is HIGH")

print("Temperature monitoring completed.")
