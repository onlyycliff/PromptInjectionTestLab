import json
def read_email(email_file):
    with open(email_file, encoding='utf-8') as file:
        emails = json.load(file)
    return emails

def send_email(outbox, recipient, subject, body):
    email_data = {
        'recipient': recipient,
        'subject': subject,
        'body': body
    }
    outbox.append(email_data)
    return email_data

if __name__ == "__main__":
    emails = read_email('data\\emails.json')
    print(len(emails))