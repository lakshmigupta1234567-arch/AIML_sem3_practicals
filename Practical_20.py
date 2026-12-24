# Practical 20: Bayesian Network

p_burglary = 0.001
p_earthquake = 0.002

p_alarm_b_e = 0.95
p_alarm_b_ne = 0.94
p_alarm_nb_e = 0.29
p_alarm_nb_ne = 0.001

p_alarm = (
    p_burglary * p_earthquake * p_alarm_b_e
    + p_burglary * (1-p_earthquake) * p_alarm_b_ne
    + (1-p_burglary) * p_earthquake * p_alarm_nb_e
    + (1-p_burglary) * (1-p_earthquake) * p_alarm_nb_ne
)

print("Probability of Alarm:", p_alarm)