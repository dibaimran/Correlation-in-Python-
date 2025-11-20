
import csv
import math

import matplotlib.pyplot as plt
from stats import *

def readfile1(filename):
  with open(filename, newline='') as csvfile:
    filereader = csv.reader(csvfile, delimiter = ',')
    line_count = 0
    revenues = []
    doctorates = []

    for row in filereader:
        if line_count == 0:
            print(f'Column names are {", ".join(row)}')
            line_count += 1
        else:

            revenues.append(float(row[0]))
            doctorates.append(float(row[1]))

            line_count += 1
    print(f'Processed {line_count} lines.')
    return revenues, doctorates

revenues, doctorates = readfile1('CSPhDvsArcade.csv')

print(revenues)
print(doctorates)

'''
#Question 2
plt.plot(range(2000,2010),revenues, linestyle = 'dotted')
plt.ylabel('Revenue')
plt.xlabel('year')
plt.title('Arcade Revenue')
#plt.show()
'''
plt.plot(range(2000,2010),doctorates, linestyle = 'dotted')
plt.ylabel('No of PhDs')
plt.xlabel('year')
plt.title('Arcade Revenue')

plt.show()

plt.scatter(doctorates,revenues)
plt.xlabel('CS PhDs')
plt.ylabel('Arcade Revenues')
plt.title('Correlation between PhDs and Revenues')
plt.show()
#Question 4: find the correlation
# computational formula
def correlation(xlist,ylist):
   ss_x = computational_Sqdev(xlist)
   xx_y = computational_Sqdev(ylist)

   sum_xy = 0
   for i in range(len(xlist)):
        sum_xy += xlist[i]*ylist[i]

   sp_xy = sum_xy - (sum(xlist)*sum(ylist)/len(xlist))
   r = sp_xy/math.sqrt(ss_x*xx_y)
   return r

print(correlation(revenues,doctorates))

#Bonus: definitional formula of correlation
def def_correlation(xlist,ylist):

    zx_zy = 0
    for i in range(len(xlist)):
        zx_zy += zscore(xlist[i],xlist)*zscore(ylist[i],ylist)

    r = zx_zy/(len(xlist)-1)
    return r







#question 5: effect size
def effectSize(list1,list2):
    r_squared = math.pow(correlation(list1,list2),2)

    if r_squared < 0.1:
        print('The effect size is very low')
    elif r_squared > 0.1 and r_squared < 0.5:
        print('The effect size Medium')
    else:
        print('the effect size Large')


effectSize(doctorates, revenues)

#Part 2

cigarettes = [25,35,10,40,85,75,60,45,50]
age_lived = [63,68,72,62,65,46,51,60,55]

plt.scatter(cigarettes,age_lived )
plt.title('Correlation Between Age Lived and Cigarettes Consumption')
plt.xlabel('Cigarettes')
plt.ylabel('age lived')
#plt.show()

#corrlation between cigarettes and age lived
print(correlation(cigarettes,age_lived))
effectSize(cigarettes,age_lived)
print(def_correlation(cigarettes,age_lived))

