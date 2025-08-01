main_menu = """
1. Show products
2. Register
3. Login
4. Exit
"""


def get_user_option(menu: str, max_option: int):
    print(menu)
    option = input("Enter your option: ")
    if not (1 <= int(option) <= max_option):
        print("Invalid option number!")
        get_user_option(menu, max_option)

    return option
