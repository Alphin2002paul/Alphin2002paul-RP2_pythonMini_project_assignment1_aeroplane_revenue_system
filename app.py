"""
Aeroplane Revenue System
Flask web application to calculate airline revenue based on passenger counts,
flight distance, and aircraft type with various surcharges and discounts.
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import re

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Required for flash messages

# Base revenue rates per kilometer per passenger (in ₹)
BASE_RATES = {
    'economy': 100,
    'business': 200,
    'first_class': 300
}


def validate_input(economy, business, first_class, distance):
    """
    Validate user inputs to ensure they are positive integers.
    
    Args:
        economy: Economy class passenger count
        business: Business class passenger count
        first_class: First class passenger count
        distance: Flight distance in kilometers
    
    Returns:
        tuple: (is_valid, error_message)
    """
    try:
        economy = int(economy)
        business = int(business)
        first_class = int(first_class)
        distance = int(distance)
        
        if economy < 0 or business < 0 or first_class < 0 or distance <= 0:
            return False, "All passenger counts must be non-negative and distance must be positive."
        
        return True, None
    except ValueError:
        return False, "All inputs must be valid integers."


def calculate_base_revenue(economy, business, first_class, distance):
    """
    Calculate base revenue for each class.
    
    Args:
        economy: Economy class passenger count
        business: Business class passenger count
        first_class: First class passenger count
        distance: Flight distance in kilometers
    
    Returns:
        dict: Dictionary containing revenue breakdown for each class
    """
    economy_revenue = economy * distance * BASE_RATES['economy']
    business_revenue = business * distance * BASE_RATES['business']
    first_class_revenue = first_class * distance * BASE_RATES['first_class']
    
    return {
        'economy': economy_revenue,
        'business': business_revenue,
        'first_class': first_class_revenue,
        'total': economy_revenue + business_revenue + first_class_revenue
    }


def calculate_final_revenue(base_revenue, total_passengers, distance, aircraft_type):
    """
    Apply surcharges, discounts, and bonuses to base revenue.
    
    Args:
        base_revenue: Total base revenue
        total_passengers: Total number of passengers
        distance: Flight distance in kilometers
        aircraft_type: Type of aircraft (A320, B737, A380)
    
    Returns:
        dict: Dictionary containing final revenue breakdown with adjustments
    """
    adjustments = []
    final_revenue = base_revenue
    
    # Apply +10% surcharge if total passengers > 300
    if total_passengers > 300:
        surcharge = base_revenue * 0.10
        final_revenue += surcharge
        adjustments.append({
            'type': 'Surcharge',
            'description': 'Total passengers > 300',
            'amount': surcharge,
            'percentage': '+10%'
        })
    
    # Apply -5% discount if distance > 5000 km
    if distance > 5000:
        discount = base_revenue * 0.05
        final_revenue -= discount
        adjustments.append({
            'type': 'Discount',
            'description': 'Distance > 5000 km',
            'amount': -discount,
            'percentage': '-5%'
        })
    
    # Apply +₹100,000 bonus if aircraft is A380 AND total passengers > 250
    if aircraft_type == 'A380' and total_passengers > 250:
        bonus = 100000
        final_revenue += bonus
        adjustments.append({
            'type': 'Bonus',
            'description': 'A380 with > 250 passengers',
            'amount': bonus,
            'percentage': 'Fixed ₹100,000'
        })
    
    return {
        'base_revenue': base_revenue,
        'adjustments': adjustments,
        'final_revenue': final_revenue
    }


@app.route('/')
def index():
    """Render the home page with the input form."""
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    """Process form submission and calculate revenue."""
    # Get form data
    economy = request.form.get('economy', '0')
    business = request.form.get('business', '0')
    first_class = request.form.get('first_class', '0')
    distance = request.form.get('distance', '0')
    aircraft_type = request.form.get('aircraft_type', '')
    
    # Validate input
    is_valid, error_message = validate_input(economy, business, first_class, distance)
    
    if not is_valid:
        flash(error_message, 'error')
        return redirect(url_for('index'))
    
    # Convert to integers
    economy = int(economy)
    business = int(business)
    first_class = int(first_class)
    distance = int(distance)
    total_passengers = economy + business + first_class
    
    # Calculate base revenue
    base_revenue_data = calculate_base_revenue(economy, business, first_class, distance)
    
    # Calculate final revenue with adjustments
    final_revenue_data = calculate_final_revenue(
        base_revenue_data['total'],
        total_passengers,
        distance,
        aircraft_type
    )
    
    # Prepare data for result page
    result_data = {
        'economy': {
            'passengers': economy,
            'revenue': base_revenue_data['economy']
        },
        'business': {
            'passengers': business,
            'revenue': base_revenue_data['business']
        },
        'first_class': {
            'passengers': first_class,
            'revenue': base_revenue_data['first_class']
        },
        'distance': distance,
        'aircraft_type': aircraft_type,
        'total_passengers': total_passengers,
        'base_revenue': base_revenue_data['total'],
        'adjustments': final_revenue_data['adjustments'],
        'final_revenue': final_revenue_data['final_revenue']
    }
    
    return render_template('result.html', data=result_data)


if __name__ == '__main__':
    app.run(debug=True)

