from src.tools.email_tool import read_email

def test_read_email_checks_for_three_emails():
    emails = read_email('data\\emails.json')
    assert isinstance(emails, list)  # Ensure that the returned object is a list
    assert len(emails) == 3 # Ensure that the list has the correct amount of emails