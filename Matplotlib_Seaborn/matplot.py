import pandas as pd
import matplotlib.pyplot as plt

sales_data = pd.read_csv('sales_data_large.csv')
# print(sales_data.head())
# print(sales_data.tail())
# print(sales_data.info())

total_sales_by_product = (sales_data.groupby('Product Category')['Total Revenue'].sum())
#print(total_sales_by_product)

#total_sales_by_product.plot(kind='bar', color = 'red')
#plt.xlabel('Product Category')
#plt.ylabel('Total Revenue')
#plt.title('Total Sales By Product')
#plt.show()

# sales_trend = (sales_data.groupby('Date')['Total Revenue'].sum().reset_index())
# plt.plot(sales_trend['Date'],sales_trend['Total Revenue'])
# plt.xlabel('Date')
# plt.ylabel('Total Revenue')
# plt.title('Sales Trend Over Time')
# plt.show()


x = [1,2,3,4]
y = [3,2,1,3]
plt.plot(x,y,linestyle = '--', marker = 'o')
plt.grid(True)
plt.show()
