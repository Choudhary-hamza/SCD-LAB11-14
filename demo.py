from notifications import EmailChannel, NotificationDispatcher, PushChannel, SMSChannel
from whatsapp import WhatsAppChannel

channels = [EmailChannel(), SMSChannel(), PushChannel(), WhatsAppChannel()]
dispatcher = NotificationDispatcher(channels)
dispatcher.notify("student@example.com", "AI Seminar starts at 10:00 in Hall A")
