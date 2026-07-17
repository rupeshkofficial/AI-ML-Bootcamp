import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
# print(tips.head())
# print(tips.tail())

sns.scatterplot(x='total_bill',y='tip',data=tips)
plt.title('Scatter Plot of Tota; Bill Vs Tip')
plt.show()