# how many times zoho will print?
i = 1024
while i:
    print("zoho", end=" ")
    i >>= 1


# 2.what is the out put?
n = 9
while n != 0:
    print(f"n = {n}", end=" ")
    n -= 1 
    n -= 1 


# 3.what will be the output of this code?

c = 5
no = 10
while True:
    no //= c   
    c -= 1
    if c < 0:
        break
print(no)


# 4. what will be the output of this code?

i = 3
while i:
    i -= 1          
    inner_i = 100   
    inner_i -= 1
    print(inner_i, end=" ")


# 5.what will be the output of the following code?

s1 = list("1234")   
p = 2               
s1[p] = '0'
print("".join(s1))


# 6.assume char take 1 byte and output?

str_val = "zoho"
size = 10  
print(size)

# 7.guess output of this code?

s = "string"
p = s[::-1]
print(p)

# without using builtin function

s = "string"
p = ""
length = 0

# find length manually
for _ in s:
    length += 1

# reverse manually
for i in range(length - 1, -1, -1):
    p += s[i]

print(p)


# 7.base address start at 2000 and output?

base_address = 2000
int_size = 4
next_address = base_address + int_size
print(next_address)


# 11.out put of the following code?

arr = [1, 2, 3, 4, 5]
ptr_index = len(arr) 
print(arr[ptr_index - 1])  


# 12.out put of the following code?

a = 1
b = 2
result = a + b * a + b
print(result)  
result_fixed = (a + b) * (a + b)
print(result_fixed)


# 13.out put of the following code?

s = "zoho"
i = len(s)
print(s, end="")
if i:
    print(i, end="")

#14 what is the output of following code ?
def fun(p):
    q = 10
    p = q  

r = 20
p = r
fun(p)
print(p) 

# 15.Guess the output? 
rows, cols = 10, 20
size_of_int = 4
total = rows * cols * size_of_int
print(total)


# 16.Guess the output? 
i = 0
while i < 5:
    i += 1  
print(i)


# 17.what will be the output of the following  code?

arr = [1, 2, 3, 4, 5]
i = 0
print(arr[i], i, arr[i])

# 18. zero at last
 
def zero_at_last(arr):
    cnt = 0  
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[cnt] = arr[i]
            cnt += 1
    
    for j in range(cnt, len(arr)):
        arr[j] = 0
    return arr


# ---- Input and Output ----
n = int(input())
arr = list(map(int, input().split()))

result = zero_at_last(arr)
print(*result)

# 19.cross string

def cross_string(s):
    n = len(s)
    for i in range(n):
        for j in range(n):
            if i == j or (i + j) == n - 1:
                print(s[j], end="")
            else:
                print(" ", end="")
        print()  


# ---- Input and Output ----
s = input().strip()
cross_string(s)

# 20. expand string

def expand_string(s):
    ans = ""
    for i in range(0, len(s), 2):
        letter = s[i]
        times = int(s[i + 1])
        ans += letter * times
    print(ans)

# ---- Input and Output ----
s = input().strip()  
expand_string(s)


# 21.count number pattern


def count_number_pattern(n):
    start = "1"
    print(start)
    for _ in range(n - 1):
        next_line = ""
        i = 0
        while i < len(start):
            count = 1
            while i + 1 < len(start) and start[i] == start[i + 1]:
                count += 1
                i += 1
            next_line += str(count) + start[i]
            i += 1
        start = next_line
        print(start)

# ---- Input ----
n = int(input())
count_number_pattern(n)


# 22. output?

var = ord('A')
for i in range(5, 0, -1):
    for j in range(i):
        print(chr(var + j), end=' ')
    print()

# 23.output of the program?

argv = ["ab", "cd", "ef", "gh", "ij", "kl"]
p = 0  # pointer to first element
p += 4
t = argv[p - 1]
print(t)


# 24.output of the program?

def dynamic(s, *args):
    print(s, end=' ')

dynamic(2, 4, 6, 8)
dynamic(3, 6, 9)

# 25.output of the program?
def demo():
    print("program", end=' ')

fun = demo
fun()      # first call
fun()

# 26.output of the program?

str1 = "ZohoInterview"
str2 = ['t','e','s','t','t','e','s','t','1']

n1 = len(str1)  
n2 = len(str2)

print(f"n1 = {n1}, n2 = {n2}")

# 27.output of the program?

str_ = "Aptitude"

print(str_[5:], str_[5:], str_[5:])
print(str_[6], str_[6], str_[6])


# 28.output of the program?

arr = [10, 20, 30]
arr[-1] += 10
arr[0] += arr[-1]
print(*arr)

# 29.output of the program?

class Node:
    def __init__(self, x):
        self.x = x
        self.next = None  
temp = Node(10)
temp.next = temp
current = temp
visited = set()  

while current and id(current) not in visited:
    print(current.x)
    visited.add(id(current))
    current = current.next

# 30.output of the program?

class Test:
    def __init__(self):
        self.x = 0
        self.arr = bytearray(8)
        self.y = 0
import sys
t = Test()
print(sys.getsizeof(t.arr))  


# 31. output of the program?

c = ["GeksQuiz", "MCQ", "TEST", "QUIZ"]
cp = [c[3:], c[2:], c[1:], c]
cpp_index = 0
cpp_index += 1
print(cp[cpp_index][0], end=' ')  
cpp_index += 1  
ptr = cp[cpp_index]
ptr = ptr[0:]   
print(ptr[0][3:], end=' ')  

print(cp[cpp_index - 2][0][3:], end=' ')  

print(cp[cpp_index - 1][-1][1:], end=' ') 


# 32.alternative sort


def alternative_sort(arr):
    arr.sort()  
    result = []
    i, j = 0, len(arr) - 1  

    while i <= j:
        if i != j:
            result.append(arr[j])  
            result.append(arr[i])  
        else:
            result.append(arr[i]) 
        i += 1
        j -= 1

    return result


arr1 = [7, 1, 2, 3, 4, 5, 6]
print(*alternative_sort(arr1))  # Output: 7 1 6 2 5 3 4


arr2 = [1, 6, 9, 4, 3, 7, 8, 2]
print(*alternative_sort(arr2))  # Output: 9 1 8 2 7 3 6 4


# 33.sort in specific order

def sort_specific_order(arr):
   
    odd = [x for x in arr if x % 2 != 0]
    even = [x for x in arr if x % 2 == 0]
    odd.sort(reverse=True)
    even.sort()
    return odd + even

arr1 = [1, 2, 3, 5, 4, 7, 10]
print(*sort_specific_order(arr1))  # Output: 7 5 3 1 2 4 10

arr2 = [0, 4, 5, 3, 7, 2, 1]
print(*sort_specific_order(arr2))  # Output: 7 5 3 1 0 2 4


# 34.number of occurance

def first_occurrence(arr, x):
    low, high = 0, len(arr) - 1
    first = -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == x:
            first = mid
            high = mid - 1  
        elif arr[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return first

def last_occurrence(arr, x):
    low, high = 0, len(arr) - 1
    last = -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == x:
            last = mid
            low = mid + 1  
        elif arr[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
    return last

def count_occurrences(arr, x):
    first = first_occurrence(arr, x)
    if first == -1:
        return 0
    last = last_occurrence(arr, x)
    return last - first + 1


arr1 = [1, 1, 2, 2, 2, 2, 3]
x1 = 2
print(count_occurrences(arr1, x1))  # Output: 4


# 35.total count

def total_count(arr, K):
    total = 0
    for num in arr:
        count = num // K
        if num % K != 0:
            count += 1
        total += count
    return total

arr1 = [5, 8, 10, 13]
K1 = 3
print(total_count(arr1, K1))  # Output: 14


# 36.remove duplicate elements from sorted array

def remove_duplicates(arr):
    if not arr:
        return 0
    j = 0

    for i in range(1, len(arr)):
        if arr[i] != arr[j]:
            j += 1
            arr[j] = arr[i]

    
    return j + 1



arr1 = [2, 2, 2, 2, 2]
n1 = len(arr1)
x1 = remove_duplicates(arr1)
print(arr1[:x1])  # Output: [2]


# 37. find duplicates

def find_duplicates(arr, n):
    duplicates = []

    # Traverse the array and mark visited elements
    for i in range(n):
        index = arr[i] % n
        arr[index] += n  # Increment by n to mark visited

    for i in range(n):
        if arr[i] // n > 1:
            duplicates.append(i)

    # If no duplicates found, return [-1]
    if not duplicates:
        return [-1]
    else:
        return duplicates


# Example 1
arr1 = [0, 3, 1, 2]
n1 = len(arr1)
print(*find_duplicates(arr1, n1))  # Output: -1



# 38. sum of two numbers as arrays

def sum_of_two_arrays(A, B):
    n, m = len(A), len(B)
    i, j = n - 1, m - 1
    carry = 0
    result = []

    
    while i >= 0 or j >= 0 or carry:
        x = A[i] if i >= 0 else 0
        y = B[j] if j >= 0 else 0

        total = x + y + carry
        result.append(total % 10)
        carry = total // 10

        i -= 1
        j -= 1

    result.reverse()
    return result


# Example 1
A1 = [5, 6, 3]
B1 = [8, 4, 2]
print(*sum_of_two_arrays(A1, B1))  # Output: 1 4 0 5



# 39. key pair

def has_key_pair(arr, X):
    seen = set()  # to store visited elements
    for num in arr:
        if X - num in seen:
            return "Yes"  
        seen.add(num)
    return "No"  


# Example 1
N = 6
X = 16
Arr = [1, 4, 45, 6, 10, 8]
print(has_key_pair(Arr, X))  # Output: Yes



# 40. find missing array


def find_missing(A, B):
    B_set = set(B)  
    missing = []
    for num in A:
        if num not in B_set:
            missing.append(num)
    return missing


# Example 1
N = 6
M = 5
A = [1, 2, 3, 4, 5, 10]
B = [2, 3, 1, 0, 5]
print(*find_missing(A, B))  # Output: 4 10



# 41. rearrange the array


def rearrange(arr, n):
    max_idx = n - 1 
    min_idx = 0      
    max_elem = arr[-1] + 1  
    for i in range(n):
        # Even index
        if i % 2 == 0:
            arr[i] += (arr[max_idx] % max_elem) * max_elem
            max_idx -= 1
        # Odd index
        else:
            arr[i] += (arr[min_idx] % max_elem) * max_elem
            min_idx += 1

    # Final step
    for i in range(n):
        arr[i] = arr[i] // max_elem


# Example 1
arr = [1, 2, 3, 4, 5, 6]
rearrange(arr, len(arr))
print(*arr)  # Output: 6 1 5 2 4 3


# 42. largest element formed from an array



from functools import cmp_to_key

def compare(x, y):
   
    if x + y > y + x:
        return -1
    else:
        return 1

def largestNumber(arr):
    arr = list(map(str, arr))
    
    arr.sort(key=cmp_to_key(compare))
    
    # Join the sorted array
    result = ''.join(arr)
    result = result.lstrip('0')
    
    return result if result else '0'


# Example 1
arr = [3, 30, 34, 5, 9]
print(largestNumber(arr))  # Output: 9534330


