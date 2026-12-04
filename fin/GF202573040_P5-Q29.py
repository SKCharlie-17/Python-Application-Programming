
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------------1--------------------
p = np.array([
    [100, 102, 101, 105, 107, 106, 110, 108, 112, 115],
    [250, 248, 252, 255, 251, 249, 247, 253, 258, 260],
    [80, 82, 85, 83, 86, 90, 88, 87, 91, 94]
])

stocks = ["AlphaTech", "BetaPharma", "GammaEnergy"]

print("CLOSING PRICES:")
print(p)

# ----------------------------------2----------------------------------------------
returns = (p[:, 1:] - p[:, :-1]) / p[:, :-1]

print("\nDAILY RETURNS:")
print(returns)


total_return = ((p[:, -1] - p[:, 0]) / p[:, 0]) * 100

print("\nTOTAL RETURNS:")
for i in range(3):
    print(f"{stocks[i]}: {total_return[i]:.2f}%")


volatility = np.std(returns, axis=1)

print("\nVOLATILITY:")
for i in range(3):
    print(f"{stocks[i]}: {volatility[i]:.4f}")


mask = returns > 0.02

print("\nDAYS WITH RETURNS GREATER THAN 2%:")
for i in range(3):
    days = np.where(mask[i])[0] + 2
    print(f"{stocks[i]}: {days}")

# --------------------------------3-------------------------
normalised = (p / p[:, [0]]) * 100

print("\nNORMALISED PRICES:")
print(normalised)

moving_average = np.array([
    np.convolve(stock, np.ones(3) / 3, mode="valid")
    for stock in p
])

print("\n3-DAY MOVING AVERAGE:")
print(moving_average)

# ---------------------------4-------------------------
correlation = np.corrcoef(returns)

print("\nCORRELATION MATRIX:")
print(correlation)


days = np.arange(1, 11)

for i in range(3):
    plt.plot(days, normalised[i], marker='o', label=stocks[i])

plt.title("Normalised Stock Prices")
plt.xlabel("Days")
plt.ylabel("Price (Base = 100)")
plt.legend()
plt.grid(True)
plt.show()