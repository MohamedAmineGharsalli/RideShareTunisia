from django.contrib.auth.models import User
from accounts.models import UserProfile
from rides.models import Vehicle, Ride, Payment
from decimal import Decimal
from django.utils import timezone

# Create drivers
driver1 = User.objects.create_user('ahmed_driver', 'ahmed@example.com', 'password123')
driver1.first_name = 'Ahmed'
driver1.last_name = 'Ben Salah'
driver1.save()
UserProfile.objects.create(user=driver1, role='driver', phone='+216 98 123 456')

driver2 = User.objects.create_user('fatma_driver', 'fatma@example.com', 'password123')
driver2.first_name = 'Fatma'
driver2.last_name = 'Khaled'
driver2.save()
UserProfile.objects.create(user=driver2, role='driver', phone='+216 97 654 321')

# Create riders
rider1 = User.objects.create_user('youssef_rider', 'youssef@example.com', 'password123')
rider1.first_name = 'Youssef'
rider1.last_name = 'Mansour'
rider1.save()
UserProfile.objects.create(user=rider1, role='rider', phone='+216 55 789 012')

rider2 = User.objects.create_user('amina_rider', 'amina@example.com', 'password123')
rider2.first_name = 'Amina'
rider2.last_name = 'Trabelsi'
rider2.save()
UserProfile.objects.create(user=rider2, role='rider', phone='+216 22 345 678')

# Create vehicles
Vehicle.objects.create(driver=driver1, model='Toyota Corolla 2020', plate='2154 TU 789')
Vehicle.objects.create(driver=driver2, model='Renault Clio 2019', plate='1234 TU 456')

# Create rides
ride1 = Ride.objects.create(
    rider=rider1,
    driver=driver1,
    origin_lat=Decimal('36.806500'),
    origin_lng=Decimal('10.181500'),
    dest_lat=Decimal('36.851500'),
    dest_lng=Decimal('10.231800'),
    origin_address='Avenue Habib Bourguiba, Tunis',
    dest_address='La Marsa, Tunis',
    status='COMPLETED',
    price=Decimal('15.50')
)

ride2 = Ride.objects.create(
    rider=rider2,
    driver=driver2,
    origin_lat=Decimal('35.825400'),
    origin_lng=Decimal('10.596500'),
    dest_lat=Decimal('35.860200'),
    dest_lng=Decimal('10.603400'),
    origin_address='Sahloul, Sousse',
    dest_address='Hammam Sousse, Sousse',
    status='STARTED',
    price=Decimal('8.00')
)

ride3 = Ride.objects.create(
    rider=rider1,
    origin_lat=Decimal('36.818900'),
    origin_lng=Decimal('10.165800'),
    dest_lat=Decimal('36.862000'),
    dest_lng=Decimal('10.195600'),
    origin_address='Bardo Museum, Tunis',
    dest_address='Carthage, Tunis',
    status='REQUESTED',
    price=Decimal('12.00')
)

# Create payments
Payment.objects.create(ride=ride1, amount=Decimal('15.50'), status='PAID')
Payment.objects.create(ride=ride2, amount=Decimal('8.00'), status='PENDING')

print("✅ Sample data created successfully!")
print("Users: 4 (2 drivers, 2 riders)")
print("Vehicles: 2")
print("Rides: 3")
print("Payments: 2")
