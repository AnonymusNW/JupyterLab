import matplotlib.pyplot as plt
import csv
from matplotlib import colors

x = []
y = []
z = []

with open('weather_data.csv','r') as csvfile:
    data_list = list(csv.reader(csvfile, delimiter=','))
    data_list = data_list[1:]
    data_list.sort(key = lambda x: float(x[0]))
    for row in data_list[1:]:
        if(row[2] == "bad"):
            plt.plot(float(row[0]), float(row[1]), row[2] == "bad", color='r', linestyle = 'None', marker = 'o')
        else:
            plt.plot(float(row[0]), float(row[1]), row[2] == "good", color='g', linestyle = 'None', marker = 'o')


plt.xticks(rotation = 25)
plt.xlabel('Precipation')
plt.ylabel('Temperature(°C)')
plt.title('Weather Report', fontsize = 20)
plt.grid()
plt.legend()
plt.show()