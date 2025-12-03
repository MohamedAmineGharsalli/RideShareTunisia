from django.test import TestCase
from django.contrib.auth.models import User
from .models import Ride, Vehicle
from .utils import calculate_price

class RideModelTest(TestCase):
    def setUp(self):
        self.rider = User.objects.create_user(username='rider', password='password')
        self.rider.profile.role = 'rider'
        self.rider.profile.save()
        
        self.driver = User.objects.create_user(username='driver', password='password')
        self.driver.profile.role = 'driver'
        self.driver.profile.save()
        
        self.vehicle = Vehicle.objects.create(driver=self.driver, model='Test Car', plate='TEST-123')

    def test_ride_creation(self):
        ride = Ride.objects.create(
            rider=self.rider,
            origin_lat=48.8566, origin_lng=2.3522,
            dest_lat=48.8606, dest_lng=2.3376,
            origin_address="Origin", dest_address="Dest"
        )
        self.assertEqual(ride.status, 'REQUESTED')
        self.assertIsNotNone(ride.price)

    def test_ride_acceptance(self):
        ride = Ride.objects.create(
            rider=self.rider,
            origin_lat=48.8566, origin_lng=2.3522,
            dest_lat=48.8606, dest_lng=2.3376,
            origin_address="Origin", dest_address="Dest"
        )
        ride.driver = self.driver
        ride.status = 'ACCEPTED'
        ride.save()
        self.assertEqual(ride.driver, self.driver)
        self.assertEqual(ride.status, 'ACCEPTED')

    def test_price_calculation(self):
        # 1 degree lat diff is approx 111km
        # Distance = 111 km
        # Price = 2.50 + 111 * 1.50 = 2.50 + 166.5 = 169.00
        price = calculate_price(111)
        self.assertEqual(float(price), 169.00)
