num=int(input("Enter a number:"))
odd_numbers=[i for i in range(num)if i%2!=0]
odd_numbers_copy=[i for i in odd_numbers]
fruits=["apple","banana","mango","orange","grapes"]
capitalized_fruits=[fruits.capitalized() for fruit in fruits]
print("Odd numbers under",num,":",odd_numbers)
print("Copy of odd numbers:",odd_numbers_copy)
print("Capitalized fruits",capitalized_fruits)