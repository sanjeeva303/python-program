total_bill = 1500      # total bill in rupees
number_of_people = 3   # total people sharing the bill
if number_of_people > 0:   # condition to avoid division by zero
    amount_per_person = total_bill / number_of_people
    print("Total Bill Amount:", total_bill)
    print("Number of People:", number_of_people)
    print("Each Person Should Pay:", amount_per_person)

else:
    print("Number of people must be greater than zero")