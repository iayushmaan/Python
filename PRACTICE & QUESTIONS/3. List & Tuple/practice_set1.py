# QUE 1
# Creating a list
my_list = [10, 20, 30, 40, 50]

# Creating a tuple
my_tuple = (10, 20, 30, 40, 50)

# Length
print(len(my_list))
print(len(my_tuple))

# Maximum and Minimum
print(max(my_list))
print(min(my_list))

print(max(my_tuple))
print(min(my_tuple))

# Updating list
my_list[1] = 100
print(my_list)

# Updating tuple
my_tuple[1] = 100
print(my_tuple)





# QUE 2

# Creating a list
my_list = ["Apple", "Mango", "Banana", "Orange", "Grapes"]

# Creating a tuple
my_tuple = ("Kiwi", "Papaya", "Cherry", "Pineapple", "Mango")

# Printing List and Tuple
print(my_list)
print(my_tuple)

# Adding element to List
my_list.append("Watermelon")
print(my_list)

# Removing element from List
my_list.remove("Banana")
print(my_list)

# Checking Mango
print("Mango" in my_list)
print("Mango" in my_tuple)

# Counting elements
print(len(my_list))
print(len(my_tuple))

# Final List and Tuple
print(my_list)
print(my_tuple)





# QUE 3

# Creating a list
my_list = [15, 22, 8, 31, 44, 17, 50, 9, 26, 13]

# Printing even numbers
print("Even Numbers:")
for i in my_list:
    if i % 2 == 0:
        print(i)

# Printing odd numbers
print("Odd Numbers:")
for i in my_list:
    if i % 2 != 0:
        print(i)

# Sum of even numbers
even_sum = 0
for i in my_list:
    if i % 2 == 0:
        even_sum += i

print("Sum of Even:", even_sum)

# Sum of odd numbers
odd_sum = 0
for i in my_list:
    if i % 2 != 0:
        odd_sum += i

print("Sum of Odd:", odd_sum)

# Sorting List
my_list.sort()
print("Sorted List:", my_list)

# Converting List into Tuple
my_tuple = tuple(my_list)

print("Final List:", my_list)
print("Final Tuple:", my_tuple)






# QUE 4

# Creating a List
my_list = [10, 20, 30, 40, 50, 20, 60, 70, 80, 90]

# Second Largest
a = sorted(set(my_list))
print("Second Largest:", a[-2])

# Second Smallest
print("Second Smallest:", a[1])

# Counting elements
n = int(input("Enter a number to count: "))
print("Count:", my_list.count(n))

# Reversing List
my_list.reverse()
print("Reversed List:", my_list)

# Copying List
new_list = my_list.copy()
print("Copied List:", new_list)

# Converting List into Tuple
my_tuple = tuple(new_list)

# Final Output
print("Final List:", new_list)
print("Final Tuple:", my_tuple)






# QUE 5

# Creating a List
my_list = [10, -20, 30, -40, 50, -60, 70, -80, 90, -100]

# Creating empty Lists
positive = []
negative = []

# Separating positive and negative numbers
for i in my_list:
    if i > 0:
        positive.append(i)
    elif i < 0:
        negative.append(i)

# Counting numbers
print("Positive Count:", len(positive))
print("Negative Count:", len(negative))

# Sum of numbers
print("Positive Sum:", sum(positive))
print("Negative Sum:", sum(negative))

# Converting into Tuples
pos_tuple = tuple(positive)
neg_tuple = tuple(negative)

# Printing Lists
print("Positive List:", positive)
print("Negative List:", negative)

# Printing Tuples
print("Positive Tuple:", pos_tuple)
print("Negative Tuple:", neg_tuple)





# QUE 6

# Creating a List
my_list = [12, 15, 20, 9, 30, 25, 18, 7, 21, 10]

# Creating empty Lists
divisible = []
square = []

# Finding numbers divisible by 3
for i in my_list:
    if i % 3 == 0:
        divisible.append(i)

# Finding square of numbers
for i in divisible:
    square.append(i ** 2)

# Maximum and Minimum
print("Maximum:", max(square))
print("Minimum:", min(square))

# Converting into Tuples
t1 = tuple(divisible)
t2 = tuple(square)

# Printing Results
print("Original List:", my_list)
print("Divisible by 3:", divisible)
print("Square List:", square)

print("First Tuple:", t1)
print("Second Tuple:", t2)






# QUE 7

# Creating a List
my_list = [10, 20, 30, 20, 40, 50, 30, 60, 70, 10]

# Creating empty List
duplicate = []

# Finding duplicate elements
for i in my_list:
    if my_list.count(i) > 1:
        if i not in duplicate:
            duplicate.append(i)

# Removing duplicates
unique = list(set(my_list))

# Sorting in descending order
unique.sort(reverse=True)

# Finding sum
print("Sum:", sum(unique))

# Converting into Tuples
t1 = tuple(duplicate)
t2 = tuple(unique)

# Printing Results
print("Original List:", my_list)
print("Duplicate List:", duplicate)
print("Unique List:", unique)

print("Duplicate Tuple:", t1)
print("Unique Tuple:", t2)






# QUE 8

# Creating a List
my_list = [12, 7, 15, 11, 20, 13, 9, 17, 25, 19]

# Creating empty List
prime = []

# Finding prime numbers
for i in my_list:
    if i > 1:
        count = 0

        for j in range(1, i + 1):
            if i % j == 0:
                count += 1

        if count == 2:
            prime.append(i)

# Counting prime numbers
print("Total Prime Numbers:", len(prime))

# Sum of prime numbers
print("Sum:", sum(prime))

# Largest and Smallest
print("Largest:", max(prime))
print("Smallest:", min(prime))

# Reversing List
prime.reverse()

# Converting into Tuple
my_tuple = tuple(prime)

# Printing Results
print("Original List:", my_list)
print("Prime List:", prime)
print("Prime Tuple:", my_tuple)







# QUE 9

# Creating a List
my_list = [10, 35, 20, 45, 15, 60, 25, 50, 5, 40]

# Creating empty Lists
greater = []
smaller = []

# Separating numbers
for i in my_list:
    if i > 25:
        greater.append(i)
    else:
        smaller.append(i)

# Counting elements
print("Greater Count:", len(greater))
print("Smaller Count:", len(smaller))

# Finding Average
print("Greater Average:", sum(greater) / len(greater))
print("Smaller Average:", sum(smaller) / len(smaller))

# Maximum and Minimum
print("Greater Max:", max(greater))
print("Greater Min:", min(greater))

print("Smaller Max:", max(smaller))
print("Smaller Min:", min(smaller))

# Sorting Lists
greater.sort()
smaller.sort()

# Converting into Tuples
t1 = tuple(greater)
t2 = tuple(smaller)

# Printing Results
print("Original List:", my_list)
print("Greater List:", greater)
print("Smaller List:", smaller)

print("Greater Tuple:", t1)
print("Smaller Tuple:", t2)








# QUE 10

# Creating a List
my_list = [153, 10, 370, 25, 371, 40, 407, 50, 1634, 100]

# Creating empty List
armstrong = []

# Finding Armstrong numbers
for i in my_list:
    temp = i
    digits = len(str(i))
    total = 0

    while temp > 0:
        rem = temp % 10
        total += rem ** digits
        temp //= 10

    if total == i:
        armstrong.append(i)

# Counting Armstrong numbers
print("Total Armstrong:", len(armstrong))

# Sum of Armstrong numbers
print("Sum:", sum(armstrong))

# Maximum and Minimum
print("Largest:", max(armstrong))
print("Smallest:", min(armstrong))

# Sorting in descending order
armstrong.sort(reverse=True)

# Converting into Tuple
my_tuple = tuple(armstrong)

# Printing Results
print("Original List:", my_list)
print("Armstrong List:", armstrong)
print("Armstrong Tuple:", my_tuple)








# QUE 11

# Creating a List
my_list = [16, 25, 10, 36, 49, 15, 64, 20, 81, 30]

# Creating empty List
square = []

# Finding Perfect Square Numbers
for i in my_list:
    for j in range(1, i + 1):
        if j * j == i:
            square.append(i)

# Counting elements
print("Total Perfect Squares:", len(square))

# Sum of Perfect Squares
print("Sum:", sum(square))

# Finding Square Root
print("Square Roots:")
for i in square:
    print(i, "=", int(i ** 0.5))

# Sorting List
square.sort()

# Converting into Tuple
my_tuple = tuple(square)

# Printing Results
print("Original List:", my_list)
print("Perfect Square List:", square)
print("Perfect Square Tuple:", my_tuple)








# QUE 12

# Creating a List
my_list = [121, 45, 131, 78, 252, 34, 141, 90, 202, 56]

# Creating empty List
palindrome = []

# Finding Palindrome Numbers
for i in my_list:
    temp = i
    rev = 0

    while temp > 0:
        rem = temp % 10
        rev = rev * 10 + rem
        temp //= 10

    if rev == i:
        palindrome.append(i)

# Counting Palindrome Numbers
print("Total Palindrome:", len(palindrome))

# Sum of Palindrome Numbers
print("Sum:", sum(palindrome))

# Largest and Smallest
print("Largest:", max(palindrome))
print("Smallest:", min(palindrome))

# Reversing List
palindrome.reverse()

# Converting into Tuple
my_tuple = tuple(palindrome)

# Printing Results
print("Original List:", my_list)
print("Palindrome List:", palindrome)
print("Palindrome Tuple:", my_tuple)








# QUE 13

# Creating a List
my_list = [10, 15, 20, 30, 45, 50, 60, 75, 90, 100]

# Creating empty Lists
list1 = []
list2 = []

# Numbers divisible by both 2 and 5
for i in my_list:
    if i % 2 == 0 and i % 5 == 0:
        list1.append(i)

# Numbers divisible by 3
for i in my_list:
    if i % 3 == 0:
        list2.append(i)

# Counting elements
print("Count List 1:", len(list1))
print("Count List 2:", len(list2))

# Sum of both Lists
print("Sum List 1:", sum(list1))
print("Sum List 2:", sum(list2))

# Merging Lists
new_list = list1 + list2

# Removing duplicates
final_list = list(set(new_list))

# Sorting List
final_list.sort()

# Converting into Tuple
my_tuple = tuple(final_list)

# Printing Results
print("Original List:", my_list)
print("Divisible by 2 and 5:", list1)
print("Divisible by 3:", list2)
print("Merged List:", new_list)
print("Final List:", final_list)
print("Final Tuple:", my_tuple)







# QUE 14

# Creating a List
my_list = [2, 5, 8, 3, 10, 7, 12, 9, 15, 20]

# Creating empty Lists
even = []
odd = []
square = []
cube = []

# Separating Even and Odd Numbers
for i in my_list:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

# Finding Square of Even Numbers
for i in even:
    square.append(i ** 2)

# Finding Cube of Odd Numbers
for i in odd:
    cube.append(i ** 3)

# Sum of Square and Cube Lists
print("Square Sum:", sum(square))
print("Cube Sum:", sum(cube))

# Maximum Values
print("Maximum Square:", max(square))
print("Maximum Cube:", max(cube))

# Converting into Tuples
t1 = tuple(square)
t2 = tuple(cube)

# Printing Results
print("Original List:", my_list)
print("Even List:", even)
print("Odd List:", odd)
print("Square List:", square)
print("Cube List:", cube)

print("Square Tuple:", t1)
print("Cube Tuple:", t2)










# QUE 15

list1 = [10, 20, 30, 40, 50, 60]
list2 = [30, 40, 50, 70, 80, 90]

common = []
only_list1 = []
only_list2 = []

# Find common elements
for i in list1:
    if i in list2:
        common.append(i)

# Find elements only in list1
for i in list1:
    if i not in list2:
        only_list1.append(i)

# Find elements only in list2
for i in list2:
    if i not in list1:
        only_list2.append(i)

# Merge both lists
merged = list1 + list2

# Remove duplicates
unique = []
for i in merged:
    if i not in unique:
        unique.append(i)

# Sort the final list
unique.sort()

# Convert list into tuple
t = tuple(unique)

print("Common Elements:", common)
print("Only in List1:", only_list1)
print("Only in List2:", only_list2)
print("Merged List:", merged)
print("Final List:", unique)
print("Final Tuple:", t)








# QUE 16
my_list = [12, 5, 8, 12, 20, 5, 30, 8, 12, 40, 5]

unique = []
single = []
duplicate = []

# Remove duplicates
for i in my_list:
    if i not in unique:
        unique.append(i)

# Count frequency
for i in unique:
    count = my_list.count(i)

    print(i, "appears", count, "times")

    if count == 1:
        single.append(i)
    else:
        duplicate.append(i)

# Calculate sum
total = sum(unique)

# Find maximum and minimum
largest = max(unique)
smallest = min(unique)

# Convert into tuple
t = tuple(unique)

print("Single Elements:", single)
print("Duplicate Elements:", duplicate)
print("Unique List:", unique)
print("Sum of Unique Elements:", total)
print("Largest Element:", largest)
print("Smallest Element:", smallest)
print("Tuple:", t)









# QUE 17
my_list = [15, 22, 7, 18, 25, 30, 11, 40, 35, 50]

divisible = []
not_divisible = []
square = []
cube = []

# Separate numbers
for i in my_list:
    if i % 5 == 0:
        divisible.append(i)
    else:
        not_divisible.append(i)

# Calculate squares
for i in divisible:
    square.append(i ** 2)

# Calculate cubes
for i in not_divisible:
    cube.append(i ** 3)

# Convert into tuples
t1 = tuple(square)
t2 = tuple(cube)

print("Divisible by 5:", divisible)
print("Not Divisible by 5:", not_divisible)

print("Square List:", square)
print("Cube List:", cube)

print("Square Count:", len(square))
print("Cube Count:", len(cube))

print("Square Sum:", sum(square))
print("Cube Sum:", sum(cube))

print("Maximum Square:", max(square))
print("Minimum Square:", min(square))

print("Maximum Cube:", max(cube))
print("Minimum Cube:", min(cube))

print("Square Tuple:", t1)
print("Cube Tuple:", t2)









# QUE 18
my_list = [14, 21, 28, 35, 42, 49, 56, 63, 70, 77]

divisible = []
not_divisible = []
square = []
cube = []

# Separate numbers
for i in my_list:
    if i % 7 == 0:
        divisible.append(i)
    else:
        not_divisible.append(i)

# Calculate squares
for i in divisible:
    square.append(i ** 2)

# Calculate cubes
for i in not_divisible:
    cube.append(i ** 3)

# Reverse lists
square.reverse()
cube.reverse()

# Convert into tuples
t1 = tuple(square)
t2 = tuple(cube)

print("Divisible by 7:", divisible)
print("Not Divisible by 7:", not_divisible)

print("Reversed Square List:", square)
print("Reversed Cube List:", cube)

print("Square Sum:", sum(square))
print("Cube Sum:", sum(cube))

print("Maximum Square:", max(square))
print("Minimum Square:", min(square))

print("Maximum Cube:", max(cube))
print("Minimum Cube:", min(cube))

print("Square Tuple:", t1)
print("Cube Tuple:", t2)







# QUE 19
my_list = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55]

even = []
divisible3 = []
common = []
only_even = []
only_divisible3 = []
merged = []
unique = []

# Separate numbers
for i in my_list:
    if i % 2 == 0:
        even.append(i)

    if i % 3 == 0:
        divisible3.append(i)

# Find common numbers
for i in even:
    if i in divisible3:
        common.append(i)

# Find numbers only in even list
for i in even:
    if i not in divisible3:
        only_even.append(i)

# Find numbers only in divisible3 list
for i in divisible3:
    if i not in even:
        only_divisible3.append(i)

# Merge both lists
merged = even + divisible3

# Remove duplicates
for i in merged:
    if i not in unique:
        unique.append(i)

# Sort in descending order
unique.sort(reverse=True)

# Convert into tuple
t = tuple(unique)

print("Even List:", even)
print("Divisible by 3:", divisible3)
print("Common Elements:", common)
print("Only Even:", only_even)
print("Only Divisible by 3:", only_divisible3)
print("Final List:", unique)
print("Count:", len(unique))
print("Sum:", sum(unique))
print("Tuple:", t)







# QUE 20
my_list = [121, 45, 232, 56, 343, 78, 454, 89, 565, 90]

palindrome = []
non_palindrome = []
square = []

# Separate palindrome and non-palindrome numbers
for i in my_list:
    if str(i) == str(i)[::-1]:
        palindrome.append(i)
    else:
        non_palindrome.append(i)

# Calculate squares
for i in palindrome:
    square.append(i ** 2)

# Sort palindrome list
palindrome.sort()

# Convert lists into tuples
t1 = tuple(palindrome)
t2 = tuple(square)

print("Palindrome Numbers:", palindrome)
print("Non-Palindrome Numbers:", non_palindrome)

print("Palindrome Count:", len(palindrome))
print("Non-Palindrome Count:", len(non_palindrome))

print("Palindrome Sum:", sum(palindrome))
print("Non-Palindrome Sum:", sum(non_palindrome))

print("Largest Palindrome:", max(palindrome))
print("Smallest Palindrome:", min(palindrome))

print("Square List:", square)
print("Palindrome Tuple:", t1)
print("Square Tuple:", t2)






# QUE 21
my_list = [16, 25, 36, 49, 64, 81, 100, 121, 144, 169]

perfect = []
non_perfect = []
square_root = []
cube = []

# Separate perfect square numbers
for i in my_list:
    if int(i ** 0.5) ** 2 == i:
        perfect.append(i)
    else:
        non_perfect.append(i)

# Calculate square roots and cubes
for i in perfect:
    square_root.append(int(i ** 0.5))
    cube.append(i ** 3)

# Sort square root list in descending order
square_root.sort(reverse=True)

# Convert lists into tuples
t1 = tuple(square_root)
t2 = tuple(cube)

print("Perfect Square Numbers:", perfect)
print("Non-Perfect Square Numbers:", non_perfect)

print("Perfect Count:", len(perfect))
print("Non-Perfect Count:", len(non_perfect))

print("Perfect Sum:", sum(perfect))
print("Non-Perfect Sum:", sum(non_perfect))

print("Square Root List:", square_root)
print("Cube List:", cube)

print("Maximum Square Root:", max(square_root))
print("Minimum Square Root:", min(square_root))

print("Square Root Tuple:", t1)
print("Cube Tuple:", t2)







# QUE 22
my_list = [12, 17, 24, 29, 36, 41, 48, 53, 60, 67]

prime = []
non_prime = []
square = []
cube = []

# Separate prime and non-prime numbers
for i in my_list:
    count = 0

    if i > 1:
        for j in range(1, i + 1):
            if i % j == 0:
                count += 1

        if count == 2:
            prime.append(i)
        else:
            non_prime.append(i)
    else:
        non_prime.append(i)

# Calculate squares of prime numbers
for i in prime:
    square.append(i ** 2)

# Calculate cubes of non-prime numbers
for i in non_prime:
    cube.append(i ** 3)

# Sort lists
prime.sort()
non_prime.sort(reverse=True)

# Convert into tuples
t1 = tuple(prime)
t2 = tuple(non_prime)

print("Prime Numbers:", prime)
print("Non-Prime Numbers:", non_prime)

print("Prime Count:", len(prime))
print("Non-Prime Count:", len(non_prime))

print("Prime Sum:", sum(prime))
print("Non-Prime Sum:", sum(non_prime))

print("Square List:", square)
print("Cube List:", cube)

print("Maximum Prime:", max(prime))
print("Minimum Prime:", min(prime))

print("Prime Tuple:", t1)
print("Non-Prime Tuple:", t2)





# QUE 23
my_list = [5, 12, 18, 25, 30, 35, 42, 48, 55, 60]

less = []
greater = []
square = []
cube = []

# Separate numbers
for i in my_list:
    if i < 30:
        less.append(i)
    else:
        greater.append(i)

# Calculate squares
for i in less:
    square.append(i ** 2)

# Calculate cubes
for i in greater:
    cube.append(i ** 3)

# Sort lists in descending order
square.sort(reverse=True)
cube.sort(reverse=True)

# Convert into tuples
t1 = tuple(square)
t2 = tuple(cube)

print("Less than 30:", less)
print("Greater than or equal to 30:", greater)

print("Square List:", square)
print("Cube List:", cube)

print("Square Count:", len(square))
print("Cube Count:", len(cube))

print("Square Sum:", sum(square))
print("Cube Sum:", sum(cube))

print("Maximum Square:", max(square))
print("Minimum Square:", min(square))

print("Maximum Cube:", max(cube))
print("Minimum Cube:", min(cube))

print("Square Tuple:", t1)
print("Cube Tuple:", t2)






# QUE 24
my_list = [11, 22, 33, 44, 55, 66, 77, 88, 99, 110]

div2 = []
div3 = []
div5 = []

common = []
only_one = []
merged = []
unique = []

# Separate numbers
for i in my_list:
    if i % 2 == 0:
        div2.append(i)

    if i % 3 == 0:
        div3.append(i)

    if i % 5 == 0:
        div5.append(i)

# Find common elements
for i in div2:
    if i in div3 and i in div5:
        common.append(i)

# Merge all lists
merged = div2 + div3 + div5

# Remove duplicates
for i in merged:
    if i not in unique:
        unique.append(i)

# Find elements present in only one list
for i in unique:
    count = 0

    if i in div2:
        count += 1
    if i in div3:
        count += 1
    if i in div5:
        count += 1

    if count == 1:
        only_one.append(i)

# Sort final list
unique.sort()

# Convert into tuple
t = tuple(unique)

print("Divisible by 2:", div2)
print("Divisible by 3:", div3)
print("Divisible by 5:", div5)

print("Common Elements:", common)
print("Elements in Only One List:", only_one)

print("Merged List:", merged)
print("Final List:", unique)

print("Count:", len(unique))
print("Sum:", sum(unique))

print("Tuple:", t)






# QUE 25
my_list = [10, 25, 30, 45, 50, 65, 70, 85, 90, 100]

divisible = []
not_divisible = []
square = []
cube = []
common_digits = []

# Separate numbers
for i in my_list:
    if i % 10 == 0:
        divisible.append(i)
    else:
        not_divisible.append(i)

# Calculate squares
for i in divisible:
    square.append(i ** 2)

# Calculate cubes
for i in not_divisible:
    cube.append(i ** 3)

# Find common digits
for i in square:
    for j in str(i):
        if j in str(cube) and j not in common_digits:
            common_digits.append(j)

# Sort lists
square.sort()
cube.sort(reverse=True)

# Convert into tuples
t1 = tuple(square)
t2 = tuple(cube)

print("Divisible by 10:", divisible)
print("Not Divisible by 10:", not_divisible)

print("Square List:", square)
print("Cube List:", cube)

print("Common Digits:", common_digits)

print("Total Square Elements:", len(square))
print("Total Cube Elements:", len(cube))

print("Square Sum:", sum(square))
print("Cube Sum:", sum(cube))

print("Square Tuple:", t1)
print("Cube Tuple:", t2)







# QUE 26
my_list = [13, 24, 35, 46, 57, 68, 79, 80, 91, 100]

div2 = []
div3 = []
neither = []

common = []
common2 = []

merged = []
unique = []

# Separate numbers
for i in my_list:
    if i % 2 == 0:
        div2.append(i)

    if i % 3 == 0:
        div3.append(i)

    if i % 2 != 0 and i % 3 != 0:
        neither.append(i)

# Find common elements between div2 and div3
for i in div2:
    if i in div3:
        common.append(i)

# Find common elements between div2 and neither
for i in div2:
    if i in neither:
        common2.append(i)

# Merge all lists
merged = div2 + div3 + neither

# Remove duplicates
for i in merged:
    if i not in unique:
        unique.append(i)

# Sort in descending order
unique.sort(reverse=True)

# Convert into tuple
t = tuple(unique)

print("Divisible by 2:", div2)
print("Divisible by 3:", div3)
print("Neither Divisible by 2 nor 3:", neither)

print("Common in First and Second:", common)
print("Common in First and Third:", common2)

print("Merged List:", merged)
print("Final List:", unique)

print("Count:", len(unique))
print("Sum:", sum(unique))
print("Maximum:", max(unique))
print("Minimum:", min(unique))

print("Tuple:", t)








# QUE 27
my_list = [12, 15, 18, 20, 25, 30, 35, 40, 45, 50]

div2and5 = []
div3 = []
neither = []

common = []
only_one = []

merged = []
unique = []

# Separate numbers
for i in my_list:
    if i % 2 == 0 and i % 5 == 0:
        div2and5.append(i)

    if i % 3 == 0:
        div3.append(i)

    if i % 2 != 0 and i % 3 != 0 and i % 5 != 0:
        neither.append(i)

# Find common elements
for i in div2and5:
    if i in div3:
        common.append(i)

# Merge all lists
merged = div2and5 + div3 + neither

# Remove duplicates
for i in merged:
    if i not in unique:
        unique.append(i)

# Find elements present in only one list
for i in unique:
    count = 0

    if i in div2and5:
        count += 1
    if i in div3:
        count += 1
    if i in neither:
        count += 1

    if count == 1:
        only_one.append(i)

# Sort final list
unique.sort()

# Convert into tuple
t = tuple(unique)

print("Divisible by Both 2 and 5:", div2and5)
print("Divisible by 3:", div3)
print("Neither Divisible by 2, 3 nor 5:", neither)

print("Common Elements:", common)
print("Elements in Only One List:", only_one)

print("Merged List:", merged)
print("Final List:", unique)

print("Count:", len(unique))
print("Sum:", sum(unique))
print("Maximum:", max(unique))
print("Minimum:", min(unique))

print("Tuple:", t)






# QUE 28
my_list = [121, 144, 169, 180, 196, 225, 250, 256, 289, 300]

perfect = []
non_perfect = []
square_root = []
cube = []

# Separate perfect and non-perfect square numbers
for i in my_list:
    if int(i ** 0.5) ** 2 == i:
        perfect.append(i)
    else:
        non_perfect.append(i)

# Calculate square roots
for i in perfect:
    square_root.append(int(i ** 0.5))

# Calculate cubes
for i in non_perfect:
    cube.append(i ** 3)

# Sort lists
square_root.sort()
cube.sort(reverse=True)

# Convert into tuples
t1 = tuple(square_root)
t2 = tuple(cube)

print("Perfect Squares:", perfect)
print("Non-Perfect Squares:", non_perfect)

print("Square Root List:", square_root)
print("Cube List:", cube)

print("Square Root Count:", len(square_root))
print("Cube Count:", len(cube))

print("Square Root Sum:", sum(square_root))
print("Cube Sum:", sum(cube))

print("Maximum Square Root:", max(square_root))
print("Minimum Square Root:", min(square_root))

print("Maximum Cube:", max(cube))
print("Minimum Cube:", min(cube))

print("Square Root Tuple:", t1)
print("Cube Tuple:", t2)







# QUE 29
list1 = [12, 25, 36, 45, 50, 64, 75, 81]
list2 = [25, 30, 36, 40, 50, 60, 75, 90]

common = []
only_list1 = []
only_list2 = []
either = []
merged = []
unique = []

# Find common elements
for i in list1:
    if i in list2:
        common.append(i)

# Find elements only in list1
for i in list1:
    if i not in list2:
        only_list1.append(i)

# Find elements only in list2
for i in list2:
    if i not in list1:
        only_list2.append(i)

# Find elements present in either list but not both
either = only_list1 + only_list2

# Merge both lists
merged = list1 + list2

# Remove duplicates
for i in merged:
    if i not in unique:
        unique.append(i)

# Sort in descending order
unique.sort(reverse=True)

# Convert into tuple
t = tuple(unique)

print("Common Elements:", common)
print("Only in List1:", only_list1)
print("Only in List2:", only_list2)
print("Either List:", either)

print("Merged List:", merged)
print("Final List:", unique)

print("Count:", len(unique))
print("Sum:", sum(unique))
print("Maximum:", max(unique))
print("Minimum:", min(unique))

print("Tuple:", t)







# QUE 30
my_list = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65]

even = []
odd = []
square = []
cube = []
common = []
merged = []
unique = []

# Separate even and odd numbers
for i in my_list:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

# Calculate squares of even numbers
for i in even:
    square.append(i ** 2)

# Calculate cubes of odd numbers
for i in odd:
    cube.append(i ** 3)

# Find common elements
for i in square:
    if i in cube:
        common.append(i)

# Merge both lists
merged = square + cube

# Remove duplicates
for i in merged:
    if i not in unique:
        unique.append(i)

# Sort final list
unique.sort()

# Convert into tuple
t = tuple(unique)

print("Even Numbers:", even)
print("Odd Numbers:", odd)

print("Square List:", square)
print("Cube List:", cube)

print("Common Elements:", common)

print("Square Count:", len(square))
print("Cube Count:", len(cube))

print("Square Sum:", sum(square))
print("Cube Sum:", sum(cube))

print("Maximum Square:", max(square))
print("Minimum Square:", min(square))

print("Maximum Cube:", max(cube))
print("Minimum Cube:", min(cube))

print("Final List:", unique)
print("Final Tuple:", t)







# QUE 31
my_list = [14, 21, 28, 35, 42, 49, 56, 63, 70, 77, 84, 91]

div2and7 = []
div7not2 = []
square = []
cube = []
common = []

# Separate numbers
for i in my_list:
    if i % 7 == 0 and i % 2 == 0:
        div2and7.append(i)
    elif i % 7 == 0 and i % 2 != 0:
        div7not2.append(i)

# Calculate squares
for i in div2and7:
    square.append(i ** 2)

# Calculate cubes
for i in div7not2:
    cube.append(i ** 3)

# Find common elements
for i in square:
    if i in cube:
        common.append(i)

# Sort lists
square.sort()
cube.sort(reverse=True)

# Convert into tuples
t1 = tuple(square)
t2 = tuple(cube)

print("Divisible by Both 2 and 7:", div2and7)
print("Divisible by 7 but not 2:", div7not2)

print("Square List:", square)
print("Cube List:", cube)

print("Common Elements:", common)

print("Square Count:", len(square))
print("Cube Count:", len(cube))

print("Square Sum:", sum(square))
print("Cube Sum:", sum(cube))

print("Maximum Square:", max(square))
print("Minimum Square:", min(square))

print("Maximum Cube:", max(cube))
print("Minimum Cube:", min(cube))

print("Square Tuple:", t1)
print("Cube Tuple:", t2)








# QUE 32
list1 = [12, 18, 24, 30, 36, 42, 48, 54]
list2 = [15, 18, 27, 30, 39, 42, 51, 60]

common = []
only_list1 = []
only_list2 = []
merged = []
unique = []

even = []
odd = []
square = []
cube = []

# Find common elements
for i in list1:
    if i in list2:
        common.append(i)

# Find unique elements in list1
for i in list1:
    if i not in list2:
        only_list1.append(i)

# Find unique elements in list2
for i in list2:
    if i not in list1:
        only_list2.append(i)

# Merge both lists
merged = list1 + list2

# Remove duplicates
for i in merged:
    if i not in unique:
        unique.append(i)

# Separate even and odd numbers
for i in unique:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

# Calculate squares and cubes
for i in even:
    square.append(i ** 2)

for i in odd:
    cube.append(i ** 3)

# Sort lists
square.sort(reverse=True)
cube.sort(reverse=True)

# Convert into tuples
t1 = tuple(square)
t2 = tuple(cube)

print("Common Elements:", common)
print("Only in List1:", only_list1)
print("Only in List2:", only_list2)

print("Merged List:", merged)
print("Unique List:", unique)

print("Even Numbers:", even)
print("Odd Numbers:", odd)

print("Square List:", square)
print("Cube List:", cube)

print("Square Count:", len(square))
print("Cube Count:", len(cube))

print("Square Sum:", sum(square))
print("Cube Sum:", sum(cube))

print("Square Tuple:", t1)
print("Cube Tuple:", t2)







# QUE 33
my_list = [11, 22, 33, 44, 55, 66, 77, 88, 99, 110]

div2 = []
div3 = []
neither = []

common = []
only_one = []

merged = []
unique = []

# Separate numbers
for i in my_list:
    if i % 2 == 0:
        div2.append(i)

    if i % 3 == 0:
        div3.append(i)

    if i % 2 != 0 and i % 3 != 0:
        neither.append(i)

# Find common elements
for i in div2:
    if i in div3:
        common.append(i)

# Find elements present in only one of the first two lists
for i in div2:
    if i not in div3:
        only_one.append(i)

for i in div3:
    if i not in div2:
        only_one.append(i)

# Merge all lists
merged = div2 + div3 + neither

# Remove duplicates
for i in merged:
    if i not in unique:
        unique.append(i)

# Reverse final list
unique.reverse()

# Convert into tuple
t = tuple(unique)

print("Divisible by 2:", div2)
print("Divisible by 3:", div3)
print("Neither Divisible by 2 nor 3:", neither)

print("Common Elements:", common)
print("Only One List Elements:", only_one)

print("Merged List:", merged)
print("Final List:", unique)

print("Count:", len(unique))
print("Sum:", sum(unique))
print("Maximum:", max(unique))
print("Minimum:", min(unique))

print("Tuple:", t)







# QUE 34
# Given list
numbers = [8, 3, 12, 5, 16, 7, 20, 9, 24, 11]

# Separating even and odd index elements
even_index = numbers[::2]
odd_index = numbers[1::2]

print("Even Index Elements:", even_index)
print("Odd Index Elements:", odd_index)

# Sum of both lists
print("Sum of Even Index List:", sum(even_index))
print("Sum of Odd Index List:", sum(odd_index))

# Common elements
common = []

for num in even_index:
    if num in odd_index:
        common.append(num)

print("Common Elements:", common)

# Sum of corresponding elements
new_list = []

for i in range(len(even_index)):
    new_list.append(even_index[i] + odd_index[i])

print("Sum of Corresponding Elements:", new_list)

# Sorting the new list
new_list.sort()

print("Sorted New List:", new_list)

# Reversing original list
numbers.reverse()

print("Reversed Original List:", numbers)

# Converting list into tuple
my_tuple = tuple(numbers)

print("Tuple:", my_tuple)

# Maximum and minimum
print("Maximum Value:", max(my_tuple))
print("Minimum Value:", min(my_tuple))








# QUE 35
# Given list
numbers = [14, 7, 21, 10, 35, 18, 42, 5, 28, 9]

# Separating numbers
div_by_2 = []
div_by_3 = []
div_by_both = []
only_2 = []
only_3 = []
neither = []

for num in numbers:
    if num % 2 == 0:
        div_by_2.append(num)

    if num % 3 == 0:
        div_by_3.append(num)

    if num % 2 == 0 and num % 3 == 0:
        div_by_both.append(num)

    elif num % 2 == 0:
        only_2.append(num)

    elif num % 3 == 0:
        only_3.append(num)

    else:
        neither.append(num)

print("Divisible by 2:", div_by_2)
print("Divisible by 3:", div_by_3)
print("Divisible by both:", div_by_both)
print("Only divisible by 2:", only_2)
print("Only divisible by 3:", only_3)
print("Neither divisible by 2 nor 3:", neither)

# Merging all four exclusive groups
new_list = only_2 + only_3 + div_by_both + neither

# Removing duplicates
new_list = list(set(new_list))

# Sorting in descending order
new_list.sort(reverse=True)

print("Merged Unique List:", new_list)

# Converting into tuple
my_tuple = tuple(new_list)

print("Tuple:", my_tuple)

# Sum and length
print("Sum:", sum(my_tuple))
print("Length:", len(my_tuple))










# QUE 36
# Given list
numbers = [15, 8, 25, 12, 30, 7, 18, 40, 9, 22]

# Separating numbers
greater_20 = []
less_equal_20 = []

for num in numbers:
    if num > 20:
        greater_20.append(num)
    else:
        less_equal_20.append(num)

print("Greater than 20:", greater_20)
print("Less than or equal to 20:", less_equal_20)

# Sum of both lists
print("Sum of Greater List:", sum(greater_20))
print("Sum of Smaller List:", sum(less_equal_20))

# Common elements
common = []

for num in greater_20:
    if num in less_equal_20:
        common.append(num)

print("Common Elements:", common)

# Squares of numbers greater than 20
squares = []

for num in greater_20:
    squares.append(num ** 2)

print("Squares:", squares)

# Cubes of numbers less than or equal to 20
cubes = []

for num in less_equal_20:
    cubes.append(num ** 3)

print("Cubes:", cubes)

# Merging both lists
new_list = squares + cubes

# Sorting
new_list.sort()

print("Merged Sorted List:", new_list)

# Removing largest element
new_list.pop()

print("Final List:", new_list)

# Converting into tuple
my_tuple = tuple(new_list)

print("Tuple:", my_tuple)
print("Length:", len(my_tuple))
print("Sum:", sum(my_tuple))