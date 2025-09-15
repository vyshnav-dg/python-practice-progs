lst = [10, 20, 30, 40, 50, 60, 70]
search = 60

def bin_search():
    low, high = 0, len(lst)-1

    while low<=high:
        mid = (low + high) // 2
        if lst[mid] == search:
            return mid
        elif lst[mid] > search:
            high = mid - 1
        else:
            low = mid + 1
    
    return -1

idx = bin_search()
if idx == -1:
    print("Element not found")
else:
    print("Element found at index", idx)