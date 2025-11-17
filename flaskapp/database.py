import csv
import os

import pymysql


def load_password():
    path = os.path.join(os.path.expanduser("~"), "i211f25-password.txt")
    with open(path) as fh:
        return fh.read().strip()


DB_PASSWORD = load_password()


def get_connection():
    return pymysql.connect(
        host="db.luddy.indiana.edu",
        user="i211f25_groose",
        password=DB_PASSWORD,
        database="i211f25_groose",
        cursorclass=pymysql.cursors.DictCursor,
    )

def add_recipe(recipe: dict):
    conn = get_connection()
    with conn.cursor() as curr:
        curr.execute(
            """
            insert into recipes
                (slug, name, description, image, rating, url)
            values
                (%s, %s, %s, %s, %s, %s)
            """,
            (recipe["slug"], recipe["name"], recipe["description"], recipe["image"], recipe["rating"], recipe["url"])
        )
    conn.commit()
    conn.close()

def get_recipes() -> list[dict]:
    conn = get_connection()
    with conn.cursor() as curr:
        curr.execute("select * from recipes")
        recipes = curr.fetchall()
    conn.close()
    return recipes


def get_one_recipe(rid: int) -> dict:
    conn = get_connection()
    with conn.cursor() as curr:
        curr.execute("select * from recipes where id = %s", (rid,))
        recipe = curr.fetchone()
    conn.close()
    return recipe


def delete_recipe(rid: int) -> None:
    conn = get_connection()
    with conn.cursor() as curr:
        curr.execute("delete from recipes where id = %s", (rid,))
        ...
    conn.commit()
    conn.close()

def update_rating(rid: int, new_rating: int) -> None:
    conn = get_connection()
    with conn.cursor() as curr:
        curr.execute("update recipes set rating = %s where id = %s", (new_rating, rid,))
        ...
    conn.commit()
    conn.close()



def initialize_db():
    conn = get_connection()

    # TODO: add "create table" variables here
    recipes_table = """
    create table recipes (
    id integer auto_increment primary key,
    slug varchar(50) not null,
    name varchar(50) not null,
    description varchar(800) not null,
    image varchar(100) not null,
    rating integer not null,
    url varchar(255) not null
    ) engine=InnoDB

    """

    with conn.cursor() as curr:
        print("Dropping tables")
        curr.execute("drop table if exists recipes")
        print("Re-creating tables")
        curr.execute(recipes_table)
    conn.commit()
    conn.close()

    with open("recipes.csv") as csvf:
        recipes = list(csv.DictReader(csvf))

    for row in recipes:
        add_recipe(row)


if __name__ == "__main__":
    initialize_db()

    # test my functions
    # print(get_recipes())
