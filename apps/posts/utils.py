from apps.posts.queries import ProductsQueries
from datetime import datetime

from apps.posts.views import CommentsView


def show_all_products():
    products = ProductsQueries.show_all_products_query()
    if products:
        is_found = False
        for product in products:
            if product[4] is True:
                is_found = True
                print(f"ID: {product[0]} | Name: {product[1]} | Price: {product[3]}")

        product_id = int(input("Enter product ID: "))
        for product in products:
            if product[4] is True and product[0] == product_id:
                print(f"ID: {product[0]} | Name: {product[1]} | Price: {product[3]} | Description: {product[2]} | Date: {product[-3]}")
        CommentsView().add_comment(product_id)

        if not is_found:
            print("There are no products yet!!")
    else:
        print("Products not found, please refresh the page!!")