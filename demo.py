from notifications import EmailChannel, NotificationDispatcher, PushChannel, SMSChannel
from whatsapp import WhatsAppChannel

# create the channels
channels = [EmailChannel(), SMSChannel(), PushChannel(), WhatsAppChannel()]
# create the dispatcher
dispatcher = NotificationDispatcher(channels)
# send the notification
dispatcher.notify("student@example.com", "AI Seminar starts at 10:00 in Hall A")
