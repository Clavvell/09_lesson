from sqlalchemy import create_engine
from sqlalchemy.sql import text

db_connection_string = "postgresql://qa:skyqa@5.101.50.27:5432/x_clients"
OLD_ID = 10
NEW_USER_ID = 55443
USER_EMAIL = "qa@SkyPro.com"

# Тест на добавление
def test_insert():
    engine = create_engine(db_connection_string)
    with engine.connect() as connection:
        with connection.begin():
            connection.execute(
                text(
                    'insert into users(user_email) values (:user_email)'
                ),
                {'user_email': USER_EMAIL}
            )

            result = connection.execute(
                text(
                    'select user_email from users '
                    'where user_email = :user_email'
                ),
                {'user_email': USER_EMAIL}
            )
        row = result.fetchone()
        assert row is not None

        # Удаление
        connection.execute(
            text('DELETE FROM users WHERE user_email = :user_email'),
            {'user_email': USER_EMAIL}
        )


# Тест на изменение
def test_update_user_id():
    engine = create_engine(db_connection_string)

    with engine.connect() as connection:
        with connection.begin():
            # Обновление user_id
            connection.execute(
                text(
                    'UPDATE users SET user_id = :new_id '
                    'WHERE user_id = :old_id'
                ),
                {'new_id': NEW_USER_ID, 'old_id': OLD_ID}
            )
            # Проверяем, что изменение прошло
            result = connection.execute(
                text('SELECT user_id FROM users WHERE user_id = :new_id'),
                {'new_id': NEW_USER_ID}
            )
            row = result.fetchone()
            assert row is not None, "User ID update failed"

            # Отмена изменения — возвращаем старое значение
            connection.execute(
                text(
                    'UPDATE users SET user_id = :old_id '
                    'WHERE user_id = :new_id'
                ),
                {'old_id': OLD_ID, 'new_id': NEW_USER_ID}
            )
            # Проверяем, что откат прошёл
            result = connection.execute(
                text('SELECT user_id FROM users WHERE user_id = :old_id'),
                {'old_id': OLD_ID}
            )
            row = result.fetchone()
            assert row is not None, "Rollback failed"


# тест на удаление
def test_delete():
    engine = create_engine(db_connection_string)
    with engine.connect() as connection:
        with connection.begin():
            connection.execute(
                text('insert into users(user_email) values (:user_email)'),
                {'user_email': USER_EMAIL}
            )
            connection.execute(
                text('DELETE FROM users WHERE user_email = :user_email'),
                {'user_email': USER_EMAIL}
            )
            result = connection.execute(
                text(
                    'select user_email from users '
                    'where user_email = :user_email'
                ),
                {'user_email': USER_EMAIL}
            )
            row = result.fetchone()
            assert row is None