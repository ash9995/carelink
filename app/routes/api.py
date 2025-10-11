from flask import Blueprint, jsonify, request
from app import db
from app.models import Beneficiary, SurveyResponse
from app.utils.data_analysis import DataAnalyzer

api_bp = Blueprint('api', __name__)

@api_bp.route('/beneficiaries', methods=['GET'])
def get_beneficiaries():
    """Get all beneficiaries with optional filtering"""
    try:
        query = Beneficiary.query
        
        # Apply filters if provided
        if request.args.get('gender'):
            query = query.filter(Beneficiary.gender == request.args.get('gender'))
        if request.args.get('age_min'):
            query = query.filter(Beneficiary.age >= int(request.args.get('age_min')))
        if request.args.get('age_max'):
            query = query.filter(Beneficiary.age <= int(request.args.get('age_max')))
        if request.args.get('city'):
            query = query.filter(Beneficiary.city.ilike(f"%{request.args.get('city')}%"))
        
        beneficiaries = query.all()
        return jsonify([b.to_dict() for b in beneficiaries])
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/beneficiaries/<int:beneficiary_id>', methods=['GET'])
def get_beneficiary(beneficiary_id):
    """Get a specific beneficiary"""
    try:
        beneficiary = Beneficiary.query.get_or_404(beneficiary_id)
        return jsonify(beneficiary.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/survey_responses', methods=['GET'])
def get_survey_responses():
    """Get all survey responses"""
    try:
        responses = SurveyResponse.query.all()
        return jsonify([r.to_dict() for r in responses])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/analytics/demographics', methods=['GET'])
def get_demographics_analysis():
    """Get demographic analysis"""
    try:
        analyzer = DataAnalyzer()
        analysis = analyzer.analyze_demographics()
        return jsonify(analysis)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/analytics/program_needs', methods=['GET'])
def get_program_needs_analysis():
    """Get program needs analysis"""
    try:
        analyzer = DataAnalyzer()
        analysis = analyzer.analyze_program_needs()
        return jsonify(analysis)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/analytics/priority_matrix', methods=['GET'])
def get_priority_matrix():
    """Get priority matrix analysis"""
    try:
        analyzer = DataAnalyzer()
        analysis = analyzer.analyze_priority_matrix()
        return jsonify(analysis)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/analytics/trends', methods=['GET'])
def get_trends_analysis():
    """Get trends analysis over time"""
    try:
        analyzer = DataAnalyzer()
        analysis = analyzer.analyze_trends()
        return jsonify(analysis)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api_bp.route('/stats/summary', methods=['GET'])
def get_summary_stats():
    """Get summary statistics"""
    try:
        total_beneficiaries = Beneficiary.query.count()
        total_responses = SurveyResponse.query.count()
        
        # Age distribution (only if there are beneficiaries)
        age_groups = []
        if total_beneficiaries > 0:
            try:
                age_groups_query = db.session.query(
                    db.case([
                        (Beneficiary.age < 18, '0-17'),
                        (Beneficiary.age < 30, '18-29'),
                        (Beneficiary.age < 50, '30-49'),
                        (Beneficiary.age < 65, '50-64'),
                    ], else_='65+').label('age_group'),
                    db.func.count(Beneficiary.id).label('count')
                ).group_by('age_group').all()
                age_groups = [{'age_group': ag[0], 'count': ag[1]} for ag in age_groups_query]
            except Exception:
                age_groups = []
        
        # Gender distribution (only if there are beneficiaries)
        gender_dist = []
        if total_beneficiaries > 0:
            try:
                gender_dist_query = db.session.query(
                    Beneficiary.gender,
                    db.func.count(Beneficiary.id).label('count')
                ).filter(Beneficiary.gender.isnot(None)).group_by(Beneficiary.gender).all()
                gender_dist = [{'gender': g[0], 'count': g[1]} for g in gender_dist_query]
            except Exception:
                gender_dist = []
        
        return jsonify({
            'total_beneficiaries': total_beneficiaries,
            'total_responses': total_responses,
            'age_distribution': age_groups,
            'gender_distribution': gender_dist
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500