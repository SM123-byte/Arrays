# Made the code simpler to understand
binary_scores = [1, 1, 0, 1, 1, 1, 0, 1, 1]
print(f"{binary_scores}\nThis array contains only 0s and 1s.")

current_streak = 0 # Use of streak function - every 1 is a streak; if you have more than 1 1s then the streak increases. ALso, if you have a zero, it cancels the streak for the moment
for score in binary_scores:
    current_streak = current_streak + 1 if score == 1 else 0
    print(f"Score: {score} | Current Streak: {current_streak}")

current_streak = best_streak = 0
for score in binary_scores:
    current_streak = current_streak + 1 if score == 1 else 0
    best_streak = max(best_streak, current_streak)

print(f"Longest streak of 1s: {best_streak}")

numbers = [0, 1, 0, 3, 12, 0, 5]
write_pointer = 0
for num in numbers:
    if num != 0:
        numbers[write_pointer] = num
        write_pointer += 1

print(f"After moving non-zero values forward: {numbers}")
numbers[write_pointer:] = [0] * (len(numbers) - write_pointer)
print(f"Final Array after moving zeros to the end: {numbers}")

print(f"BINARY STREAK TRACKER SUMMARYBinary arrays store only 0s and 1s. A streak counter increases when 1 appears. The streak resets when 0 appears. The best streak stores the longest streak found. Same-direction pointers move through the array from left to right. The write pointer tracks where the next non-zero value should go.")