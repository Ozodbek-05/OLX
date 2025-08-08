from requests import options

from apps.auth.queries import AuthQueries
from apps.posts.queries import ProductsQueries, CommentsQuery
from core.utils import get_user_option, comments_menu


class ProductsView(ProductsQueries):
    def show_my_products(self):
        phone_number = AuthQueries.get_active_user()
        products = self.show_my_products_query(phone_number=phone_number[2])
        if products:
            for product in products:
                print(f"ID: {product[0]}  Name: {product[1]}  Price: {product[3]}")
            print("--------------------------------------------------------------")

            product_id = int(input("Product ID: "))
            for product in products:
                if product['id'] == product_id:
                    print(f"ID: {product[0]}  Name: {product[1]}  Price: {product[3]}  Description: {product[2]}  Status: {product[4]}  Date: {product[4]}")
                    CommentsView().get_product_comment(product_id=product_id)



        else:
            print("There are no products yet!!")


    def add_product(self):
        user = AuthQueries.get_active_user()
        product_name = input("Product name: ")
        description = input("Description: ")
        price = int(input("Price: "))
        result = self.add_product_query(product_name=product_name, description=description, price=price,user_id=user[0])
        if result:
            print("New product has been added successfully!!!")
        else:
            print("Oops something went wrong. Try again later")


    def update_product(self):
        self.show_my_products()
        print("-------------------------------------------")
        product_id = int(input("Product ID: "))
        print("1. Update Name\n2. Update Description\n3. Update Price\n4. Update Status")
        choice = input("Which one do you want to update: ")
        if choice == "1":
            product_name = input("Enter a new name: ")
            result = self.update_product_query(column_name="title", column_value=product_name, product_id=product_id)
            if result:
                print("Product name is updated!!")
                return None
            else:
                print("Something went wrong!!")
                return None

        elif choice == "2":
            description = input("Update description: ")
            result = self.update_product_query(column_name="description", column_value=description, product_id=product_id)
            if result:
                print("Description is updated!!")
                return None
            else:
                print("Something went wrong!!")
                return None

        elif choice == "3":
            price = int(input("Enter new price: "))
            result = self.update_product_query(column_name="price", column_value=price, product_id=product_id)
            if result:
                print("Price is updated!!")
                return None
            else:
                print("Something went wrong!!")
                return None

        elif choice == "4":
            status = input("Status(true/false): ").strip().lower()
            if status.startswith("t"):
                result = self.update_product_query(column_name= 'is_active', column_value=True, product_id=product_id)
                if result:
                    print("Status is updated!!")
                    return None
                else:
                    print("Something went wrong!!")
                    return None
            elif status.startswith("f"):
                result = self.update_product_query(column_name="is_active", column_value=False, product_id=product_id)
                if result:
                    print("Status is updated!!")
                    return None
                else:
                    print("Something went wrong!!")
                    return None
            else:
                print("Just enter true or false")
                return self.update_product()

        else:
            print("Invalid choice!!")
            return self.update_product()


    def delete_product(self):
        self.show_my_products()
        print("-------------------------------------------")
        product_id = input("Product ID: ")
        result = self.delete_product_query(product_id=product_id)
        if result:
            print("Product is deleted successfully!!")
        else:
            print("Something went wrong, please try again later!!")



class CommentsView(CommentsQuery):
    def add_comment(self, product_id):
        option = get_user_option(menu=comments_menu, max_option=2)
        if option == "1":
            phone_number = input("Enter your phone number: ")
            user = AuthQueries().get_user_by_phone_number(phone_number=phone_number)
            if user:
                text = input("Comment: ")
                self.add_comment_query(user_id=user['id'], post_id=product_id, comment=text)
                print("Comment is send successfully!!")
                return True
            else:
                print("To send a comment, please register your number!!")
        return None




    def get_product_comment(self, product_id):
        comments = self.get_comment_query(post_id=product_id)
        if comments:
            print("\n------------ Comments ------------ ")
            for comment in comments:
                print(f"ID: {comment[0]} | {comment['full_name']}: {comment['comment']}        Date: {comment['created_at']}")
            print("---------------------------------------------------------------")
            print("1. Reply\n2. Back")
            choice = input("Enter your choice: ")
            if choice == "1":
                user = AuthQueries.get_active_user()
                for comment in comments:
                    print(f"UserID: {comment[0]} | {comment['full_name']}: {comment['comment']}        Date: {comment['created_at']}")
                user_id = input("Enter user ID: ")
                comment = input("Comments here: ")
                self.add_comment_query(user_id=user[0], post_id=product_id, comment=comment)
                print("Comment is send!!")
                return True
            elif choice == "2":
                return ProductsView().show_my_products_query(None)
            else:
                print("Invalid choice!!")
                return None
        else:
            print("You do not have any comments yet!!")
            return None
