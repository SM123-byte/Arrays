# Simplified some of the code to make it easier to understand
print(f"\nTALLEST BAR SCANNER\n")
prices = [100, 180, 260, 310, 40, 535, 695]
profit = 0

for i in range(1, len(prices)):
    if prices[i] > prices[i - 1]:
        gain = prices[i]  - prices[i-1]
        profit = profit + gain
        print("Buy at", prices[i - 1], "Sell at", prices[i], "Gain:", gain)

print(f"Maximum Profit: {profit}")

total_profit = 0
for i in range(1, len(prices)):
    difference = prices[i] - prices[i -1]

    if difference > 0:
        total_profit = total_profit + difference

print(f"Total Accumulated Profit: {total_profit}")

# Couldn't get what it meant by the actual heights of the bar
heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
n = len(heights)

left_tallest = [heights[0]]
for h in heights[1:]:
    left_tallest.append(max(left_tallest[-1], h))

print(f"\nPART 3: Left Tallest Bars\nHeights:      {heights}\nLeft Tallest: {left_tallest}")

right_tallest = [0] * n
right_tallest[-1] = heights[-1]
for i in range(n - 2, -1, -1):
    right_tallest[i] = max(right_tallest[i + 1], heights[i])

print(f"\nPART 4: Right Tallest Bars\nHeights: {heights}\nRight Tallest: {right_tallest}")

water = sum(min(l, r) - h for l, r, h in zip(left_tallest, right_tallest, heights))
print(f"\nPART 5: Rainwater Trapped\nTotal Rainwater Trapped: {water}")

print("TALLEST BAR SCANNER SUMMARY Stock profit was calculated by adding every positive price difference. Left tallest bars store the highest bar seen from the left side. Right tallest bars store the highest bar seen from the right side. Rainwater is calculated using the smaller value from left and right tallest bars.")
