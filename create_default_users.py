import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventory_project.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

def create_user(username, password, email, role):
    user, created = User.objects.get_or_create(username=username, defaults={
        'email': email,
        'role': role,
    })
    if created:
        user.set_password(password)
        user.save()
        print(f"✅ Created {role} user: {username}")
    else:
        print(f"⚠️ {role} user '{username}' already exists")

def run():
    create_user('admin1', 'admin123', 'admin@example.com', 'admin')
    create_user('employee1', 'emp123', 'employee@example.com', 'employee')
    create_user('manager1', 'manager123', 'manager@example.com', 'manager')
    create_user('user1', 'user123', 'user@example.com', 'user')

if __name__ == "__main__":
    run()
