import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.decomposition import PCA
from collections import Counter
from app import db
from app.models import Beneficiary, SurveyResponse

class DataAnalyzer:
    """Class for analyzing community beneficiary data and program needs"""
    
    def __init__(self):
        self.beneficiaries_df = None
        self.responses_df = None
        self.merged_df = None
        self._load_data()
    
    def _load_data(self):
        """Load data from database into pandas DataFrames"""
        try:
            # Load beneficiaries data
            beneficiaries = Beneficiary.query.all()
            if beneficiaries:
                self.beneficiaries_df = pd.DataFrame([b.to_dict() for b in beneficiaries])
            else:
                self.beneficiaries_df = pd.DataFrame()
            
            # Load survey responses data
            responses = SurveyResponse.query.all()
            if responses:
                self.responses_df = pd.DataFrame([r.to_dict() for r in responses])
            else:
                self.responses_df = pd.DataFrame()
            
            # Merge data if both DataFrames exist and are not empty
            if not self.beneficiaries_df.empty and not self.responses_df.empty:
                self.merged_df = pd.merge(
                    self.beneficiaries_df, 
                    self.responses_df, 
                    left_on='id', 
                    right_on='beneficiary_id', 
                    how='inner'
                )
            else:
                self.merged_df = pd.DataFrame()
                
        except Exception as e:
            print(f"Error loading data: {e}")
            self.beneficiaries_df = pd.DataFrame()
            self.responses_df = pd.DataFrame()
            self.merged_df = pd.DataFrame()
    
    def analyze_demographics(self):
        """Analyze demographic patterns in the beneficiary data"""
        if self.beneficiaries_df.empty:
            return {
                'age_distribution': {},
                'gender_distribution': {},
                'education_distribution': {},
                'employment_distribution': {},
                'income_distribution': {},
                'city_distribution': {},
                'household_stats': {'mean': 0, 'median': 0, 'distribution': {}}
            }
        
        try:
            analysis = {}
            
            # Age distribution
            if 'age' in self.beneficiaries_df.columns:
                age_bins = [0, 18, 30, 50, 65, 100]
                age_labels = ['0-17', '18-29', '30-49', '50-64', '65+']
                self.beneficiaries_df['age_group'] = pd.cut(
                    self.beneficiaries_df['age'], 
                    bins=age_bins, 
                    labels=age_labels, 
                    right=False
                )
                analysis['age_distribution'] = self.beneficiaries_df['age_group'].value_counts().to_dict()
            
            # Gender distribution
            if 'gender' in self.beneficiaries_df.columns:
                analysis['gender_distribution'] = self.beneficiaries_df['gender'].value_counts().to_dict()
            
            # Education level distribution
            if 'education_level' in self.beneficiaries_df.columns:
                analysis['education_distribution'] = self.beneficiaries_df['education_level'].value_counts().to_dict()
            
            # Employment status distribution
            if 'employment_status' in self.beneficiaries_df.columns:
                analysis['employment_distribution'] = self.beneficiaries_df['employment_status'].value_counts().to_dict()
            
            # Income distribution
            if 'monthly_income' in self.beneficiaries_df.columns:
                analysis['income_distribution'] = self.beneficiaries_df['monthly_income'].value_counts().to_dict()
            
            # Geographic distribution
            if 'city' in self.beneficiaries_df.columns:
                analysis['city_distribution'] = self.beneficiaries_df['city'].value_counts().head(10).to_dict()
            
            # Household size statistics
            if 'household_size' in self.beneficiaries_df.columns:
                analysis['household_stats'] = {
                    'mean': float(self.beneficiaries_df['household_size'].mean()),
                    'median': float(self.beneficiaries_df['household_size'].median()),
                    'distribution': self.beneficiaries_df['household_size'].value_counts().to_dict()
                }
            
            return analysis
            
        except Exception as e:
            return {'error': f'Error in demographic analysis: {str(e)}'}
    
    def analyze_program_needs(self):
        """Analyze program needs across different demographic segments"""
        if self.merged_df.empty:
            return {
                'overall_service_demand': {},
                'service_demand_by_age': {},
                'service_demand_by_gender': {},
                'service_demand_by_income': {},
                'urgency_distribution': {}
            }
        
        try:
            analysis = {}
            
            # Service columns
            service_columns = [
                'healthcare_services', 'education_training', 'job_placement',
                'financial_assistance', 'housing_support', 'childcare_services',
                'elderly_care', 'mental_health_support', 'legal_assistance', 'food_assistance'
            ]
            
            # Overall service demand
            service_demand = {}
            for service in service_columns:
                if service in self.merged_df.columns:
                    service_demand[service] = int(self.merged_df[service].sum())
            
            analysis['overall_service_demand'] = service_demand
            
            # Service demand by age group
            if 'age_group' in self.merged_df.columns:
                age_service_demand = {}
                for age_group in self.merged_df['age_group'].unique():
                    if pd.notna(age_group):
                        group_data = self.merged_df[self.merged_df['age_group'] == age_group]
                        age_service_demand[age_group] = {}
                        for service in service_columns:
                            if service in group_data.columns:
                                age_service_demand[age_group][service] = int(group_data[service].sum())
                
                analysis['service_demand_by_age'] = age_service_demand
            
            # Service demand by gender
            if 'gender' in self.merged_df.columns:
                gender_service_demand = {}
                for gender in self.merged_df['gender'].unique():
                    if pd.notna(gender):
                        group_data = self.merged_df[self.merged_df['gender'] == gender]
                        gender_service_demand[gender] = {}
                        for service in service_columns:
                            if service in group_data.columns:
                                gender_service_demand[gender][service] = int(group_data[service].sum())
                
                analysis['service_demand_by_gender'] = gender_service_demand
            
            # Service demand by income level
            if 'monthly_income' in self.merged_df.columns:
                income_service_demand = {}
                for income in self.merged_df['monthly_income'].unique():
                    if pd.notna(income):
                        group_data = self.merged_df[self.merged_df['monthly_income'] == income]
                        income_service_demand[income] = {}
                        for service in service_columns:
                            if service in group_data.columns:
                                income_service_demand[income][service] = int(group_data[service].sum())
                
                analysis['service_demand_by_income'] = income_service_demand
            
            # Urgency level analysis
            if 'urgency_level' in self.merged_df.columns:
                analysis['urgency_distribution'] = self.merged_df['urgency_level'].value_counts().to_dict()
            
            return analysis
            
        except Exception as e:
            return {'error': f'Error in program needs analysis: {str(e)}'}
    
    def analyze_priority_matrix(self):
        """Analyze priority rankings for different services"""
        if self.merged_df.empty:
            return {
                'priority_scores': {},
                'priority_by_age': {}
            }
        
        try:
            analysis = {}
            
            priority_columns = [
                'healthcare_priority', 'education_priority', 'job_priority',
                'financial_priority', 'housing_priority'
            ]
            
            # Average priority scores
            priority_scores = {}
            for priority in priority_columns:
                if priority in self.merged_df.columns:
                    scores = self.merged_df[priority].dropna()
                    if not scores.empty:
                        priority_scores[priority] = {
                            'average': float(scores.mean()),
                            'count': int(len(scores)),
                            'distribution': scores.value_counts().to_dict()
                        }
            
            analysis['priority_scores'] = priority_scores
            
            # Priority matrix by demographic groups
            if 'age_group' in self.merged_df.columns:
                age_priorities = {}
                for age_group in self.merged_df['age_group'].unique():
                    if pd.notna(age_group):
                        group_data = self.merged_df[self.merged_df['age_group'] == age_group]
                        age_priorities[age_group] = {}
                        for priority in priority_columns:
                            if priority in group_data.columns:
                                scores = group_data[priority].dropna()
                                if not scores.empty:
                                    age_priorities[age_group][priority] = float(scores.mean())
                
                analysis['priority_by_age'] = age_priorities
            
            return analysis
            
        except Exception as e:
            return {'error': f'Error in priority analysis: {str(e)}'}
    
    def analyze_trends(self):
        """Analyze trends over time"""
        if self.merged_df.empty:
            return {
                'monthly_registrations': {},
                'monthly_service_demand': {}
            }
        
        try:
            analysis = {}
            
            # Convert created_at to datetime if it exists
            if 'created_at' in self.merged_df.columns:
                self.merged_df['created_at'] = pd.to_datetime(self.merged_df['created_at'])
                self.merged_df['month_year'] = self.merged_df['created_at'].dt.to_period('M')
                
                # Monthly registration trends
                monthly_registrations = self.merged_df.groupby('month_year').size()
                analysis['monthly_registrations'] = {
                    str(period): count for period, count in monthly_registrations.items()
                }
                
                # Service demand trends over time
                service_columns = [
                    'healthcare_services', 'education_training', 'job_placement',
                    'financial_assistance', 'housing_support'
                ]
                
                monthly_service_demand = {}
                for service in service_columns:
                    if service in self.merged_df.columns:
                        service_trend = self.merged_df.groupby('month_year')[service].sum()
                        monthly_service_demand[service] = {
                            str(period): int(count) for period, count in service_trend.items()
                        }
                
                analysis['monthly_service_demand'] = monthly_service_demand
            
            return analysis
            
        except Exception as e:
            return {'error': f'Error in trend analysis: {str(e)}'}
    
    def perform_clustering_analysis(self, n_clusters=3):
        """Perform clustering analysis to identify beneficiary segments"""
        if self.merged_df.empty:
            return {'error': 'No data available for clustering'}
        
        try:
            # Prepare data for clustering
            clustering_features = ['age', 'household_size']
            
            # Add service preferences as features
            service_columns = [
                'healthcare_services', 'education_training', 'job_placement',
                'financial_assistance', 'housing_support'
            ]
            
            features_df = self.merged_df[clustering_features + service_columns].copy()
            
            # Handle missing values
            features_df = features_df.fillna(0)
            
            # Encode categorical variables if needed
            categorical_cols = ['gender', 'education_level', 'employment_status']
            for col in categorical_cols:
                if col in self.merged_df.columns:
                    le = LabelEncoder()
                    features_df[col] = le.fit_transform(self.merged_df[col].fillna('Unknown'))
            
            # Standardize features
            scaler = StandardScaler()
            features_scaled = scaler.fit_transform(features_df)
            
            # Perform clustering
            kmeans = KMeans(n_clusters=n_clusters, random_state=42)
            clusters = kmeans.fit_predict(features_scaled)
            
            # Add cluster labels to dataframe
            self.merged_df['cluster'] = clusters
            
            # Analyze clusters
            cluster_analysis = {}
            for i in range(n_clusters):
                cluster_data = self.merged_df[self.merged_df['cluster'] == i]
                cluster_analysis[f'cluster_{i}'] = {
                    'size': len(cluster_data),
                    'avg_age': float(cluster_data['age'].mean()) if 'age' in cluster_data.columns else 0,
                    'gender_dist': cluster_data['gender'].value_counts().to_dict() if 'gender' in cluster_data.columns else {},
                    'top_services': {
                        service: int(cluster_data[service].sum()) 
                        for service in service_columns 
                        if service in cluster_data.columns
                    }
                }
            
            return {'clusters': cluster_analysis, 'total_clusters': n_clusters}
            
        except Exception as e:
            return {'error': f'Error in clustering analysis: {str(e)}'}
    
    def generate_insights(self):
        """Generate actionable insights from the analysis"""
        insights = []
        
        try:
            # Get all analyses
            demographics = self.analyze_demographics()
            program_needs = self.analyze_program_needs()
            priorities = self.analyze_priority_matrix()
            
            # Generate insights based on analysis results
            if 'overall_service_demand' in program_needs:
                # Most requested services
                top_services = sorted(
                    program_needs['overall_service_demand'].items(),
                    key=lambda x: x[1],
                    reverse=True
                )[:3]
                
                if top_services:
                    insights.append({
                        'type': 'high_demand',
                        'title': 'Most Requested Services',
                        'description': f"The top 3 most requested services are: {', '.join([s[0].replace('_', ' ').title() for s in top_services])}",
                        'data': top_services
                    })
            
            # Age group insights
            if 'service_demand_by_age' in program_needs:
                age_insights = []
                for age_group, services in program_needs['service_demand_by_age'].items():
                    if services:
                        top_service = max(services.items(), key=lambda x: x[1])
                        age_insights.append(f"{age_group}: {top_service[0].replace('_', ' ').title()}")
                
                if age_insights:
                    insights.append({
                        'type': 'demographic_patterns',
                        'title': 'Age Group Service Preferences',
                        'description': f"Service preferences by age: {'; '.join(age_insights)}",
                        'data': program_needs['service_demand_by_age']
                    })
            
            # Priority insights
            if 'priority_scores' in priorities:
                high_priority_services = [
                    service for service, data in priorities['priority_scores'].items()
                    if data['average'] >= 4.0
                ]
                
                if high_priority_services:
                    insights.append({
                        'type': 'urgent_needs',
                        'title': 'High Priority Services',
                        'description': f"Services with high priority ratings (4.0+): {', '.join([s.replace('_priority', '').replace('_', ' ').title() for s in high_priority_services])}",
                        'data': high_priority_services
                    })
            
            return insights
            
        except Exception as e:
            return [{'type': 'error', 'title': 'Analysis Error', 'description': f'Error generating insights: {str(e)}'}]