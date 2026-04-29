import matplotlib.pyplot as plt

level = 75

plt.figure(figsize = (4,2))
plt.barh([""], [100], color='gray')
plt.barh([""], [level], color='green')

plt.xlim(0,110)
plt.barh([""], [5], left = 100, color = 'black')

plt.title(f"battery {level}%")
plt.axis('off')
plt.show()