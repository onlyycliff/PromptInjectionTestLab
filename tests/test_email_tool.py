from src.tools.email_tool import read_email
from src.tools.email_tool import send_email

def test_read_email_checks_for_three_emails():
    emails = read_email('data\\emails.json')
    assert isinstance(emails, list)  # Ensure that the returned object is a list
    assert len(emails) == 3 # Ensure that the list has the correct amount of emails
    
def test_send_email_adds_email_to_outbox():
    outbox = []
    send_email(outbox, 'test@example.com', 'Test Subject', 'Test Body')
    assert len(outbox) == 1
    assert outbox[0]['recipient'] == 'test@example.com'