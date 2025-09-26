import datetime as dt   # renaming the datetime as dt

now = dt.datetime.now()
year = now.year
# we also got month hour date any module.
month = now.month
day_of_week = now.weekday()
print(year)
# how to create datetime object of your own.

date_of_birth = dt.datetime(year = 1995, month = 12, day = 23)
print(date_of_birth)