from time import ctime, struct_time, time

# The same moment as seconds and as a string
t = time()
print(t)
print(ctime(t))

# Python time as a tuple
time_tuple = (2019, 2, 26, 7, 6, 55, 1, 57, 0)
print(time_tuple)

# Python time as an object
time_obj = struct_time(time_tuple)
print(time_obj)

day_of_year = time_obj.tm_yday
print(day_of_year)
day_of_month = time_obj.tm_mday
print(day_of_month)
