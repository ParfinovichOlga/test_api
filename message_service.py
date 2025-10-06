from collections import deque
from mailing_queue import Message
from typing import Deque


class SendingMessageHandler:
    """Handels message sending."""
    def __init__(self):
        """Storing message requests from the mailing_queue module."""
        self.request_queue = deque()

    def send_message(self, data: dict):
        """Send a message to a user."""
        print(f"'{data['text']}' was sent to {data['name']} tel. {data['phone']}")

    def consume(self):
        """Process requests from the mailing queue module."""
        while self.request_queue:
            message = self.request_queue.popleft()
            self.send_message(message.body)
            self.response(to=message.reply_to, id=message.id, payload=message.body)

    def response(self, to: Deque, id: str, payload: dict):
        """Sends a response to a message sender."""
        message = Message(body=payload, id=id, reply_to=None)
        to.append(message)


email_sender = SendingMessageHandler()
