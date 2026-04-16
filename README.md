# Electric Ox - EV Charging Network

Electric Ox is a comprehensive EV charging station management and booking platform. It connects EV owners (charging station providers) with EV users who need to charge their vehicles.

## 🚀 Features

### For Users
- **Search Stations**: Find charging stations based on location.
- **Booking**: Book a time slot for your vehicle.
- **Payments**: Integrated payment tracking for bookings.
- **Feedback**: Provide and manage feedback for charging stations.

### For Owners
- **Station Management**: Add and update your charging stations.
- **Booking Tracking**: View and manage bookings and payments from users.
- **Feedback Management**: View user feedback for your stations.

### For Admin
- **User Management**: Approve/Reject owner applications and manage user accounts.
- **Blocking**: Ability to block/unblock users or owners.
- **Overview**: Full control over the platform's data.

## 🛠️ Technology Stack
- **Backend**: Django (Python)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap
- **Database**: SQLite (default)

## 🔧 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/VishnuSuresh0204/Electric-OX.git
   cd Electric-OX
   ```

2. **Set up virtual environment**:
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Start the server**:
   ```bash
   python manage.py run dev
   ```

## 📝 License
This project is for educational purposes as part of the Electric Ox charging network development.
