import numpy as np
import matplotlib.pyplot as plt

days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
prices = np.array([150, 152, 148, 155, 160])
x = np.arange(len(days))
moving_average_window = 3
moving_average = np.convolve(
    prices,
    np.ones(moving_average_window) / moving_average_window,
    mode='valid',
)

print("Average stock price for the week:", np.mean(prices))
print("Maximum stock price for the week:", np.max(prices))
print("Minimum stock price for the week:", np.min(prices))
print("Standard deviation of stock prices for the week:", np.std(prices))

fig, axes = plt.subplots(2, 3, figsize=(16, 9), constrained_layout=True)

axes[0, 0].plot(x, prices, marker='o', label='Daily price')
axes[0, 0].set_title('Stock Prices for the Week')
axes[0, 0].set_ylabel('Stock price')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

axes[0, 1].bar(x, prices, color='orange')
axes[0, 1].set_title('Daily Prices (Bar Chart)')
axes[0, 1].set_ylabel('Stock price')

axes[0, 2].pie(prices, labels=days, autopct='%1.1f%%', startangle=90)
axes[0, 2].set_title('Share of Weekly Prices')

axes[1, 0].scatter(x, prices, color='red')
axes[1, 0].set_title('Daily Prices (Scatter Plot)')
axes[1, 0].set_ylabel('Stock price')

axes[1, 1].hist(prices, bins=5, color='green', alpha=0.7, edgecolor='black')
axes[1, 1].set_title('Distribution of Stock Prices')
axes[1, 1].set_xlabel('Stock price')
axes[1, 1].set_ylabel('Frequency')

axes[1, 2].plot(
    x[moving_average_window - 1:],
    moving_average,
    marker='o',
    color='purple',
)
axes[1, 2].set_title(f'{moving_average_window}-Day Moving Average')
axes[1, 2].set_ylabel('Average stock price')
axes[1, 2].set_xlabel('Day the window ends')
axes[1, 2].set_xticks(x[moving_average_window - 1:])
axes[1, 2].set_xticklabels(days[moving_average_window - 1:], rotation=30, ha='right')
axes[1, 2].grid(True, alpha=0.3)

for ax in (axes[0, 0], axes[0, 1], axes[1, 0]):
    ax.set_xticks(x)
    ax.set_xticklabels(days, rotation=30, ha='right')
    ax.set_xlabel('Day')

fig.suptitle('Weekly Stock Price Analysis')
plt.show()
