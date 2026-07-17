import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
# print(tips.head())
# print(tips.tail())

# Scatter Plot
# sns.scatterplot(x='total_bill',y='tip',data=tips)
# plt.title('Scatter Plot of Tota; Bill Vs Tip')
# plt.show()

# Line Plot
# sns.lineplot(x='size',y='total_bill',data=tips)
# plt.title('Line Plot of Total Bill by Size')
# plt.show()

# Bar Plot
# sns.barplot(x='day',y='total_bill',data=tips)
# plt.title('Bar Plot of TOtal Bill by Day')
# plt.show()

# Box Plot
# sns.boxplot(x='day',y='total_bill',data=tips)
# plt.title('Box Plot of TOtal Bill by Day')
# plt.show()


# Violin Plot
# sns.violinplot(x='day',y='total_bill',data=tips)
# plt.title('Violin Plot of TOtal Bill by Day')
# plt.show()


# Histogram with a KDE Curve
# sns.histplot( tips['total_bill'], bins=10, kde=True)
# plt.title('Distribution of Total Bill')
# plt.show()

# Standalone KDE Plot
# sns.kdeplot(data=tips, x = 'total_bill', fill=True)
# plt.title("KDE Plot of Total Bill")
# plt.show()


# Histogram Vs KDE
# sns.histplot(tips['total_bill'],bins=10,kde=True)
# plt.title('Distribution of Total Bill')
# plt.show()

# Pair Plot - Many Relationships at Once
sns.pairplot(tips)
plt.show()