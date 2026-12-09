import matplotlib.pyplot as plt
from sqlalchemy import values
labels=["Python","C++","Java","C#"]
values=[30,25,20,25]
plt.pie(values,labels=labels)
activities=["study","sleep","exercise","leisure"]
time=[6,8,2,3]
plt.pie(time,labels=activities,autopct="%1.1f%%")
plt.title("daily activity distribution")
plt.show()