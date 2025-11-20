import time
import math
import random
import pylab
import scipy
import matplotlib.pyplot as plot
def frequency_Counter(list):
  freq = {}
  for i in list:
    # this line of code checks if i is already in the list and returns the key
     freq[i]=freq.get(i,0)+1
  return freq

def mode(list):
    this_list = frequency_Counter(list)
    freq_max = max(this_list.values())
    modes = []
    for key,value in this_list.items():
        if value == freq_max:
            modes.append(key)
    #this_list.get
    return modes
def mean(list):
    counter = 0
    for i in list:
        counter = counter+i

    meann = counter/len(list)
    return meann

def median(list):
    list_sorted = sorted(list)
    a = len(list_sorted)

    if a % 2 == 1:
        return list_sorted[a//2]
    else:
        med = (list_sorted[a//2-1]+list_sorted[a//2])/2
        return med


#Question 2: Sum of Squared Deviation scores

def standard_Sqdev(list):
    counter = 0
    mean1 = mean(list)
    for i in list:
        counter = counter + pow((i-mean1),2)
    return counter

def computational_Sqdev(list):
    sum_x2 = 0
    sum_x = 0;
    n = len(list)
    for i in list:
        sum_x2 = sum_x2 + pow(i,2)
        sum_x = sum_x + i
    ss = sum_x2 - pow(sum_x,2)/n
    return ss


#Question3: variance and standard deviation
def standard_dev(list, data_type):
    if data_type not in ['population', 'sample']:
        raise ValueError("You should enter either population or sample")
    ss = standard_Sqdev(list)
    n = len(list)
    var = 0
    standard_dev = 0
    if data_type == 'population':
        var = 1/n * ss
        standard_dev = math.sqrt(var)
    elif data_type == 'sample':
        var = 1/(n-1) * ss
        standard_dev = math.sqrt(var)

    return standard_dev

def variance(list, data_type):
    if data_type not in ['population', 'sample']:
        raise ValueError("You should enter either population or sample")
    ss = standard_Sqdev(list)
    n = len(list)
    var = 0
    standard_dev = 0
    if data_type == 'population':
        var = 1/n * ss
        standard_dev = math.sqrt(var)
    elif data_type == 'sample':
        var = 1/(n-1) * ss
        standard_dev = math.sqrt(var)

    return var



#Question 4
def statistics(list, data_type):
    if data_type not in ['population', 'sample']:
        raise ValueError("You should enter either population or sample")
    mean1 = mean(list)
    median1 = median(list)
    mode1 = mode(list)
    maximum = max(list)
    minimum = min(list)

    variance1= variance(list,data_type)
    standard_dev1 = standard_dev(list, data_type)

    print("Mean: " + str(mean1))
    print(f"Median: {median1}")
    print(f"Mode: {mode1}")
    print(f"Variance: {variance1}")
    print(f"Standard Deviation: {standard_dev1}")
    print(f"Max: {maximum}")
    print(f"Min: {minimum}")




#Question5
#Calculate proportions under the normal curve

def gaussian(x, mu, sigma):
    factor1 = (1.0/(sigma*((2*pylab.pi)**0.5)))
    factor2 = pylab.e**-(((x-mu)**2)/(2*sigma**2))
    return factor1*factor2

def checkEmpirical(numTrials):
    values = [1,1.96,2,2.58]
    for t in range(numTrials):
        mu = random.randint(-10, 10)
        sigma = random.randint(1, 10)
        print('For mu =', mu, 'and sigma =', sigma)


        for numStd in values:
            area = scipy.integrate.quad(gaussian, mu-numStd*sigma,
                                        mu+numStd*sigma,
                                        (mu, sigma))[0]
            print('  Fraction within', numStd, 'std =',
                  round(area, 4))



#Question 6 / Extra Credit

def cumulative_stats(list1):
    freqs = frequency_Counter(list1)
    keys = list(freqs.keys())
    frequencies = list(freqs.values())
    percent = []
    n = len(list1)
    cum_freqs = []
    counter = 0
    for i in frequencies:
        percent.append(str((i/n) * 100)+"%")
        counter = counter + i
        cum_freqs.append(counter)
    print(f"Freqs: {frequencies}")
    print(f"percentages: {percent}")
    print(f"cumulative freqs: {cum_freqs}")



#funcrion for calculating the z_score
def zscore(x,list):
    _mean = mean(list)
    st_dev = standard_dev(list,'sample')
    z = (x - _mean)/st_dev
    return z




