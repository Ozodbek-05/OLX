from apps.auth.queries import AuthQueries, AdminViewsQuery
from datetime import datetime
from core.utils import get_user_option, update_menu


class AdminViews(AdminViewsQuery):
    def show_users(self):
        users = self.show_users_query()
        if users:
            for user in users:
                print(f"ID: {user['id']} | Name: {user['full_name']} | Phone Number: {user['phone_number']} | Verified: {user['is_active']} | Date: {user['created_at']}")
        else:
            print("Users not found!!")


    def get_user_products(self):
        self.show_users()
        phone_number = input("Phone Number: ")
        products = self.get_user_products_query(phone_number=phone_number)
        if products:
            for product in products:
                print(f"ID: {product[0]}  Name: {product[1]}  Price: {product[3]}  Description: {product[2]}  Status: {product[4]}  Date: {product[4]}")
        else:
            print("Products not found!!")


    def get_active_products(self):
        products = self.get_products_by_status_query(status="true")
        if products:
            for product in products:
                print(
                    f"ID: {product[0]}  Name: {product[1]}  Price: {product[3]}  Description: {product[2]}  Status: {product[4]}  Date: {product[4].strftime('%Y-%m-%d %H:%M:%S')}")
        else:
            print("Active Products not found")


    def get_inactive_products(self):
        products = self.get_products_by_status_query(status="false")
        if products:
            for product in products:
                print(
                    f"ID: {product[0]}  Name: {product[1]}  Price: {product[3]}  Description: {product[2]}  Status: {product[4]}  Date: {product[4].strftime('%Y-%m-%d %H:%M:%S')}")
        else:
            print("Active Products not found")


    def get_num_products(self):
        products = self.num_all_products_query()
        if products:
            print(f"Total Number of products: {products[0][0]}\nActive number of products: {products[0][1]}\nInactive number of products: {products[0][2]}")
        else:
            print('No products found!!')


    def update_user_data(self):
        self.show_users()
        user_id = input("Enter user ID: ")
        option = get_user_option(menu=update_menu, max_option=2)
        if option == "1":
            phone_number = input("Enter a new phone number: ")
            self.update_user_data_query(column_name='phone_number', column_value=phone_number, user_id=user_id)
            return "Phone Number is updated"
        else:
            password = input("Enter new password: ")
            self.update_user_data_query(column_name='password', column_value=password, user_id=user_id)
            return "Password is updated"