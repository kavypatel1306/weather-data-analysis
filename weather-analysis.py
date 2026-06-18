# Weather Data Analysis Using NumPy
import numpy as np

temp = np.random.randint(15,46,360)

highest_temp = np.max(temp)
print(f"highest temp of the year is :{highest_temp}")

lowest_temp = np.min(temp)
print(f"lowerst temp of the year is :{lowest_temp}")

avg_temp = np.mean(temp)
print(f"average temp of the year is :{avg_temp}")

median_temp = np.median(temp)
print(f"median temp of the year is : {median_temp}")

Standard_deviation = np.std(temp)
print(f"standard deviation of year is : {Standard_deviation}")

hotdays = 0
colddays = 0
pleasantdays = 0 

for i in temp:
    
    if i > 40:
        hotdays+=1
    elif i < 20:
        colddays+=1
    else:
        pleasantdays+=1

print(f"in this year we have total hot days are :{hotdays}")
print(f"in this year we have total cold days are :{colddays}")
print(f"in this year we have total pleasant days are :{pleasantdays}")

temp = temp.reshape(12,30)

a = 1
b = 1
c = 1

AvgOfMonth = np.mean(temp,axis = 1,keepdims=True)

for i in AvgOfMonth:
    print(f"month no {a} avg is : {i}")
    a+=1

maxofmonth =np.max(temp,axis = 1,keepdims=True)

for i in maxofmonth:
    print(f"month no {b} maximum temp is : {i}")
    b+=1

minofmonth = np.min(temp,axis=1,keepdims=True)

for i in minofmonth:
    print(f"month no {c} minimum temp is : {i}")
    c+=1

AvgOfMonth = np.ravel(AvgOfMonth)
print(AvgOfMonth)
hotest_month_temp = np.max(AvgOfMonth,keepdims=True) 
hotest_month = np.argmax(AvgOfMonth,keepdims=True)
print(f"hotest monnth of the year is this : {hotest_month+1} and that month temp is {hotest_month_temp}")

coldest_month_temp = np.min(AvgOfMonth,keepdims=True)
coldest_month = np.argmin(AvgOfMonth,keepdims=True)
print(f"coldest month of the year is :{coldest_month+1} and that month avg temp is {coldest_month_temp}")
