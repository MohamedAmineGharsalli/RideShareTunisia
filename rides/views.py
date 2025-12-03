from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Ride
from .forms import RideRequestForm
from django.contrib import messages

def home(request):
    if request.user.is_authenticated:
        # Ensure profile exists
        try:
            role = request.user.profile.role
        except:
            # Create profile if it doesn't exist
            from accounts.models import UserProfile
            UserProfile.objects.create(user=request.user, role='rider')
            role = 'rider'
            
        if role == 'driver':
            return redirect('driver_dashboard')
        else:
            return redirect('rider_dashboard')
    return render(request, 'home.html')

@login_required
def rider_dashboard(request):
    rides = Ride.objects.filter(rider=request.user).order_by('-requested_at')
    return render(request, 'rides/rider_dashboard.html', {'rides': rides})

@login_required
def driver_dashboard(request):
    # Available rides: REQUESTED and no driver
    available_rides = Ride.objects.filter(status='REQUESTED', driver__isnull=True).order_by('-requested_at')
    # My rides: where I am the driver
    my_rides = Ride.objects.filter(driver=request.user).exclude(status='COMPLETED').exclude(status='CANCELLED').order_by('-accepted_at')
    # Completed history
    history = Ride.objects.filter(driver=request.user, status='COMPLETED').order_by('-completed_at')
    
    return render(request, 'rides/driver_dashboard.html', {
        'available_rides': available_rides,
        'my_rides': my_rides,
        'history': history
    })

@login_required
def ride_request(request):
    if request.method == 'POST':
        form = RideRequestForm(request.POST)
        if form.is_valid():
            ride = form.save(commit=False)
            ride.rider = request.user
            ride.save()
            messages.success(request, "Ride requested successfully!")
            return redirect('rider_dashboard')
    else:
        form = RideRequestForm()
    return render(request, 'rides/ride_request.html', {'form': form})

@login_required
def ride_detail(request, ride_id):
    ride = get_object_or_404(Ride, pk=ride_id)
    return render(request, 'rides/ride_detail.html', {'ride': ride})

@login_required
def ride_action(request, ride_id, action):
    ride = get_object_or_404(Ride, pk=ride_id)
    user = request.user
    
    if action == 'accept' and hasattr(user, 'profile') and user.profile.role == 'driver' and ride.status == 'REQUESTED':
        ride.driver = user
        ride.status = 'ACCEPTED'
        ride.accepted_at = timezone.now()
        ride.save()
        messages.success(request, "Ride accepted!")
        
    elif action == 'start' and user == ride.driver and ride.status == 'ACCEPTED':
        ride.status = 'STARTED'
        ride.started_at = timezone.now()
        ride.save()
        messages.success(request, "Ride started!")
        
    elif action == 'complete' and user == ride.driver and ride.status == 'STARTED':
        ride.status = 'COMPLETED'
        ride.completed_at = timezone.now()
        ride.save()
        messages.success(request, "Ride completed!")
        
    elif action == 'cancel' and user == ride.rider and ride.status in ['REQUESTED', 'ACCEPTED']:
        ride.status = 'CANCELLED'
        ride.save()
        messages.success(request, "Ride cancelled.")
    else:
        messages.error(request, "Invalid action or permission denied.")
        
    return redirect('ride_detail', ride_id=ride_id)



