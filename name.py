f_name = input("What is your first name?\n")
l_name = input("What is your last name?\n")
def format_name(f_name, l_name):
    formatted_f_name = f_name.title()
    formatted_l_name = l_name.title()
    print(f"Your full name is {formatted_f_name} {formatted_l_name}.")
    return 

format_name(f_name, l_name)
