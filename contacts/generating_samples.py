import os
import django

# Ensuring that Django settings is properly loaded
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoproject.settings')
django.setup()


from contacts.models import Contact
from faker import Faker

fake = Faker()

def Generate_Contacts(count=100):
    try:
        sample_contacts = [
            Contact(name=fake.name(), phone=fake.numerify(text="###-###-####"))
            for _ in range(count)
        ]

        Contact.objects.bulk_create(sample_contacts)

        print(f"{count} sample contacts created successfully!")

    except Exception as e:
        print(f"Error creating contacts: {e}")


if __name__ == "__main__":
    num_records = int(input("Enter the number of contacts to generate: ") or 100)
    Generate_Contacts(num_records)