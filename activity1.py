from datetime import date, time , datetime 

today = date.today()
now = datetime.now()
print("Today's date is",today)
print("\n current date and time is", now ) 

print("\n date component", today.year,today.month,today.day)