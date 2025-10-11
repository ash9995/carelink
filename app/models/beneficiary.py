from app import db
from datetime import datetime

class Beneficiary(db.Model):
    __tablename__ = 'beneficiaries'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Personal Information
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    
    # Demographic Information
    education_level = db.Column(db.String(50))
    employment_status = db.Column(db.String(50))
    monthly_income = db.Column(db.String(50))
    household_size = db.Column(db.Integer)
    marital_status = db.Column(db.String(30))
    
    # Location Information
    address = db.Column(db.Text)
    city = db.Column(db.String(100))
    district = db.Column(db.String(100))
    
    # System fields
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    survey_responses = db.relationship('SurveyResponse', backref='beneficiary', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'age': self.age,
            'gender': self.gender,
            'phone': self.phone,
            'email': self.email,
            'education_level': self.education_level,
            'employment_status': self.employment_status,
            'monthly_income': self.monthly_income,
            'household_size': self.household_size,
            'marital_status': self.marital_status,
            'address': self.address,
            'city': self.city,
            'district': self.district,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def __repr__(self):
        return f'<Beneficiary {self.first_name} {self.last_name}>'