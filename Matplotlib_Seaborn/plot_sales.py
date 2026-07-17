import pandas as pd
import matplotlib.pyplot as plt


def main():
    sales_data = pd.read_csv('sales_data_large.csv')
    total_sales_by_product = sales_data.groupby('Product Category')['Total Revenue'].sum()
    ax = total_sales_by_product.plot(kind='bar', color='teal', figsize=(10, 6))
    ax.set_xlabel('Product Category')
    ax.set_ylabel('Total Revenue')
    plt.tight_layout()
    plt.savefig('total_sales_by_product.png')
    print('Saved plot to total_sales_by_product.png')


if __name__ == '__main__':
    main()
