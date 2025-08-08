from symtable import Class

from apps.posts.models import comments_query
from core.database import execute_query


class ProductsQueries:
    @staticmethod
    def show_my_products_query(phone_number):
        try:
            query = """SELECT
                            p.id,
                            p.title,
                            p.description,
                            p.price,
                            p.created_at,
                            u.full_name
                        FROM posts AS p
                        JOIN users AS u ON p.user_id = u.id
                        WHERE u.phone_number = %s;"""
            params = (phone_number, )
            products = execute_query(query=query, params=params, fetch="all")
            return products if products else None
        except Exception as er:
            print(er)
            return None


    @staticmethod
    def show_all_products_query():
        try:
            query = """SELECT * FROM posts ORDER BY id"""
            products = execute_query(query=query, fetch="all")
            return products if products else None
        except Exception as er:
            print(er)
            return None

    @staticmethod
    def add_product_query(product_name, description, price, user_id):
        try:
            query = """INSERT INTO posts (title, description, price, user_id) VALUES (%s, %s, %s, %s)"""
            params = (product_name, description, price, user_id,)
            execute_query(query=query, params=params)
            return True
        except Exception as er:
            print(er)
            return None

    @staticmethod
    def update_product_query(column_name: str, column_value: str | int, product_id: int):
        try:
            allowed_columns = ['title', 'description', 'price', 'is_active']
            if column_name not in allowed_columns:
                raise ValueError("Invalid column name!")

            query = f"""UPDATE posts SET {column_name} = %s, updated_at = CURRENT_TIMESTAMP  WHERE id = %s"""
            params = (column_value, int(product_id))
            execute_query(query=query, params=params)
            return True
        except Exception as er:
            print("Error:", er)
            return None




    @staticmethod
    def delete_product_query(product_id):
        try:
            query = """DELETE FROM posts WHERE id = %s"""
            params = (product_id,)
            execute_query(query=query, params=params)
            return True
        except Exception as er:
            print(er)
            return None


class CommentsQuery:
    @staticmethod
    def add_comment_query(user_id, post_id, comment):
        try:
            query = """INSERT INTO comments (user_id, post_id, comment) VALUES (%s, %s, %s)"""
            params = (user_id, post_id, comment,)
            execute_query(query=query, params=params)
            return True

        except Exception as err:
            print(err)
            return None

    @staticmethod
    def get_comment_query(post_id):
        try:
            query = """SELECT
                            users.id,
                            users.full_name,
                            comments.comment,
                            comments.created_at
                        FROM comments
                        JOIN users ON comments.user_id = users.id
                        WHERE comments.post_id = %s;"""
            params = (post_id,)
            comments = execute_query(query=query, params=params, fetch="all")
            return comments if comments else None
        except Exception as err:
            print(err)
            return None


