# RideShare Tunisia 🚗

A professional ride-sharing application built with Django, designed specifically for Tunisia with complete localization.

## ✨ Features

### Core Functionality
- **Dual Roles**: Rider and Driver accounts with dedicated dashboards
- **Complete Ride Lifecycle**: Request → Accept → Start → Complete/Cancel
- **Smart Pricing**: Automatic price calculation in Tunisian Dinar (3.50 DT base + 2.00 DT/km)
- **Tunisia-Wide Coverage**: 20+ locations across Tunis and Sousse
- **Real-time Updates**: Live price estimates and ride status
- **Professional UI**: Modern, responsive design with emerald green theme

### User Experience
- ✅ Location autocomplete with all major Tunisian cities
- ✅ Real-time price preview before requesting
- ✅ Form validation with helpful error messages
- ✅ Loading states and animations
- ✅ Professional logo and branding
- ✅ User avatar in navbar
- ✅ Mobile-responsive design

### Technical Features
- Clean MVC architecture
- Secure authentication system
- Role-based access control
- SEO-optimized templates
- Admin panel for complete data management
- Unit tests for core functionality

## 📍 Supported Locations

### Tunis
- Avenue Habib Bourguiba
- La Marsa, Carthage, Sidi Bou Said
- Bardo Museum, Medina de Tunis
- Gammarth, El Menzah, Ennasr
- Centre Urbain Nord, Berges du Lac
- La Goulette, Lac de Tunis
- Aéroport Tunis-Carthage

### Sousse
- Sahloul, Khzema, Riadh
- Hammam Sousse
- Port El Kantaoui
- Medina de Sousse
- Sousse Centre-Ville

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Installation

1. **Navigate to the project folder**
   ```bash
   cd "BoltCloneDjango - Copie"
   ```

2. **Create and activate virtual environment** (if not already done)
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1  # Windows PowerShell
   # or
   .venv\Scripts\activate.bat  # Windows CMD
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

5. **Load sample data** (optional)
   ```bash
   python manage.py loaddata fixtures.json
   ```

6. **Create a superuser** (for admin access)
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the server**
   ```bash
   python manage.py runserver
   ```

8. **Open your browser**
   Navigate to: http://localhost:8000

## 📱 Usage Guide

### For Riders

1. **Sign Up**
   - Go to the home page
   - Click "Sign up"
   - Choose "Rider" as your role
   - Fill in your details

2. **Request a Ride**
   - Click "Request Ride" button
   - Select pickup location from dropdown (or use "Current" button)
   - Select destination from dropdown (or use "Random" button)
   - Review the estimated price
   - Click "Request Ride"

3. **Track Your Ride**
   - View ride status in your dashboard
   - See driver details once accepted
   - Cancel if needed (before driver starts)

### For Drivers

1. **Sign Up**
   - Choose "Driver" as your role
   - You'll need to add a vehicle via admin panel

2. **Accept Rides**
   - View available rides in your dashboard
   - See pickup/dropoff locations and price
   - Click "View & Accept" to accept a ride

3. **Complete Rides**
   - Accept → Start → Complete
   - Update status at each step
   - View your earnings history

## 🎨 Design System

- **Primary Color**: Emerald Green (#2ECC71)
- **Secondary Color**: Tropical Teal (#1ABC9C)
- **Typography**: Poppins (headings), Inter (body)
- **Aesthetic**: Modern, glassmorphism, smooth animations
- **Framework**: Bootstrap 5 + Custom CSS

## 🛠️ Admin Panel

Access at: http://localhost:8000/admin/

Manage:
- **User Profiles**: View and edit user roles, phone numbers
- **Rides**: Monitor all rides, update statuses, view pricing
- **Vehicles**: Add/edit driver vehicles
- **Payments**: Track payment status for completed rides

## 🧪 Testing

Run comprehensive tests:
```bash
python manage.py test
```

Test specific apps:
```bash
python manage.py test rides
python manage.py test accounts
```

## 📂 Project Structure

```
BoltCloneDjango - Copie/
├── accounts/           # User authentication & profiles
├── rides/              # Ride management logic
├── templates/          # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── rides/
│   └── registration/
├── static/
│   ├── css/           # Global styles
│   └── images/        # Logo and assets
├── bolt_clone/        # Project settings
├── db.sqlite3         # Database
├── manage.py
└── requirements.txt
```

## ⚙️ Configuration

Key settings in `bolt_clone/settings.py`:
- **Timezone**: `Africa/Tunis`
- **Currency**: Tunisian Dinar (DT/TND)
- **Base Fare**: 3.50 DT
- **Per KM Rate**: 2.00 DT

## 🐛 Troubleshooting

### Location not working?
- Make sure you select a location from the dropdown list
- The location must exactly match one from the list
- Click outside the input or press Tab to trigger coordinate filling

### Can't log in?
- Use credentials you created during signup
- Default test users may have expired passwords
- Create a new account via signup page

### Server won't start?
- Ensure virtual environment is activated
- Check that all dependencies are installed
- Make sure migrations are applied

## 📝 License

This project is for educational purposes.

## 🙏 Acknowledgments

- Inspired by modern ride-sharing platforms like Bolt and Uber
- Built with Django and Bootstrap
- Designed for Tunisia with local locations and currency
