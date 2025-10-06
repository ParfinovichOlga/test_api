from collections import deque
from typing import Deque
import uuid


class Message:
    """A message object containing id, body, reply_to fields."""
    def __init__(self, id: str, body: str, reply_to: Deque):
        self.id = id
        self.body = body
        self.reply_to = reply_to

    def __repr__(self):
        return str(self.body)


class MessageHandler:
    """Handels message queuing and response management."""
    def __init__(self):
        """Storing message response from message service after emails are sent."""
        self.response_queue = deque()

    def consume(self):
        """Confirms that a response was recieved."""
        while self.response_queue:
            self.response_queue.popleft()

    def request(self, payload: dict, to: Deque):
        """Enqueue message requests for processing.."""
        id = str(uuid.uuid4())
        message = Message(id=id, body=payload, reply_to=self.response_queue)
        to.append(message)


message_handler = MessageHandler()
