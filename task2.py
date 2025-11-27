numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Original list: {numbers}")

extracted_list = []

for i in range(0, 5):
    extracted_list.append(numbers[i])

print(f"Extracted first five elements: {extracted_list}")

reversed_list = list(reversed(extracted_list))
print(f"Reverse extracted elements: {reversed_list}")
