from analysis import analyze_voltage
from analysis import analyze_frequency
from analysis import analyze_power_factor

print("POWER QUALITY ANALYZER")
print("----------------------")

voltage = float(input("Enter Voltage (V): "))
current = float(input("Enter Current (A): "))
frequency = float(input("Enter Frequency (Hz): "))
pf = float(input("Enter Power Factor: "))

apparent_power = voltage * current
real_power = apparent_power * pf
reactive_power = apparent_power * (1 - pf**2)**0.5

print("\n----- RESULTS -----")
print("Voltage:", voltage, "V")
print("Current:", current, "A")
print("Frequency:", frequency, "Hz")
print("Power Factor:", pf)
print("Apparent Power:", apparent_power, "VA")
print("Real Power:", real_power, "W")
print("Reactive Power:", reactive_power, "VAR")
print("\n--- POWER QUALITY REPORT ---")
print("Voltage:", analyze_voltage(voltage))
print("Frequency:", analyze_frequency(frequency))
print("Power Factor:", analyze_power_factor(pf))