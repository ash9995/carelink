#!/usr/bin/env python3
"""
Sample data generator for Community Development Center platform

This script generates realistic sample data for testing and demonstration purposes.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import random
from datetime import datetime, timedelta
from app import create_app, db
from app.models import Beneficiary, SurveyResponse

def generate_sample_data(num_beneficiaries=50):
    """Generate sample beneficiary and survey data"""
    
    # Sample data pools
    first_names = [
        'John', 'Jane', 'Michael', 'Sarah', 'David', 'Emily', 'Robert', 'Lisa',
        'James', 'Maria', 'William', 'Jennifer', 'Richard', 'Patricia', 'Charles',
        'Linda', 'Joseph', 'Elizabeth', 'Thomas', 'Barbara', 'Christopher', 'Susan',
        'Daniel', 'Jessica', 'Matthew', 'Karen', 'Anthony', 'Nancy', 'Mark', 'Betty'
    ]
    
    last_names = [
        'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller',
        'Davis', 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez',
        'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin',
        'Lee', 'Perez', 'Thompson', 'White', 'Harris', 'Sanchez', 'Clark',
        'Ramirez', 'Lewis', 'Robinson'
    ]
    
    cities = [
        'Springfield', 'Riverside', 'Franklin', 'Georgetown', 'Clinton',
        'Madison', 'Washington', 'Arlington', 'Centerville', 'Lebanon',
        'Kingston', 'Fairview', 'Salem', 'Oxford', 'Greenville'
    ]
    
    districts = [
        'North District', 'South District', 'East District', 'West District',
        'Central District', 'Metropolitan District', 'Suburban District',
        'Rural District', 'Coastal District', 'Mountain District'
    ]
    
    education_levels = [
        'No formal education', 'Primary school', 'Secondary school',
        'High school diploma', 'Vocational training', 'Some college',
        'Bachelor\'s degree', 'Master\'s degree', 'Doctoral degree'
    ]
    
    employment_statuses = [
        'Employed full-time', 'Employed part-time', 'Self-employed',
        'Unemployed', 'Student', 'Retired', 'Unable to work'
    ]
    
    income_ranges = [
        'Less than $500', '$500 - $1,000', '$1,001 - $2,000',
        '$2,001 - $3,000', '$3,001 - $5,000', 'More than $5,000'
    ]
    
    marital_statuses = ['Single', 'Married', 'Divorced', 'Widowed', 'Separated']
    
    urgency_levels = ['Low', 'Medium', 'High', 'Critical']
    
    contact_methods = ['Phone', 'Email', 'Text message', 'Mail', 'In person']
    
    languages = ['English', 'Spanish', 'French', 'Portuguese', 'Mandarin', 'Arabic']
    
    beneficiaries_created = []
    
    print(f"Generating {num_beneficiaries} sample beneficiaries...")
    
    for i in range(num_beneficiaries):
        # Create beneficiary
        beneficiary = Beneficiary(
            first_name=random.choice(first_names),
            last_name=random.choice(last_names),
            age=random.randint(18, 85),
            gender=random.choice(['Male', 'Female', 'Non-binary']),
            phone=f"+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}",
            email=f"{random.choice(first_names).lower()}.{random.choice(last_names).lower()}@email.com",
            education_level=random.choice(education_levels),
            employment_status=random.choice(employment_statuses),
            monthly_income=random.choice(income_ranges),
            household_size=random.randint(1, 8),
            marital_status=random.choice(marital_statuses),
            address=f"{random.randint(100, 9999)} {random.choice(['Main', 'Oak', 'Pine', 'Elm', 'Cedar'])} {random.choice(['St', 'Ave', 'Rd', 'Blvd'])}",
            city=random.choice(cities),
            district=random.choice(districts)
        )
        
        db.session.add(beneficiary)
        db.session.flush()  # Get the ID
        
        # Create survey response
        survey_response = SurveyResponse(
            beneficiary_id=beneficiary.id,
            
            # Randomly select services (some correlation based on demographics)
            healthcare_services=random.choice([True, False]),
            education_training=random.choice([True, False]),
            job_placement=random.choice([True, False]),
            financial_assistance=random.choice([True, False]),
            housing_support=random.choice([True, False]),
            childcare_services=random.choice([True, False]) if beneficiary.age < 50 else False,
            elderly_care=random.choice([True, False]) if beneficiary.age > 40 else False,
            mental_health_support=random.choice([True, False]),
            legal_assistance=random.choice([True, False]),
            food_assistance=random.choice([True, False]),
            
            # Priority ratings (1-5)
            healthcare_priority=random.randint(1, 5) if random.choice([True, False]) else None,
            education_priority=random.randint(1, 5) if random.choice([True, False]) else None,
            job_priority=random.randint(1, 5) if random.choice([True, False]) else None,
            financial_priority=random.randint(1, 5) if random.choice([True, False]) else None,
            housing_priority=random.randint(1, 5) if random.choice([True, False]) else None,
            
            # Additional information
            other_needs=random.choice([
                "Need transportation assistance",
                "Require childcare during training",
                "Looking for part-time opportunities",
                "Need help with documentation",
                "Seeking community support groups",
                ""
            ]),
            urgency_level=random.choice(urgency_levels),
            preferred_contact_method=random.choice(contact_methods),
            mobility_assistance=random.choice([True, False]),
            language_support=random.choice(languages) if random.choice([True, False]) else None
        )
        
        db.session.add(survey_response)
        beneficiaries_created.append(beneficiary)
        
        if (i + 1) % 10 == 0:
            print(f"Created {i + 1} beneficiaries...")
    
    try:
        db.session.commit()
        print(f"Successfully created {len(beneficiaries_created)} beneficiaries with survey responses!")
        return beneficiaries_created
    except Exception as e:
        db.session.rollback()
        print(f"Error creating sample data: {e}")
        return []

def clear_existing_data():
    """Clear all existing data from the database"""
    try:
        # Delete in correct order due to foreign key constraints
        SurveyResponse.query.delete()
        Beneficiary.query.delete()
        db.session.commit()
        print("Existing data cleared successfully!")
    except Exception as e:
        db.session.rollback()
        print(f"Error clearing data: {e}")

def main():
    """Main function to generate sample data"""
    app = create_app('development')
    
    with app.app_context():
        print("Community Development Center - Sample Data Generator")
        print("=" * 60)
        
        # Ask user if they want to clear existing data
        response = input("Do you want to clear existing data? (y/N): ").lower()
        if response == 'y' or response == 'yes':
            clear_existing_data()
        
        # Ask for number of beneficiaries
        try:
            num_beneficiaries = int(input("How many sample beneficiaries to create? (default: 50): ") or 50)
        except ValueError:
            num_beneficiaries = 50
        
        # Generate sample data
        beneficiaries = generate_sample_data(num_beneficiaries)
        
        if beneficiaries:
            print("\nSample data generation completed!")
            print(f"Created {len(beneficiaries)} beneficiaries")
            print("\nYou can now:")
            print("1. Run the application: python app.py")
            print("2. Visit the survey form: http://localhost:5000/survey")
            print("3. View the dashboard: http://localhost:5000/dashboard")
            print("4. Explore analytics: http://localhost:5000/dashboard/analytics")
        else:
            print("Sample data generation failed!")

if __name__ == '__main__':
    main()