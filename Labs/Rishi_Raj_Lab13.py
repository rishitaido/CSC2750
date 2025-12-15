def counting_sort(arr, min_val, max_val):
    # Create a counting array of size (max_val - min_val + 1)
    count_array = [0] * (max_val - min_val + 1)
    
    # Count the frequency of each element in the input array
    for num in arr:
        count_array[num - min_val] += 1
    
    # Reconstruct the sorted array from the count array
    sorted_array = []
    for i, count in enumerate(count_array):
        sorted_array.extend([i + min_val] * count)
    
    return sorted_array

# Example usage
arr = [527, 8763, 12, 45, 9076, 298, 7603, 432, 1, 30456]
min_val = min(arr)
max_val = max(arr)
sorted_arr = counting_sort(arr, min_val, max_val)
print("Sorted Array:", sorted_arr)
