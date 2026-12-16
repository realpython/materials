from collections import namedtuple

Runner = namedtuple("Runner", "bib_number duration")

runners = []
runners.append(Runner("2528567", 1500))
runners.append(Runner("7575234", 1420))
runners.append(Runner("2666228", 1600))
runners.append(Runner("2425201", 1490))
runners.append(Runner("1235277", 1620))
# Thousands and Thousands of entries later...
runners.append(Runner("2526674", 1906))

# sorted() keeps the original finishing order in runners intact
runners_by_duration = sorted(runners, key=lambda runner: runner.duration)
top_five_runners = runners_by_duration[:5]
print("Top five runners:")
for runner in top_five_runners:
    print(runner)

# Every forty-second runner to cross the finish line wins a gym bag
gym_bag_winners = runners[41::42]
print("Gym bag winners:", gym_bag_winners)  # Empty with only six runners

# runners.sort() would reorder the list in place and lose the finishing order
runners.sort(key=lambda runner: runner.duration)
print("Fastest runner after .sort():", runners[0])
