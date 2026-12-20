def is_criticality_balanced(temperature : float, neutrons_emitted : float) -> float:

    return True if (temperature < 800) and (neutrons_emitted > 500) and (temperature * neutrons_emitted < 500000) else False


def reactor_efficiency(voltage : int, current : int, theoretical_max_power : int) -> float:

    generated_power = voltage * current

    percentage_value_of_efficiency = (generated_power/ theoretical_max_power) * 100

    if percentage_value_of_efficiency >= 80:
        return 'green'

    elif  60 <= percentage_value_of_efficiency < 80:
        return 'orange'

    elif 30 <= percentage_value_of_efficiency < 60:
        return 'red'

    else:
        return 'black'


def fail_safe(temperature : int, neutrons_produced_per_second : int, threshold : int) -> int:

    if temperature * neutrons_produced_per_second <= 0.9 * threshold:
        return 'LOW'

    elif temperature * neutrons_produced_per_second <= 1.1 * threshold:
        return 'NORMAL'

    else:
        return 'DANGER'


print(fail_safe(temperature=1000, neutrons_produced_per_second=30, threshold=5000))
