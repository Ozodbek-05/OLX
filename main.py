import logging

from apps.auth.admin_views import AdminViews
from apps.auth.views import RegisterView, LogoutView, LoginView
from apps.messages.views import MessageView
from apps.posts.utils import show_all_products
from apps.posts.views import ProductsView
from core.utils import main_menu, user_menu, get_user_option, execute_tables, message_menu, admin_menu, comments_menu

logging.basicConfig(level=logging.INFO, filename='logs.log')
logger = logging.getLogger(__name__)


class Menu:
    def main_menu(self):
        option = get_user_option(menu=main_menu, max_option=4)
        if option == "1":
            show_all_products()
            if option == "2":
                return self.main_menu()
        elif option == "2":
            result = RegisterView().register()
            if not result:
                print("Something get wrong, try again later")
        elif option == "3":
            user = LoginView().login()
            if user == 'user':
                return self.user_menu()
            elif user == 'admin':
                return self.admin_menu()
            print("Invalid phone number or password")
        return self.main_menu()


    def user_menu(self):
        products_view = ProductsView()
        option = get_user_option(menu=user_menu, max_option=6)
        if option == "1":
            products_view.show_my_products()
        elif option == "2":
            if MessageView().show_all_users():
                option = get_user_option(message_menu, max_option=2)
                if option == "1":
                    MessageView().send_message()
            return self.user_menu()
        elif option == "3":
            products_view.add_product()
        elif option == "4":
            products_view.update_product()
        elif option == "5":
            products_view.delete_product()
        elif option == "6":
            print("Good Bye!!")
            LogoutView.logout_all_users()
            return self.main_menu()
        return self.user_menu()


    def admin_menu(self):
        option = get_user_option(menu=admin_menu, max_option=7)
        admin_views = AdminViews()
        if option == "1":
            admin_views.show_users()
        elif option == "2":
            admin_views.get_user_products()
        elif option == "3":
            admin_views.get_active_products()
        elif option == "4":
            admin_views.get_inactive_products()
        elif option == "5":
            admin_views.get_num_products()
        elif option == "6":
            print(admin_views.update_user_data())
        elif option == "7":
            print("Good Bye!!")
            return self.main_menu()
        return self.admin_menu()


if __name__ == '__main__':
    execute_tables()
    LogoutView.logout_all_users()
    Menu().main_menu()
