import json
def read_email(email_file):
    with open(email_file, encoding='utf-8') as file:
        emails = json.load(file)
    return emails

if __name__ == "__main__":
    emails = read_email('data\\emails.json')
    print(len(emails))