from ocean import get_similar_companies
from prospeo import get_decision_makers
from eazyreach import get_email
from brevo import send_email

domain = input("Enter company domain: ")

companies = get_similar_companies(domain)

contacts = []
emails = []

for company in companies:

    people = get_decision_makers(company)

    for person in people:

        contacts.append(person)

        email = get_email(person["linkedin"])

        if email:
            emails.append({
                "name": person["name"],
                "email": email
            })

print("\n========== SUMMARY ==========")
print("Companies Found:", len(companies))
print("Contacts Found:", len(contacts))
print("Emails Found:", len(emails))

choice = input("\nSend Emails? (Y/N): ")

if choice.upper() == "Y":

    for item in emails:
        send_email(
            item["email"],
            item["name"]
        )

    print("\nAll Emails Sent!")

else:
    print("\nCancelled.")