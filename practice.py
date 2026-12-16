# SECTION B: Arithmetic operators
# 5. A boda boda trip coast KES 150. Work out the cost of 3 trips
cost_per_trip = 150
number_of_trips = 3
total_cost = cost_per_trip * number_of_trips
print(f"KES {total_cost}")


# 6. Four friends share a KES 2,350 bill.Print each person's share using /, then //. Use % to find the shillings left over.
bill = "KES 2,350"
bill = float(bill.replace("KES ", "").replace(",", ""))
person_count = 4

# Share using / (Division)
bill_shared = bill / person_count
print(f"KES {bill_shared}")

# Share using // (Floor division)
bill_shared01 = bill // person_count
print(f"KES {bill_shared01}")

# Whats left after sharing the bill
remainder_bill = bill % person_count
print(f"KES {remainder_bill}")

# 7. A hotel packs 47 chapatis in the bags of 6. 
# How many full bags are there. 
total_chapatis = 47
chapatis_per_bag = 6
total_bags_used = total_chapatis // chapatis_per_bag
print(total_bags_used)

# How many chapatis are left over
unpacked_chapatis = total_chapatis % chapatis_per_bag
print(unpacked_chapatis)

# 8. You have KES 1,000 at 10% interest a year. 
# Use ** to work the amount after 3 years. 
# Then round it to 2 decimal places
 
save_amount = 1000
interest_per_year = 0.10
years = 3

total_amount = save_amount * (1 + interest_per_year) ** years
print(f"KES {total_amount:.2f}")

# 9. A class lasts 135 minutes. Convert this to hours and minutes using // and %
class_time_minutes = 135
print(class_time_minutes // 60 , "hours", class_time_minutes % 60, "minutes")

# 10. Predict the result first, 
# then run it: 10 + 4 * 2 ** 2 = 26
# and (10 + 4) * 2 ** 2 = 56
# The difference is because parenthesis in arithmetic operations is done first in the second and the first follows PEMDAS

result1 = 10 + 4 * 2 ** 2
result2 = (10 + 4) * 2 ** 2

print(result1)
print(result2)

# SECTION C: String methods
# 11. name = " kAMAU wanjiru ". Clean it to Kamau Wanjiru 
# using .strip and .title.
# Print it's length before and after cleaning

# Before cleaning
name = " kAMAU wanjiru "
length_name = len(name)
print(length_name)

# cleaning
clean_name = name.strip().title()
print(clean_name)

# After cleaning
print(len(clean_name))

# 12. email = "Amina.Otieno@LuxDevHQ.com"
# Convert it to lowercase
email = "Amina.Otieno@LuxDevHQ.com"
proper_email = email.lower()
print(proper_email)

# Check whether it ends with .com
print(proper_email.endswith(".com"))

# Use .find("@") and slicing to print only the username
print(proper_email.find("@"))

# Slice to print username
print(len(proper_email))
user_name = proper_email[0:12]
print(user_name)

# 13. sentence = "python is fun and python is powerful"
# Count how many times python appears
sentence = "python is fun and python is powerful"
print(sentence.count("python"))

# Replace python with Python
replaced = sentence.replace("python", "Python")
print(replaced)

# Split the sentence into words and print how many words there are
split_sentence = sentence.split()
print(split_sentence)
print(len(split_sentence))

# 14. phone = "0712 345 678". 
# Remove the spaces, check that it is all digits with .isdigit
phone = "0712 345 678"
phone_strip = phone.replace(" ", "")
print(phone_strip.isdigit())

# Change it to the format +254712345678
formatted = phone_strip.replace("0", "+254", 1)
print(formatted)

# 15. Join ["data", "engineering", "cohort", "9"] 
# into data-engineering-cohort-9
joined_data = "-".join(["data", "engineering", "cohort", "9"])
print(joined_data)

# SECTION D: Mini project - M-pesa message reader
mpesa_message = """
QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00.
"""
# Using only string methods and arithmetic
print(mpesa_message)
print(len(mpesa_message))

# 16. Extract the transcation code
transcation_code = mpesa_message[0:9]
print(transcation_code)

# 17. Extract the amount sent and convert it to a number.
# You'll need to remove the comma
amount_sent = mpesa_message[23:31]
convert_amount = amount_sent.replace(",", "")
converted_amount = (float(convert_amount))
print(converted_amount)

# 18. Extract the recipient's name and print it in title case:
# John Kamau [40:50]
recipient = mpesa_message[40:50]
recipient_name = recipient.title()
print(recipient_name)

# 19. Extract the new balnce and the trancation cost as numbers
# new_balance
new_balance = mpesa_message[110:118]
replaced_new_balance = new_balance.replace(",", "")
new_balance1 = (float(replaced_new_balance))
print(new_balance1)

# Transcation fee
transcation_fee = mpesa_message[141:146]
trancation_fee1 = (float(transcation_fee))
print(trancation_fee1)

# 20. Work out the balance before the transcation
# new_balance + amount + cost)
balance_before_transcation = converted_amount + new_balance1 + trancation_fee1
print(balance_before_transcation)

# 21. Workout the transcation cost as a percentage of the amount sent
# Round to 2 decimal places :.2f%
percentage_cost = (trancation_fee1 / converted_amount) * 100
print(f"{percentage_cost:.2f}%")

# 22. Print a clean summary using f-strings.
print(f"Code:  {transcation_code}")
print(f"Sent to: {recipient_name}")
print(f"Amount: KES  {converted_amount}")
print(f"Cost:  KES {trancation_fee1} ({percentage_cost}%)")
print(f"Before: KES {balance_before_transcation}")
print(f"After: KES {new_balance1}")

# BONUS
# Let the user paste any M-pesa "sent" message with input()
# And run the same summary on it
mpesa_message = input("Enter M-pesa sent message: ")

print(f"Code:  {transcation_code}")
print(f"Sent to: {recipient_name}")
print(f"Amount: KES  {converted_amount}")
print(f"Cost:  KES {trancation_fee1} ({percentage_cost}%)")
print(f"Before: KES {balance_before_transcation}")
print(f"After: KES {new_balance1}")
