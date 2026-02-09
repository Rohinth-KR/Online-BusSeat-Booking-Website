# Online Bus Seat Booking Website

A full-stack Django application for searching buses, booking seats, and managing travel reservations. This project was developed as part of a software testing assignment, featuring automated testing with Selenium.

## 🚀 Features
- **User Authentication**: Secure registration, login, and logout functionality.
- **Bus Search**: Search for available buses by source, destination, and travel date.
- **Seat Selection**: Interactive seat selection grid (A1 to E4) with real-time availability tracking.
- **Booking Management**: Users can view their booking history and cancel upcoming trips.
- **Payment Simulation**: Basic payment status tracking for confirmed bookings.
- **Feedback System**: A rating and comment system for users to share their travel experience.

## 🛠️ Tech Stack
- **Backend**: Django (Python)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Database**: SQLite (Development)
- **Automation Testing**: Selenium WebDriver (Brave/Chrome)

## 📂 Project Structure
```text
travel_booking/
├── bookings/          # Bus search, booking, and feedback logic
├── users/             # Authentication and user profiles
├── busbooking/        # Project configuration and settings
├── selenium_tests/    # Automated functional test scripts
├── manage.py          # Django management utility
└── db.sqlite3         # Local database
```

⚙️ Installation & Setup
Clone the repository:

Bash
git clone <your-repo-url>
cd travel_booking
Install Dependencies: Ensure you have Python and Django installed.

Bash
pip install django selenium
Database Setup:

Bash
python manage.py makemigrations
python manage.py migrate
Run the Server:

Bash
python manage.py runserver
Access the app at http://127.0.0.1:8000/.

🧪 Running Automated Tests
The project includes Selenium scripts to test core workflows. Before running, ensure your CHROMEDRIVER_PATH in the scripts matches your local environment.

Register Test: python selenium_tests/01_register.py

Login Test: python selenium_tests/02_login.py

Booking Test: python selenium_tests/04_book_seat.py
