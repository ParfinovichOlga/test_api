from database import db, User
from mailing_queue import message_handler
from message_service import email_sender
import csv


USER_STRUCTURE = ["name", "phone"]


def inset_values_from_csv_to_db(table_name: str, csv_file_path: str):
    """Insert values into the specified table from CSV file."""
    table = db.get_table(table_name)
    if table is None:
        raise KeyError(f"Table {table} doesn't exist")
    with open(csv_file_path) as file:
        data = csv.reader(file)
        lines = 0
        for row in data:
            if lines == 0:
                if row != USER_STRUCTURE:
                    raise Exception("File schema doesn't match table schema")
            else:
                new_user = User(name=row[0], phone=row[1])
                db.add_to_table(table_name, new_user)
            lines += 1
    return print(f"INSERT 0 {lines - 1}")


def send_messages(title: str, text: str):
    """Queue a message for all users and send it."""
    users = db.get_table("users")
    for user in users:
        payload = user.__dict__
        payload["title"] = title
        payload["text"] = text
        message_handler.request(payload, email_sender.request_queue)
    email_sender.consume()
    message_handler.consume()


inset_values_from_csv_to_db("users", "c.csv")
print(db.get_table("users"))
send_messages("Add", "Buy fridge with 50% discount")
for item in email_sender.request_queue:
    print(item)
print(message_handler.response_queue)
print(email_sender.request_queue)
