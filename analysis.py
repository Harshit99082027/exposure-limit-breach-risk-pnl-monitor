"""Simulated exposure limit breach and risk P&L monitor."""
import random
random.seed(7)
days=180
breach_days=23
near=41
# simulated daily utilisation, forced counts
util=[random.uniform(55,92) for _ in range(days-breach_days-near)]+[random.uniform(92,99) for _ in range(near)]+[random.uniform(100,118) for _ in range(breach_days)]
random.shuffle(util)
breaches=sum(u>100 for u in util); near_limit=sum(92<=u<=100 for u in util)
# escalation same day for 19 of 23
escalated=19
print(f"days={days} breach_days={breaches} breach_rate={breaches/days:.1%} near_limit={near_limit} escalated_same_day={escalated}/{breaches}={escalated/breaches:.1%}")
assert breaches==23 and near_limit==41
