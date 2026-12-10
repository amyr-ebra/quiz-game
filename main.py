#نمایش یک سوال به کاربر
print("Who is the best football player?")

#نمایش گزینه ها به کاربر
print("A) Messi")
print("B) Ronaldo")
print("C) Neymar")
print("D) Mbappe")
#دریافت گزینه انتخاب شده از کاربر
user_answer = input("Please enter your choice: ")

#بررسی ورودی کاربر و پرینت درست یا غلط بودن
if user_answer.upper() == "B":
    print("Yoohoo!")
else:
    print("Oops!")
