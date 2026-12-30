print("Yo, GitHub!")
print("You can refer me as Hanashin.")
print("I'm exploring Python.")
print("One day, I'm going to build things that reach space.")
#freecodecamp lab
distance_mi = 1
is_raining = False
has_bike = True
has_car = True
has_ride_share_app = True

if not distance_mi:
    print(False)
elif distance_mi <= 1:
    if not is_raining: 
        print(True)
    else:
        print(False)
elif distance_mi > 1 and distance_mi <= 6:
    if has_bike and not is_raining:
        print(True)
    else:
        print(False)
elif  distance_mi > 6:
    if has_ride_share_app or has_car:
        print(True)
    else:
        print(False)
#freecodecamp workshop
base_price = 15
age = 21
seat_type = 'Gold'
show_time = 'Evening'

if age > 17:
    print('User is eligible to book a ticket')

if age >= 21:
    print('User is eligible for Evening shows')
else:
    print('User is not eligible for Evening shows')

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print('User qualifies for membership discount')
else:
    print('User does not qualify for membership discount')
print(f'Discount: {discount:.2f}')

extra_charges = 0
if show_time == 'Evening' or is_weekend:
    extra_charges = 2
    print('Extra charges will be applied')
else:
    print('No extra charges will be applied')
print(f'Extra charges: {extra_charges:.2f}')

if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
    print('Ticket booking condition satisfied')

    service_charges = 0
    if seat_type == 'Premium':
        service_charges = 5
    elif seat_type == 'Gold':
        service_charges = 3
    else:
        service_charges = 1
    print(f'Service charges: {service_charges:.2f}')

    final_price = base_price + extra_charges + service_charges - discount  
    print(f'Final price of ticket: {final_price:.2f}')   
else:
    print('Ticket booking failed due to restrictions')
#workshop 2
email = 'alice.johnson@company.com'
print(f'Email: {email}')

at_position = email.find('@')
print(f'Position of @: {at_position}')

username = email[:at_position]
print(f'Username: {username}')

has_at = '@' in email
print(f'Has @ symbol: {has_at}')

has_com = '.com' in email
print(f'Has .com: {has_com}')

messy_name = '  sARaH dAVis  '
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = '  SARAH.DAVIS@COMPANY.COM  '
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f'Name badge: {name_badge}')

job_title = 'sOFTWARE ENGINEER'
clean_title = job_title.capitalize()
print(f'Job title: {clean_title}')

at_pos = clean_email.find('@')
email_user = clean_email[:at_pos]

print(f'Email: {clean_email}')
print(f'Username: {email_user}')

display_name = email_user.replace('.', ' ').title()
print(f'Display name: {display_name}')

phone = '123-456-7890'
phone_clean = phone.replace('-', '')
print(f'Phone with dashes: {phone}')
print(f'Phone without dashes: {phone_clean}')

full_address = '123 Main Street, Springfield, IL'
address_parts = full_address.split(', ')
print(f'Address parts: {address_parts}')

rejoined = ' | '.join(address_parts)
print(f'Rejoined: {rejoined}')

employee_code = 'EMP-2024-SD'
starts_with_emp = employee_code.startswith('EMP')
ends_with_com = clean_email.endswith('.com')

print(f'Code: {employee_code}')
print(f'Starts with EMP: {starts_with_emp}')
print(f'Clean email: {clean_email}')
print(f'Ends with .com: {ends_with_com}')

badge_is_upper = name_badge.isupper()
print(f'Badge is uppercase: {badge_is_upper}')

email_is_lower = clean_email.islower()
print(f'Email is lowercase: {email_is_lower}')

dot_count = clean_email.count('.')
dash_count = employee_code.count('-')
#bill spliter
running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks
print(f'Total bill so far: {running_total:.2f}')

tip = running_total * 0.25
print(f'Tip amount: {tip:.2f}')

running_total += tip
print(f'Total with tip: {running_total:.2f}')

final_bill = running_total / num_of_friends
print(f'Bill per person: {final_bill:.2f}')

each_pays = round(final_bill, 2)
print('Each person pays:', each_pays)
#kitchen inventory, fuck it was 
available_eggs = 1
available_flour = 2
available_sugar = 3

def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar
    print(f'The kitchen has {total_items} total items:')
    print(f'- {available_eggs} eggs')
    print(f'- {available_flour} flour')
    print(f'- {available_sugar} sugar')

check_kitchen_stock()

def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print('The kitchen does not have enough eggs.')
        return available_eggs

    print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
    return available_eggs - eggs_to_use

use_eggs(available_eggs, 1)
print(available_eggs)

def make_fried_egg(available_eggs):
    has_enough_eggs = available_eggs >= 1

    if has_enough_eggs:
        available_eggs = use_eggs(available_eggs, 1)
        print('Made a fried egg. Yummy!')
    else:
        print('Could not make a fried egg. Not enough eggs!')

    return available_eggs

available_eggs = make_fried_egg(available_eggs)

check_kitchen_stock()
#In this lab, you will write a function that calculates the final price of an item after applying a percentage discount.

#For example, if the price of an item is 50 and a discount of 20 is applied, the discount amount is 10, and the final price is 40.

#Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

#User Stories:

#You should define a function named apply_discount.

#The apply_discount function should take exactly two parameters: price and discount.

#If price is not a number (int or float), the function should return the string The price should be a number.

#If discount is not a number (int or float), the function should return the string The discount should be a number.

#If price is less than or equal to 0, the function should return the string The price should be greater than 0.

#If discount is less than 0 or greater than 100, the function should return the string The discount should be between 0 and 100.

#If both inputs are valid, the function should calculate the discount as a percentage of the price.

#The function should return the final price after applying the discount.

#Tests:
#Passed:1. You should have a function named apply_discount.
#Passed:2. Your apply_discount function should take two parameters: price and discount.
#Passed:3. When apply_discount is called with a price (first argument) that is not a number (int or float), it should return The price should be a number.
#Passed:4. When apply_discount is called with a discount (second argument) that is not a number (int or float), it should return The discount should be a number.
#Passed:5. When apply_discount is called with a price lower than or equal to 0, it should return The price should be greater than 0.
#Passed:6. When apply_discount is called with a discount lower than 0 or greater than 100, it should return The discount should be between 0 and 100.
#Passed:7. apply_discount(100, 20) should return 80.
#Passed:8. apply_discount(200, 50) should return 100.
#Passed:9. apply_discount(50, 0) should return 50.
#Passed:10. When apply_discount is called with a discount of 100, it should return 0.
#Passed:11. apply_discount(74.5, 20.0) should return 59.6.

#program
def apply_discount(price, discount):
    if type(price)!=int and type(price)!=float:
        return('The price should be a number')
    elif type(discount)!=int and type(discount)!=float:
        return('The discount should be a number')
    
    if price <= 0:
        return('The price should be greater than 0')
    elif discount < 0 or discount > 100:
        return('The discount should be between 0 and 100')

    final_price = price * (1- discount/100)
    return(final_price)

final_price = apply_discount(100,20)
print(f'{final_price} is the total amount')
 #caesar ciper
def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

def encrypt(text, shift):
    return caesar(text, shift)
    
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)

encrypted_text ='Pbhentr vf sbhaq va hayvxryl cynprf.'
decrypted_text = decrypt(encrypted_text, 13)
print(encrypted_text)
print(decrypted_text)
# Python program to display a photo gallery in the terminal
print('-' * 34)
print('\nWelcome to my Python Photo Gallery\n')
print('-' * 34 + '\n')

person_face = '(^_^)'
person_arms = '>-|-<'
person_legs = '_/ \_'

frame = '||'

cat_top = '(\'.\')__/'
cat_bottom = '    //\\\\'

space = ' '
people_spacer = space * 8
family_spacer = space * 4
cat_spacer = space * 10

# People photo
print(people_spacer + frame + '=============' + frame)
print(people_spacer + frame, person_face, person_face, frame)
print(people_spacer + frame, person_arms, person_arms, frame)
print(people_spacer + frame, person_legs, person_legs, frame)
print(people_spacer + frame + '=============' + frame)

# Family photo
print(family_spacer + frame + '=' * 22 + frame)
print(family_spacer + frame + space * 22 + frame)
print(family_spacer + frame, person_face + space * 10 + person_face, frame)
print(family_spacer + frame, person_arms, cat_top, person_arms, frame)
print(family_spacer + frame, person_legs, cat_bottom, person_legs, frame)
print(family_spacer + frame + space * 22 + frame)
print(family_spacer + frame + '=' * 22 + frame)

# Cat photo
print(cat_spacer + frame + '==========' + frame)
print(cat_spacer + frame, cat_top, frame)
print(cat_spacer + frame, cat_bottom, frame)
print(cat_spacer + frame + '==========' + frame)
