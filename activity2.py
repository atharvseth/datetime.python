import random
import time 

def getrandomdate(startDate,endDate):
    print("printing random between", startDate,"and",endDate)
    randomGenereter = random.random()
    dateFormat = '%m/%d/%Y'

    startTime = time.mktime(time.strptime(startDate,dateFormat))
    endTime = time.mktime(time.strptime(endDate, dateFormat))

    randomTime = startTime + randomGenereter * (endTime - startTime)

    randomDate = time.strftime(dateFormat ,time.localtime(randomTime))
    return randomDate
print("random date =" , getrandomdate("1/1/2016", "12/12/2018"))
 
