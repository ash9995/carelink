from app import db
from datetime import datetime

class SurveyResponse(db.Model):
    __tablename__ = 'survey_responses'
    
    id = db.Column(db.Integer, primary_key=True)
    beneficiary_id = db.Column(db.Integer, db.ForeignKey('beneficiaries.id'), nullable=False)
    
    # Program Needs (Multiple choice - stored as JSON or separate table)
    healthcare_services = db.Column(db.Boolean, default=False)
    education_training = db.Column(db.Boolean, default=False)
    job_placement = db.Column(db.Boolean, default=False)
    financial_assistance = db.Column(db.Boolean, default=False)
    housing_support = db.Column(db.Boolean, default=False)
    childcare_services = db.Column(db.Boolean, default=False)
    elderly_care = db.Column(db.Boolean, default=False)
    mental_health_support = db.Column(db.Boolean, default=False)
    legal_assistance = db.Column(db.Boolean, default=False)
    food_assistance = db.Column(db.Boolean, default=False)
    
    # Priority ranking (1-5 scale)
    healthcare_priority = db.Column(db.Integer)
    education_priority = db.Column(db.Integer)
    job_priority = db.Column(db.Integer)
    financial_priority = db.Column(db.Integer)
    housing_priority = db.Column(db.Integer)
    
    # Additional needs and comments
    other_needs = db.Column(db.Text)
    urgency_level = db.Column(db.String(20))  # Low, Medium, High, Critical
    preferred_contact_method = db.Column(db.String(50))
    
    # Accessibility needs
    mobility_assistance = db.Column(db.Boolean, default=False)
    language_support = db.Column(db.String(50))
    
    # System fields
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'beneficiary_id': self.beneficiary_id,
            'healthcare_services': self.healthcare_services,
            'education_training': self.education_training,
            'job_placement': self.job_placement,
            'financial_assistance': self.financial_assistance,
            'housing_support': self.housing_support,
            'childcare_services': self.childcare_services,
            'elderly_care': self.elderly_care,
            'mental_health_support': self.mental_health_support,
            'legal_assistance': self.legal_assistance,
            'food_assistance': self.food_assistance,
            'healthcare_priority': self.healthcare_priority,
            'education_priority': self.education_priority,
            'job_priority': self.job_priority,
            'financial_priority': self.financial_priority,
            'housing_priority': self.housing_priority,
            'other_needs': self.other_needs,
            'urgency_level': self.urgency_level,
            'preferred_contact_method': self.preferred_contact_method,
            'mobility_assistance': self.mobility_assistance,
            'language_support': self.language_support,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def get_selected_services(self):
        """Returns a list of selected services"""
        services = []
        service_fields = [
            ('healthcare_services', 'Healthcare Services'),
            ('education_training', 'Education & Training'),
            ('job_placement', 'Job Placement'),
            ('financial_assistance', 'Financial Assistance'),
            ('housing_support', 'Housing Support'),
            ('childcare_services', 'Childcare Services'),
            ('elderly_care', 'Elderly Care'),
            ('mental_health_support', 'Mental Health Support'),
            ('legal_assistance', 'Legal Assistance'),
            ('food_assistance', 'Food Assistance')
        ]
        
        for field, label in service_fields:
            if getattr(self, field):
                services.append(label)
        
        return services
    
    def __repr__(self):
        return f'<SurveyResponse {self.id} for Beneficiary {self.beneficiary_id}>'