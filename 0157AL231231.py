#  Name : Yash shardiya
#  Enrollment : 0157AL231231
#  Batch-5(MTF)
#  Batch Time : 10:30 AM

#  BASIC IF-ELSE PROBLEMS:

# 1.Write a program to check whether a number is positive,negative, or zero.
print("Q1. Answer")
num =float(input("Enter a number :"))
if num >0 :
        print(f"{num} is positive number")

if num <0:
        print(f" {num} is negative number")

if num ==0:
        print(f"{num} is equal to zero") 

# 2. Write a program to check weather a number is even or odd.
print("Q2. Answer")
num1 =float(input("Enter a number to check even or odd: ")) 
if num1 %2 == 0:
        print(f"{num1} is a even number")
else:
        print(f"{num1} is a odd number")

# 3. Write a program to check if a given year is a leap year or not.        
print("Q3. Answer")  
Year = int(input("Enter the year :"))
if (Year % 400 == 0) or (Year % 4 == 0 and Year % 100 != 0):
        print (f"{Year} is a leap year")
else:
        print(f"{Year} is not a leap year")  

# 4. Write a program to find the gretest of the two numbers.
print("Q4. Answer")  
num2 = float(input("Enter number one :"))
num3 = float(input("Enter number two :"))
if num2 == num3:
        print(f"{num2} and {num3} both are equal")
else:
      if num2>num3:
          print(f"{num2} is greater than {num3}")
      else:
         print(f"{num3} is greater than {num2}")

# 5.Write a program to check weather a person is eligible to vote (age >=18) 
print("Q5. Answer")          
age = int(input("Enter your  correct age in years :"))
if age >= 18:
       print(f"Your age is {age} ,and eligible to vote")
else:
       print(f"You age is {age} ,not eligible to vote")

# 6. Write a program to check weather a given character is a vowel or consonant. 
print("Q6. Answer")  
char = input("Enter a caracter you want to check :") 
if char=='a' or char=='e' or char=='i' or char=='o' or char=='u' or \
char=='A' or char=='E' or char=='I' or char=='O' or char=='U' :
       print(f"The character '{char}' is a vowel.") 
else:
       print(f"The character '{char}' is a cosonant") 
           
# 7. Write a program to check  if a number is divisible by 5.
print("Q7. Answer") 
num4 = float(input("Enter the number to check :")) 
if num4 %5 ==0:
       print(f"The number {num4} is divisible by 5")
else:
       print(f"The number {num4} is not divisible by 5") 

 # 8.Write a program to check weather a given  is a single digit ,two digit or more than two digit number.
print("Q8. Answer") 
num5 = int(input("Enter the number to count digits :")) 
if num5 >= -9 and num5 <= 9:
       print(f"{num5} is a single-digit number")
elif num5 >= -99 and num5 <=99:
       print(f"The number {num5} is a two-digit number")
else:
       print(f"The number {num5} is more than two-digit number.")

# 9. Write a program to check weather a student has passed or failed (passing marks = 40)
print("Q9. Answer") 
marks  = int(input("Enter your subject marks :"))
if marks >= 40:
       print("You are pass")
else:
       print("You are failed")   

# 10. Write a program to find weather the number is a multiple of both 3 and 5.
print("Q10. Answer") 
num6 = int(input("Enter the number you want to check :"))
if num6 %3 == 0 and num6 %5 == 0:
       print(f"The number {num6} is divisible by both 3 and 5.")
else:
       print(f" The number {num6} is  not divisible.")


# LADDER IF & NESTED IF:

# 11. Write a program to find the greatest among three numbers.  
print("Q11. Answer")  
num7 = float(input("Enter the first number: "))
num8 = float(input("Enter the second number: "))
num9 = float(input("Enter the third number: ")) 
if num7 >= num8 and num7 >= num9:
    greatest = num7
elif num8 >= num7 and num8 >= num9:
    greatest = num8
else:
    greatest = num9

# Print the final result to the console
print("The greatest number is:", greatest)

# 12.  Write a program to classify a person based on age: Child(<13), Teenage(13-19), Adult(20-59) , Senior(60+).
print("Q12. Answer")  
age_input = input(" Enter your age: ")
age = int(age_input)

if age < 13:
    print("You are a Child.")
elif age >= 13 and age <= 19:
    print("You are a Teenage.")
elif age >= 20 and age <= 59:
    print("You are an Adult.")
else:
    print("You are a Senior.")

# 13.  Write a program to assign grades based on marks: 90-100:A , 75-89:B , 50-74:C , 35-49:D , <35:Fail.  
 
print("Q13. Answer") 
marks_input =int(input("Please enter the student's marks (0-100): "))
if marks_input >= 90 and marks_input <= 100:
    print("Grade: A")
elif marks_input >= 75 and marks_input <= 89:
    print("Grade: B")
elif marks_input >= 50 and marks_input <= 74:
    print("Grade: C")
elif marks_input >= 35 and marks_input <= 49:
    print("Grade: D")
else:
    print("Grade: Fail")

# 14. Write a  program to check the type of triangle(equilateral, isosceles, or scalene) based on sides. 
print("Q14. Answer")  
side1_str = input("Enter the length of the first side: ")
side1 = float(side1_str)

side2_str = input("Enter the length of the second side: ")
side2 = float(side2_str)

side3_str = input("Enter the length of the third side: ")
side3 = float(side3_str)

if side1 == side2 and side2 == side3:
    print("This is an equilateral triangle.")

elif side1 == side2 or side1 == side3 or side2 == side3:
    print("This is an isosceles triangle.")
else:
    print("This is a scalene triangle.")

# 15.Write a program to check if a character is uppercase, lowercase, digit, or special symbol    
print("Q15. Answer")  
char1 = input("Please enter a single character: ")[0]

if 'A' <= char1 and char1 <= 'Z':
    print(f"'{char1}' is an uppercase letter.")
elif 'a' <= char1 and char1 <= 'z':
    print(f"'{char1}' is a lowercase letter.")
elif '0' <= char1 and char1 <= '9':
    print(f"'{char1}' is a digit.")
else:
    print(f"'{char1}' is a special symbol.")


# 16. Write a program to calculate electricity bill based on units:
# UP to 100 units: 5 pre unit
# 101 to 200 units: 7 per unit
# Above 200 units: 10 per unit
print("Q16. Answer")  
units_str = input("Enter the number of units consumed: ")
units = int(units_str)
bill = 0

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 100 * 5
    remaining_units = units - 100
    bill = bill + remaining_units * 7
else:
    bill = 100 * 5
    bill = bill + 100 * 7
    remaining_units = units - 200
    bill = bill + remaining_units * 10

print(f"Your total electricity bill is: {bill}")

# 17. Write a program to determine the largest of four numbers using nested if.
print("Q17. Answer") 
print("Please enter four numbers to find the greatest among them.")
num1_str = input("Enter the first number: ")
num10 = int(num1_str)

num2_str = input("Enter the second number: ")
num11 = int(num2_str)

num3_str = input("Enter the third number: ")
num12 = int(num3_str)

num4_str = input("Enter the fourth number: ")
num13 = int(num4_str)

greatest_number = 0


if num10 > num11:
    if num10 > num12:
        if num10 > num13:
            greatest_number = num10
        else:
            greatest_number = num4
    else:
        if num12 > num13:
            greatest_number = num12
        else:
            greatest_number = num13
else:
    if num11 > num12:
        if num11 > num13:
            greatest_number = num11
        else:
            greatest_number = num13
    else:
        if num12 > num13:
            greatest_number = num12
        else:
            greatest_number = num13

print(f"The greatest number is: {greatest_number}")

# 18. write a program to check if a given year is a century year and also a leap year.
print("Q18. Answer") 
year_str = input("Enter a year: ")
year = int(year_str)

if year % 100 == 0:
    print(f"{year} is a century year.")
    
    if year % 400 == 0:
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")
else:
    print(f"{year} is not a century year.")
    
    if year % 4 == 0:
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")

# 19 Write a program to classify BMI value: Underweight(<18.5), Normal(18.5-24.9), Overweight(25-29.9),Obese(30+) 
print("Q19. Answer")  
weight_str = input("Enter your weight in kilograms: ")
weight = float(weight_str)

height_str = input("Enter your height in meters: ")
height = float(height_str)

# BMI  formula: BMI = weight / (height * height).
bmi = weight / (height * height)

print(f"Your calculated BMI is: {bmi:.2f}")

if bmi < 18.5:
    print("Classification: Underweight")
elif bmi >= 18.5 and bmi <= 24.9:
    print("Classification: Normal weight")
elif bmi >= 25 and bmi <= 29.9:
    print("Classification: Overweight")
else: # bmi >= 30
    print("Classification: Obese")

# 20. Write a program to display the smallest number among three using nested if.   
print("Q20. Answer")   
print("Please enter three numbers to find the smallest among them.")
num1_str = input("Enter the first number: ")
num1 = float(num1_str)

num2_str = input("Enter the second number: ")
num2 = float(num2_str)

num3_str = input("Enter the third number: ")
num3 = float(num3_str)

smallest_number = 0

if num1 < num2:
    if num1 < num3:
        smallest_number = num1
    else:
        smallest_number = num3
else:
    if num2 < num3:
        smallest_number = num2
    else:
        smallest_number = num3

print(f"The smallest number is: {smallest_number}")


#  FOR LOOP PROBLEMS:


# 21. Write a program using a for loop to print all Armstrong number between 100 and 999. (Armstrong number:)
print("Q21. Answer")   
print("Armstrong numbers between 100 and 999 are:")
for num14 in range(100, 1000):
    sum = 0
    temp = num14
    
    while temp > 0:
        digit = temp % 10
        
        sum += digit ** 3
        
        temp //= 10
    
    if num14 == sum:
        print(num14)

# 22. Write a program to generate and display the first n prime numbers using a for loop   
print("Q22. Answer")    
n = int(input("Enter the number of prime numbers to generate: "))

count = 0

num = 2

print(f"The first {n} prime numbers are:")

while count < n:
    is_prime = True

    
    for i in range(2, num):
        if (num % i) == 0:
            is_prime = False
            break

    if is_prime:
        print(num)
        count += 1
    
    num += 1

# 23. Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum  of their digits should not exeed 10.
print("Q23. Answer")   
print("Numbers from 1 to 500 that are divisible by 3 and have a digit sum <= 10:")

for num15 in range(1, 501):
    
    if num15 % 3 == 0:
        sum_of_digits = 0
        temp_num = num15
        
        while temp_num > 0:
            digit = temp_num % 10
            sum_of_digits += digit
            temp_num //= 10
            
        if sum_of_digits <= 10:
            print(num15)


# 24. write a program to print a pyramid of stars(*) of height n. Example n=4. 
print("Q24. Answer")  
n = int(input("Enter the height of the pyramid: "))

for i in range(1, n + 1):
   
    for j in range(n - i):
        print(" ", end="")
    
    
    for k in range(2 * i - 1):
        print("*", end="")
    
    print()

# 25. Write a program to accept a string and check weather it is a pangram( contains all 26 alphaberts at least once ) using for loop. 
print("Q25. Answer")  
input_string = input("Enter a string to check if it's a pangram: ")

input_string = input_string.lower()

alphabet = "abcdefghijklmnopqrstuvwxyz"

is_pangram = True

for char in alphabet:
    if char not in input_string:
        is_pangram = False
        break

if is_pangram:
    print("The string is a pangram.")
else:
    print("The string is not a pangram.")  

# 26. Write a program using for loop to print all twin primes between 1 and 100. (Twin prime: Pairs of prime number with a difference of 2.)  
print("Q26. Answer")   
print("Twin primes between 1 and 100:")
last_prime = 0

for current_num in range(2, 101):
    is_prime = True
    
   
    for i in range(2, current_num):
        if (current_num % i) == 0:
            is_prime = False
            break
            
    if is_prime:
        if current_num - last_prime == 2:
            print(f"({last_prime}, {current_num})")
        
        last_prime = current_num


# 27. Write a program to accept a number from the user and print wheather it is a harshad number(number divisible by the sum of its digits) using for loop.
print("Q27. Answer")   
input_number_str = input("Enter a number to check if it's a Harshad number: ")

original_number = int(input_number_str)

sum_of_digits = 0

for digit_char in input_number_str:
    sum_of_digits += int(digit_char)


if sum_of_digits != 0 and original_number % sum_of_digits == 0:
    print(f"The number {original_number} is a Harshad number.")
else:
    print(f"The number {original_number} is not a Harshad number.")

# 28. Write a program to generate pascal's Triangle up to n rows using a for loop.
print("Q28. Answer")   

n_rows = int(input("Enter the number of rows for Pascal's Triangle: "))
triangle = []

for i in range(n_rows):
    row = [1]
    
    if i > 0:
        previous_row = triangle[i-1]
        

        for j in range(len(previous_row) - 1):
            next_element = previous_row[j] + previous_row[j+1]
            row.append(next_element)
            
        row.append(1)
        
    triangle.append(row)

print("\nPascal's Triangle:")
for i in range(n_rows):
    row_list = triangle[i]
    
    
    num_spaces = n_rows - i - 1
    
    for _ in range(num_spaces):
        print(" ", end=" ")
    
    for element in row_list:
        print(element, end="   ")  
        
    print()

#29. Write a program using for loop to display the sum of the series: 1 square + 2 square + 3 square +.....+ n square.
print("Q29. Answer") 

n = int(input("Enter a positive integer (n) to calculate the sum of squares up to: "))
    
if n <= 0:
        print("Please enter a positive integer.")
else:
        total_sum = 0
        
        for i in range(1, n + 1):
            total_sum = total_sum + (i * i)
            
        print(f"The sum of the series 1^2 + 2^2 + ... + {n}^2 is: {total_sum}")


# 30. Write a program that accepts a number from the user and prints whether it is a Strong number (sum of factorials of digits= number itself) using a foor loop. Example: 145 => 1! +4! +5! =145. 

print("Q30. Answer") 

number_str = input("Enter a positive integer to check if it is a Strong number: ")
original_number = int(number_str)
   

if original_number < 0:
    print("Please enter a positive integer.")
   

def calculate_factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        factorial = 1
        for i in range(2, n + 1):
            factorial *= i
        return factorial

sum_of_factorials = 0
temp_number = original_number

while temp_number > 0:
    digit = temp_number % 10
    
    sum_of_factorials += calculate_factorial(digit)
    
    temp_number //= 10

if sum_of_factorials == original_number:
    print(f"{original_number} is a Strong number.")
else:
    print(f"{original_number} is not a Strong number.")

# While loop Problems

# 31. Write a program using a while loop to find the reverse of a number and check if the number is prime.Example:input = 73--> Reverse=37-->Prime.
print("Q31. Answer") 
a=int(input("Enter a value"))
k=0
while a!=0:
     b = a%10
     k= k*10+b
     a=a//10
print(k)





# 32. Write a program that continues to accept number from the user until the sum of digits of all numbers entered become greater than 100.
print("Q32. Answer") 
import sys
print("---  Digit Sum Game ")
print("Goal: Enter numbers until the total sum of their digits exceeds 100.")
total_digit_sum = 0
while total_digit_sum <= 100:
    try:       
        user_input = input(f"\nTarget: > 100. Current total: {total_digit_sum}\n"
                           "Enter an integer: ")
        number = int(user_input)
        current_digit_sum = sum(int(digit) for digit in str(abs(number)))
        total_digit_sum += current_digit_sum
        
        print(f"-> Digits of {number} sum up to: {current_digit_sum}")
        print(f"-> New cumulative total digit sum: {total_digit_sum}")
        
    except ValueError:
        print("\n*** Invalid input. Please enter  number.")
    except EOFError:
        print("\n ended by user.")
        sys.exit(0)
print(f"GOAL REACHED! The final total sum of digits is: {total_digit_sum}")

# 33. Write a program using while loop to check weather a number is a Duck number (a nnumber containing zero but not starting with zero, e.g, 202, 1203).
print("Q33. Answer") 
print("--- Duck Number Checker ---")
print("A Duck number must contain a zero but cannot start with zero.")
print("Examples: 202, 10, 500. Not Duck: 123, 012, -10.")
while True:
    number_str = input("Enter an integer (or type 'exit' to quit): ").strip()
    if number_str.lower() == 'exit':
        break
    starts_with_zero = number_str.startswith('0')
    is_duck = False
    i = 0
    has_zero_digit = False
    while i < len(number_str):
        if number_str[i] == '0':
            has_zero_digit = True
            break
        i += 1
    if has_zero_digit and not starts_with_zero:
        is_duck = True
    print(f"\nChecking number: {number_str}")
    if is_duck:
        print(f"✅ Result: {number_str} is a DUCK NUMBER.")
    else:
        print(f"❌ Result: {number_str} is NOT a Duck Number.")




# 34.Write a program using a while loop to accept a number and check if it is a Happy number.(A number is happy if replacing it with the sum of square of its digits eventually reaches 1 ). Example:19 is a happy number.
print("Q34. Answer") 
print("Happy Number Checker ")
print("Enter a positive integer. (Example: 19)")
while True:
    n_str = input("Enter number (or 'exit'): ").strip()
    if n_str.lower() == 'exit':
        break
    n = int(n_str)
    seen = set()
    
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d)**2 for d in str(abs(n)))
        
    print(f"\nChecking: {n_str}")
    if n == 1:
        print(f" Result: {n_str} is a HAPPY NUMBER!")
    else:
        print(f" Result: {n_str} is NOT a Happy Number.")



# 35. Write a program using while loop to find the largest prime factor of a given number.
print("Q35. Answer") 
print(" Largest Prime Factor Finder ")
while True:
    n_str = input("Enter a positive integer (or 'exit'): ").strip()
    if n_str.lower() == 'exit':
        break
    try:
        n = int(n_str)
        if n <= 1:
            print("Please enter an integer greater than 1.")
            continue
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        continue

    num = n
    i = 2
    largest_prime = 1
    
    while i * i <= num:
        while num % i == 0:
            largest_prime = i
            num //= i
        i += 1
        
    if num > 1:
        largest_prime = num

    print(f"\nLargest prime factor of {n} is: {largest_prime}")



# 36. Write a program to repeatedly accept a string from the user until the string from the user until the string entered is a palindrom.
print("Q36. Answer") 
print("Enter strings until a palindrome is found (e.g., 'level', 'madam').")
while True:
    user_input = input("Enter a string (or 'exit'): ").strip()
    
    if user_input.lower() == 'exit':
        print("Exiting Palindrome Checker. Goodbye!")
        break
    
    reversed_input = user_input[::-1]
    
    if user_input and user_input == reversed_input:
        print(f"\n✅ SUCCESS! '{user_input}' is a palindrome. Stopping.")
        break
    else:
        print(f"❌ '{user_input}' is NOT a palindrome. Try again.")



# 37. Write a program using while loop to compute the sum of digits of a number until the result become a single-digit number(Digital root). Example: 9875 => 9+8+7+5=29 => 2+9=11 => 1+1=2.
print("Q37. Answer") 
print("Goal: Find the single-digit result by repeatedly summing the digits.")
while True:
    user_input = input("Enter a positive integer (or 'exit' to quit): ").strip()
    if user_input.lower() == 'exit':
        break
    n = int(user_input)
    original_number = n
    if n < 0:
        print("Please enter a non-negative integer.")
        continue
    if n == 0:
        print(f"The Digital Root of 0 is: 0")
        continue
    
    while n >= 10:
        temp_num = n
        new_n = 0
        while temp_num > 0:
            digit = temp_num % 10
            new_n += digit
            temp_num //= 10
        n = new_n
        
    print(f"\nThe Digital Root of {original_number} is: {n}")

# 38. Write a program using while loop to generate the collatz sequence for a given number.(Rule: If n is even => n/2, if odd => 3n+1.Continue until n=1).
print("Q38. Answer") 
print("Collatz Sequence Generator ")
while True:
    n_str = input("Enter a positive integer (or 'exit'): ").strip()
    if n_str.lower() == 'exit':
        break
    try:
        n = int(n_str)
        if n <= 0:
            print("Please enter a positive integer greater than 0.")
            continue
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        continue

    sequence = [n]
    
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    
    print(f"\nCollatz sequence for {n_str}:")
    print(" -> ".join(map(str, sequence)))

   # 39. Write a program using while loop to acept a number and check wheather it is a kaprekar number.(Kaprekar number: if square of the number can be split into two parts whose sum equals the number. Example: 45 sq.=2025 => 20+25=45).
print("Q39. Answer")
print(" Kaprekar Number Checker ")
print("Check if n = (sq_left) + (sq_right), where sq = n*n.")
n_str = input("Enter a positive integer: ").strip()

n = int(n_str)

if n <= 0:
    print(f"\n{n} is not a valid Kaprekar candidate. Please run again and enter a positive integer.")
else:
    square = n * n
    square_str = str(square)
    length = len(square_str)
    is_kaprekar = False
    
    i = 0
    while i < length:
        part1_str = square_str[:i]
        part2_str = square_str[i:]
        
        part1 = 0
        if part1_str:
            part1 = int(part1_str)
            
        part2 = 0
        if part2_str:
            part2 = int(part2_str)
            
        if part1 + part2 == n and part2_str:
            is_kaprekar = True
            break
        i += 1
        
    print(f"\nChecking: {n} (Square: {square})")
    if is_kaprekar:
        print(f"✅ Result: {n} is a KAPREKAR NUMBER. ({part1} + {part2} = {n})")
    else:
        print(f"❌ Result: {n} is NOT a Kaprekar Number.")


# 40. Write a program to simulate an ATM machine using a while loop where a user can:>Check balance, >Deposit money, >Withdrawal money((only if balance is sufficient, >Exit, >Continue until the use chosess to exit))
print("Q40. Answer")
balance = 1000.00
print("--- ATM SIMULATION ---")
print("1: Check Balance")
print("2: Deposit Money")
print("3: Withdrawal Money")
print("4: Exit")
choice_str = input("Enter your choice (1-4): ").strip()
choice = int(choice_str)

if choice == 1:
    print(f"\nYour current balance is: ${balance:.2f}")

elif choice == 2:
    amount_str = input("Enter amount to deposit: ").strip()
    amount = float(amount_str)
    if amount > 0:
        balance += amount
        print(f"\nDeposit successful. New balance: ${balance:.2f}")
    else:
        print("\nInvalid deposit amount.")

elif choice == 3:
    amount_str = input("Enter amount to withdraw: ").strip()
    amount = float(amount_str)
    if amount > 0 and amount <= balance:
        balance -= amount
        print(f"\nWithdrawal successful. Remaining balance: ${balance:.2f}")
    elif amount > balance:
        print("\nInsufficient funds.")
    else:
        print("\nInvalid withdrawal amount.")

elif choice == 4:
    print("\nThank you for using the ATM. Goodbye!")

else:
    print("\nInvalid choice. Transaction aborted.")
    

