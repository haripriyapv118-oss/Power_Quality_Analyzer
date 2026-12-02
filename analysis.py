def analyze_voltage(voltage):
    if 207 <= voltage <= 253:
        return "NORMAL"
    else:
        return "ABNORMAL"


def analyze_frequency(frequency):
    if 49 <= frequency <= 51:
        return "NORMAL"
    else:
        return "ABNORMAL"


def analyze_power_factor(pf):
    if 0 <= pf <= 1:
        if pf >= 0.9:
            return "GOOD"
        else:
            return "LOW"
    else:
        return "INVALID"