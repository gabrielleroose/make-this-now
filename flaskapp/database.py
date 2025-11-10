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


def initialize_db():
    conn = get_connection()

    # TODO: add "create table" variables here
    recipes_table = """
    create table recipes (
    id integer auto_increment primary key,
    slug varchar(__) not null,
    name varchar(__) not null,
    description varchar(__) not null,
    image varchar(__) not null,
    rating integer not null,
    url varchar(__) not null
) engine=InnoDB

    """

    with conn.cursor() as curr:
        print("Dropping tables")
        curr.execute("drop table if exists recipes")
        print("Re-creating tables")
        curr.execute(recipes_table)
    conn.commit()
    conn.close()


if __name__ == "__main__":
    initialize_db()
