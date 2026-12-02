import numpy as np

def calculate_thd(harmonics):
    fundamental = harmonics[0]

    if fundamental == 0:
        return 0

    harmonic_sum = sum(h ** 2 for h in harmonics[1:])

    thd = (np.sqrt(harmonic_sum) / fundamental) * 100

    return thd


def assess_power_quality(voltage, frequency, power_factor, thd):

    if thd > 5 or voltage < 207 or voltage > 253 or frequency < 49.5 or frequency > 50.5 or power_factor < 0.8:
        return "Poor Power Quality"

    elif thd > 3 or voltage < 218.5 or voltage > 241.5:
        return "Moderate Power Quality"

    else:
        return "Good Power Quality"

    
    
def calculate_power_parameters(voltage, current, power_factor):

    apparent_power = voltage * current

    real_power = apparent_power * power_factor

    reactive_power = apparent_power * (1 - power_factor**2)**0.5

    return apparent_power, real_power, reactive_power



def calculate_harmonics(amplitude):

    third_harmonic = amplitude * 0.15

    fifth_harmonic = amplitude * 0.10

    seventh_harmonic = amplitude * 0.05

    return third_harmonic, fifth_harmonic, seventh_harmonic