from core.database import execute_query


class AuthQueries:
    @staticmethod
    def get_user_by_phone_number(phone_number) -> dict | None:
        query = "SELECT * FROM users WHERE phone_number = %s"
        params = (phone_number,)

        user = execute_query(query=query, params=params, fetch="one")
        return user if user else None

    @staticmethod
    def update_user_is_login(phone_number) -> dict | bool:
        query = "UPDATE users SET is_login = %s WHERE phone_number = %s"
        params = (True, phone_number,)
        execute_query(query=query, params=params)
        return True

    @staticmethod
    def get_active_user() -> dict | None:
        """
        get current is_login user from database
        if not exists return None
        :return:
        """
        query = "SELECT * FROM users WHERE is_login = %s"
        params = (True,)

        user = execute_query(query=query, params=params, fetch="one")
        return user if user else None

    @staticmethod
    def add_user(params: tuple) -> None | bool:
        try:
            query = """INSERT INTO users (full_name, phone_number, password) VALUES (%s, %s, %s)"""
            execute_query(query=query, params=params)
            return True
        except Exception as e:
            print(e)
            return None

    @staticmethod
    def get_verification_code(phone_number, code) -> dict | None:
        try:
            query = "SELECT * FROM codes WHERE phone_number = %s AND code = %s"
            params = (phone_number, code,)

            verification_code = execute_query(query=query, params=params, fetch="one")
            return verification_code if verification_code else None
        except Exception as e:
            print(e)
            return None

    @staticmethod
    def add_code(phone_number, code) -> None | bool:
        try:
            query = """INSERT INTO codes (phone_number, code)
                       VALUES (%s, %s)
                    """
            params = (phone_number, code,)
            execute_query(query=query, params=params)
            return True
        except Exception as e:
            print(e)
            return None

    @staticmethod
    def update_user_status(status, phone_number) -> None | bool:
        try:
            query = "UPDATE users SET is_active = %s WHERE phone_number = %s"
            params = (status, phone_number,)
            execute_query(query=query, params=params)
            return True
        except Exception as e:
            print(e)
            return None

    @staticmethod
    def logout_all_users() -> None | bool:
        try:
            query = "UPDATE users SET is_login = False"
            execute_query(query=query)
            return True
        except Exception as e:
            print(e)
            return None


class AdminViewsQuery:
    @staticmethod
    def show_users_query():
        try:
            query = """SELECT * FROM users ORDER BY id"""
            users = execute_query(query=query, fetch="all")
            return users if users else None

        except Exception as err:
            print(err)
            return None


    @staticmethod
    def get_user_products_query(phone_number):
        try:
            query = """SELECT p.id,
                              u.full_name,
                              p.title, 
                              p.price,
                              p.created_at
                       FROM posts AS p
                                JOIN users AS u ON p.user_id = u.id
                       WHERE u.phone_number = %s;"""
            params = (phone_number, )
            products = execute_query(query=query, params=params, fetch="all")
            return products if products else None
        except Exception as err:
            print(err)
            return None


    @staticmethod
    def get_products_by_status_query(status):
        try:
            query = """SELECT * FROM posts WHERE is_active = %s"""
            params = (status, )
            products = execute_query(query=query, params=params, fetch="all")
            return products if products else None

        except Exception as err:
            print(err)
            return None


    @staticmethod
    def num_all_products_query():
        try:
            query = """SELECT
                            COUNT(*) AS total_posts,
                            COUNT(CASE WHEN is_active = true THEN 1 END) AS active_posts,
                            COUNT(CASE WHEN is_active = false THEN 1 END) AS inactive_posts
                        FROM posts;
"""
            products = execute_query(query=query, fetch="all")
            return products if products else None

        except Exception as err:
            print(err)
            return None


    @staticmethod
    def update_user_data_query(column_name, column_value, user_id):
        try:
            allowed_columns = ['password', 'phone_number']
            if column_name not in allowed_columns:
                raise ValueError("Invalid column name!")
            query = f"""UPDATE users SET {column_name} = %s WHERE id = %s"""
            params = (column_value, user_id,)
            execute_query(query=query, params=params)
            return True
        except Exception as err:
            print(err)
            return None