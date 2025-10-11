#!/usr/bin/env python3
"""
Basic tests for Community Development Center platform
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
import json
from app import create_app, db
from app.models import Beneficiary, SurveyResponse

class BasicTestCase(unittest.TestCase):
    """Basic test cases for the application"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.app = create_app('development')
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
    
    def tearDown(self):
        """Clean up after tests"""
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
    
    def test_home_page(self):
        """Test that home page loads"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Community Development Center', response.data)
    
    def test_survey_page(self):
        """Test that survey page loads"""
        response = self.client.get('/survey')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Community Needs Assessment Survey', response.data)
    
    def test_dashboard_page(self):
        """Test that dashboard page loads"""
        response = self.client.get('/dashboard/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Community Dashboard', response.data)
    
    def test_analytics_page(self):
        """Test that analytics page loads"""
        response = self.client.get('/dashboard/analytics')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Advanced Analytics', response.data)
    
    def test_api_beneficiaries_empty(self):
        """Test API returns empty list when no data"""
        response = self.client.get('/api/beneficiaries')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data, [])
    
    def test_api_summary_stats_empty(self):
        """Test API returns zero stats when no data"""
        response = self.client.get('/api/stats/summary')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['total_beneficiaries'], 0)
        self.assertEqual(data['total_responses'], 0)
    
    def test_create_beneficiary(self):
        """Test creating a beneficiary"""
        with self.app.app_context():
            beneficiary = Beneficiary(
                first_name='John',
                last_name='Doe',
                age=30,
                gender='Male',
                email='john.doe@example.com'
            )
            db.session.add(beneficiary)
            db.session.commit()
            
            # Verify beneficiary was created
            self.assertIsNotNone(beneficiary.id)
            self.assertEqual(beneficiary.first_name, 'John')
    
    def test_survey_submission(self):
        """Test survey form submission"""
        form_data = {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'age': '25',
            'gender': 'Female',
            'email': 'jane.smith@example.com',
            'phone': '555-1234',
            'education_level': 'Bachelor\'s degree',
            'employment_status': 'Employed full-time',
            'monthly_income': '$2,001 - $3,000',
            'household_size': '2',
            'city': 'Springfield',
            'healthcare_services': 'on',
            'education_training': 'on',
            'urgency_level': 'Medium'
        }
        
        response = self.client.post('/submit_survey', data=form_data)
        self.assertEqual(response.status_code, 302)  # Redirect after successful submission
        
        # Verify data was saved
        with self.app.app_context():
            beneficiary = Beneficiary.query.filter_by(email='jane.smith@example.com').first()
            self.assertIsNotNone(beneficiary)
            self.assertEqual(beneficiary.first_name, 'Jane')
            
            survey = SurveyResponse.query.filter_by(beneficiary_id=beneficiary.id).first()
            self.assertIsNotNone(survey)
            self.assertTrue(survey.healthcare_services)
            self.assertTrue(survey.education_training)
    
    def test_api_with_data(self):
        """Test API endpoints with sample data"""
        with self.app.app_context():
            # Create test data
            beneficiary = Beneficiary(
                first_name='Test',
                last_name='User',
                age=35,
                gender='Female',
                email='test@example.com'
            )
            db.session.add(beneficiary)
            db.session.flush()
            
            survey = SurveyResponse(
                beneficiary_id=beneficiary.id,
                healthcare_services=True,
                financial_assistance=True,
                urgency_level='High'
            )
            db.session.add(survey)
            db.session.commit()
        
        # Test API endpoints
        response = self.client.get('/api/beneficiaries')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['first_name'], 'Test')
        
        response = self.client.get('/api/stats/summary')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['total_beneficiaries'], 1)
        self.assertEqual(data['total_responses'], 1)

if __name__ == '__main__':
    unittest.main()