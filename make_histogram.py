import matplotlib.pyplot as plt
x =[20,30,40,50,60,22,56,87,90,100]
plt.hist(x, bins=5, color='green', edgecolor='black')
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.title("Histogram")
plt.show()