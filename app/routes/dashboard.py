from flask import Blueprint, render_template, jsonify
from app.utils.data_analysis import DataAnalyzer
from app.utils.visualization import VisualizationGenerator

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def dashboard_home():
    """Main dashboard page"""
    return render_template('dashboard.html')

@dashboard_bp.route('/analytics')
def analytics_dashboard():
    """Analytics dashboard page"""
    return render_template('analytics.html')

@dashboard_bp.route('/charts/demographics')
def demographics_charts():
    """Generate demographic charts"""
    try:
        analyzer = DataAnalyzer()
        viz_gen = VisualizationGenerator()
        
        demographics_data = analyzer.analyze_demographics()
        charts = viz_gen.create_demographics_charts(demographics_data)
        
        return jsonify(charts)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/charts/program_needs')
def program_needs_charts():
    """Generate program needs charts"""
    try:
        analyzer = DataAnalyzer()
        viz_gen = VisualizationGenerator()
        
        program_data = analyzer.analyze_program_needs()
        charts = viz_gen.create_program_needs_charts(program_data)
        
        return jsonify(charts)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/charts/priority_analysis')
def priority_analysis_charts():
    """Generate priority analysis charts"""
    try:
        analyzer = DataAnalyzer()
        viz_gen = VisualizationGenerator()
        
        priority_data = analyzer.analyze_priority_matrix()
        charts = viz_gen.create_priority_charts(priority_data)
        
        return jsonify(charts)
    except Exception as e:
        return jsonify({'error': str(e)}), 500