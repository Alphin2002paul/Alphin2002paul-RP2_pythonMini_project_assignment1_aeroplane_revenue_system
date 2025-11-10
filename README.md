# Aeroplane Revenue System

A web application built with Flask that calculates airline revenue based on passenger counts, flight distance, and aircraft type. The system applies various surcharges, discounts, and bonuses according to specific business rules.

## Features

- **User-friendly Interface**: Clean and modern web interface with responsive design
- **Revenue Calculation**: Calculates base revenue for Economy, Business, and First Class passengers
- **Smart Adjustments**: Automatically applies surcharges, discounts, and bonuses based on flight conditions
- **Input Validation**: Ensures all inputs are valid positive integers
- **Detailed Breakdown**: Shows comprehensive revenue breakdown with all adjustments

## Revenue Calculation Rules

### Base Rates (per kilometer per passenger)
- **Economy Class**: ₹100/km
- **Business Class**: ₹200/km
- **First Class**: ₹300/km

### Adjustments
1. **+10% Surcharge**: Applied when total passengers > 300
2. **-5% Discount**: Applied when flight distance > 5000 km
3. **+₹100,000 Bonus**: Applied when aircraft is A380 AND total passengers > 250

## Project Structure

```
Aeroplane_Revenue_System/
│
├── app.py                 # Flask application with routes and calculation logic
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
│
├── templates/            # HTML templates
│   ├── index.html       # Home page with input form
│   └── result.html      # Results page with revenue breakdown
│
└── static/              # Static files
    └── style.css        # Stylesheet for the application
```

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Steps

1. **Clone or download the project**
   ```bash
   cd Aeroplane_Revenue_System
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   - Open your web browser and navigate to: `http://127.0.0.1:5000` or `http://localhost:5000`

## Usage

1. **Enter Flight Details**:
   - Enter the number of passengers for each class (Economy, Business, First Class)
   - Enter the flight distance in kilometers
   - Select the aircraft type (A320, B737, or A380)

2. **Calculate Revenue**:
   - Click the "Calculate Revenue" button
   - The system will validate inputs and calculate the revenue

3. **View Results**:
   - See the detailed breakdown of revenue by class
   - View all adjustments applied (surcharges, discounts, bonuses)
   - See the final total revenue

## Code Structure

### `app.py`
- **Routes**:
  - `/`: Home page with input form
  - `/calculate`: Processes form data and calculates revenue
- **Functions**:
  - `validate_input()`: Validates user inputs
  - `calculate_base_revenue()`: Calculates base revenue for each class
  - `calculate_final_revenue()`: Applies adjustments to base revenue

### Templates
- **`index.html`**: Contains the input form with validation
- **`result.html`**: Displays the revenue calculation results with detailed breakdown

### Styling
- **`style.css`**: Modern, responsive CSS with gradient backgrounds and clean design

## Technical Details

- **Framework**: Flask 3.0.0
- **Templating**: Jinja2 (included with Flask)
- **Frontend**: HTML5, CSS3
- **Validation**: Server-side input validation
- **Responsive Design**: Mobile-friendly layout

## Example Calculation

**Input:**
- Economy: 200 passengers
- Business: 50 passengers
- First Class: 20 passengers
- Distance: 6000 km
- Aircraft: A380

**Calculation:**
1. Base Revenue:
   - Economy: 200 × 6000 × ₹100 = ₹120,000,000
   - Business: 50 × 6000 × ₹200 = ₹60,000,000
   - First Class: 20 × 6000 × ₹300 = ₹36,000,000
   - **Total Base**: ₹216,000,000

2. Adjustments:
   - +10% Surcharge (270 passengers > 300): No
   - -5% Discount (6000 km > 5000 km): -₹10,800,000
   - +₹100,000 Bonus (A380 with 270 passengers > 250): +₹100,000

3. **Final Revenue**: ₹216,000,000 - ₹10,800,000 + ₹100,000 = ₹205,300,000

## Error Handling

The application includes input validation that:
- Ensures all inputs are valid integers
- Validates that passenger counts are non-negative
- Validates that distance is positive
- Displays user-friendly error messages

## Browser Compatibility

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Future Enhancements

Potential improvements:
- Database integration for storing flight records
- Export functionality (PDF/CSV)
- Historical data analysis
- Multiple currency support
- Admin dashboard

## License

This project is created for educational purposes as part of a Web Development module.

## Author

Created as part of Web Development module assignment.

---

**Note**: This is an individual assignment. Ensure originality and proper documentation.



