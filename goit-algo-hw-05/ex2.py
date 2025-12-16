def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2
        
        if arr[mid] < target:
            
            low = mid + 1
        else:
            
            upper_bound = arr[mid]
            
            high = mid - 1

    return (iterations, upper_bound)

# Тестування
sorted_array = [0.1, 0.5, 1.3, 2.4, 3.6, 4.8, 6.6]
target_value = 3.0

result = binary_search(sorted_array, target_value)
print(f"Масив: {sorted_array}")
print(f"Шукаємо число >= {target_value}")
print(f"Результат: {result}") 
