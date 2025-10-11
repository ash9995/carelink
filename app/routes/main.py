from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Beneficiary, SurveyResponse

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Home page with survey form"""
    return render_template('index.html')

@main_bp.route('/survey')
def survey():
    """Survey form page"""
    return render_template('survey.html')

@main_bp.route('/submit_survey', methods=['POST'])
def submit_survey():
    """Handle survey form submission"""
    try:
        # Create beneficiary record
        beneficiary = Beneficiary(
            first_name=request.form.get('first_name'),
            last_name=request.form.get('last_name'),
            age=int(request.form.get('age')),
            gender=request.form.get('gender'),
            phone=request.form.get('phone'),
            email=request.form.get('email'),
            education_level=request.form.get('education_level'),
            employment_status=request.form.get('employment_status'),
            monthly_income=request.form.get('monthly_income'),
            household_size=int(request.form.get('household_size', 1)),
            marital_status=request.form.get('marital_status'),
            address=request.form.get('address'),
            city=request.form.get('city'),
            district=request.form.get('district')
        )
        
        db.session.add(beneficiary)
        db.session.flush()  # Get the beneficiary ID
        
        # Create survey response record
        survey_response = SurveyResponse(
            beneficiary_id=beneficiary.id,
            healthcare_services=bool(request.form.get('healthcare_services')),
            education_training=bool(request.form.get('education_training')),
            job_placement=bool(request.form.get('job_placement')),
            financial_assistance=bool(request.form.get('financial_assistance')),
            housing_support=bool(request.form.get('housing_support')),
            childcare_services=bool(request.form.get('childcare_services')),
            elderly_care=bool(request.form.get('elderly_care')),
            mental_health_support=bool(request.form.get('mental_health_support')),
            legal_assistance=bool(request.form.get('legal_assistance')),
            food_assistance=bool(request.form.get('food_assistance')),
            healthcare_priority=request.form.get('healthcare_priority') or None,
            education_priority=request.form.get('education_priority') or None,
            job_priority=request.form.get('job_priority') or None,
            financial_priority=request.form.get('financial_priority') or None,
            housing_priority=request.form.get('housing_priority') or None,
            other_needs=request.form.get('other_needs'),
            urgency_level=request.form.get('urgency_level'),
            preferred_contact_method=request.form.get('preferred_contact_method'),
            mobility_assistance=bool(request.form.get('mobility_assistance')),
            language_support=request.form.get('language_support')
        )
        
        db.session.add(survey_response)
        db.session.commit()
        
        flash('Survey submitted successfully! Thank you for your participation.', 'success')
        return redirect(url_for('main.thank_you'))
        
    except Exception as e:
        db.session.rollback()
        flash(f'Error submitting survey: {str(e)}', 'error')
        return redirect(url_for('main.survey'))

@main_bp.route('/thank_you')
def thank_you():
    """Thank you page after survey submission"""
    return render_template('thank_you.html')