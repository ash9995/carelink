import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import json

class VisualizationGenerator:
    """Class for generating interactive visualizations using Plotly"""
    
    def __init__(self):
        self.color_palette = [
            '#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd',
            '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf'
        ]
    
    def create_demographics_charts(self, demographics_data):
        """Create demographic visualization charts"""
        charts = {}
        
        try:
            # Age distribution pie chart
            if 'age_distribution' in demographics_data:
                age_data = demographics_data['age_distribution']
                if age_data:
                    fig = go.Figure(data=[go.Pie(
                        labels=list(age_data.keys()),
                        values=list(age_data.values()),
                        hole=0.3,
                        marker_colors=self.color_palette[:len(age_data)]
                    )])
                    fig.update_layout(
                        title="Age Distribution of Beneficiaries",
                        showlegend=True,
                        height=400
                    )
                    charts['age_distribution'] = json.loads(fig.to_json())
            
            # Gender distribution bar chart
            if 'gender_distribution' in demographics_data:
                gender_data = demographics_data['gender_distribution']
                if gender_data:
                    fig = go.Figure(data=[go.Bar(
                        x=list(gender_data.keys()),
                        y=list(gender_data.values()),
                        marker_color=self.color_palette[:len(gender_data)]
                    )])
                    fig.update_layout(
                        title="Gender Distribution",
                        xaxis_title="Gender",
                        yaxis_title="Number of Beneficiaries",
                        height=400
                    )
                    charts['gender_distribution'] = json.loads(fig.to_json())
            
            # Education level horizontal bar chart
            if 'education_distribution' in demographics_data:
                edu_data = demographics_data['education_distribution']
                if edu_data:
                    fig = go.Figure(data=[go.Bar(
                        x=list(edu_data.values()),
                        y=list(edu_data.keys()),
                        orientation='h',
                        marker_color=self.color_palette[2]
                    )])
                    fig.update_layout(
                        title="Education Level Distribution",
                        xaxis_title="Number of Beneficiaries",
                        yaxis_title="Education Level",
                        height=400
                    )
                    charts['education_distribution'] = json.loads(fig.to_json())
            
            # Employment status donut chart
            if 'employment_distribution' in demographics_data:
                emp_data = demographics_data['employment_distribution']
                if emp_data:
                    fig = go.Figure(data=[go.Pie(
                        labels=list(emp_data.keys()),
                        values=list(emp_data.values()),
                        hole=0.4,
                        marker_colors=self.color_palette[:len(emp_data)]
                    )])
                    fig.update_layout(
                        title="Employment Status Distribution",
                        showlegend=True,
                        height=400
                    )
                    charts['employment_distribution'] = json.loads(fig.to_json())
            
            # Income distribution bar chart
            if 'income_distribution' in demographics_data:
                income_data = demographics_data['income_distribution']
                if income_data:
                    fig = go.Figure(data=[go.Bar(
                        x=list(income_data.keys()),
                        y=list(income_data.values()),
                        marker_color=self.color_palette[4]
                    )])
                    fig.update_layout(
                        title="Monthly Income Distribution",
                        xaxis_title="Income Range",
                        yaxis_title="Number of Beneficiaries",
                        height=400,
                        xaxis={'categoryorder': 'total descending'}
                    )
                    charts['income_distribution'] = json.loads(fig.to_json())
            
            # Geographic distribution (top cities)
            if 'city_distribution' in demographics_data:
                city_data = demographics_data['city_distribution']
                if city_data:
                    fig = go.Figure(data=[go.Bar(
                        x=list(city_data.values()),
                        y=list(city_data.keys()),
                        orientation='h',
                        marker_color=self.color_palette[5]
                    )])
                    fig.update_layout(
                        title="Geographic Distribution (Top Cities)",
                        xaxis_title="Number of Beneficiaries",
                        yaxis_title="City",
                        height=400
                    )
                    charts['city_distribution'] = json.loads(fig.to_json())
            
            return charts
            
        except Exception as e:
            return {'error': f'Error creating demographic charts: {str(e)}'}
    
    def create_program_needs_charts(self, program_data):
        """Create program needs visualization charts"""
        charts = {}
        
        try:
            # Overall service demand bar chart
            if 'overall_service_demand' in program_data:
                service_data = program_data['overall_service_demand']
                if service_data:
                    # Clean service names for display
                    clean_names = [name.replace('_', ' ').title() for name in service_data.keys()]
                    
                    fig = go.Figure(data=[go.Bar(
                        x=clean_names,
                        y=list(service_data.values()),
                        marker_color=self.color_palette[:len(service_data)]
                    )])
                    fig.update_layout(
                        title="Overall Service Demand",
                        xaxis_title="Services",
                        yaxis_title="Number of Requests",
                        height=500,
                        xaxis={'tickangle': 45}
                    )
                    charts['overall_service_demand'] = json.loads(fig.to_json())
            
            # Service demand by age group heatmap
            if 'service_demand_by_age' in program_data:
                age_service_data = program_data['service_demand_by_age']
                if age_service_data:
                    # Prepare data for heatmap
                    age_groups = list(age_service_data.keys())
                    services = list(next(iter(age_service_data.values())).keys())
                    clean_services = [s.replace('_', ' ').title() for s in services]
                    
                    z_values = []
                    for service in services:
                        row = [age_service_data[age][service] for age in age_groups]
                        z_values.append(row)
                    
                    fig = go.Figure(data=go.Heatmap(
                        z=z_values,
                        x=age_groups,
                        y=clean_services,
                        colorscale='Blues',
                        showscale=True
                    ))
                    fig.update_layout(
                        title="Service Demand by Age Group",
                        xaxis_title="Age Groups",
                        yaxis_title="Services",
                        height=500
                    )
                    charts['service_demand_by_age'] = json.loads(fig.to_json())
            
            # Service demand by gender grouped bar chart
            if 'service_demand_by_gender' in program_data:
                gender_service_data = program_data['service_demand_by_gender']
                if gender_service_data:
                    genders = list(gender_service_data.keys())
                    services = list(next(iter(gender_service_data.values())).keys())
                    clean_services = [s.replace('_', ' ').title() for s in services]
                    
                    fig = go.Figure()
                    
                    for i, gender in enumerate(genders):
                        values = [gender_service_data[gender][service] for service in services]
                        fig.add_trace(go.Bar(
                            name=gender,
                            x=clean_services,
                            y=values,
                            marker_color=self.color_palette[i]
                        ))
                    
                    fig.update_layout(
                        title="Service Demand by Gender",
                        xaxis_title="Services",
                        yaxis_title="Number of Requests",
                        barmode='group',
                        height=500,
                        xaxis={'tickangle': 45}
                    )
                    charts['service_demand_by_gender'] = json.loads(fig.to_json())
            
            # Urgency level distribution
            if 'urgency_distribution' in program_data:
                urgency_data = program_data['urgency_distribution']
                if urgency_data:
                    fig = go.Figure(data=[go.Pie(
                        labels=list(urgency_data.keys()),
                        values=list(urgency_data.values()),
                        marker_colors=['#ff4444', '#ff8800', '#ffcc00', '#88cc00']
                    )])
                    fig.update_layout(
                        title="Request Urgency Level Distribution",
                        showlegend=True,
                        height=400
                    )
                    charts['urgency_distribution'] = json.loads(fig.to_json())
            
            return charts
            
        except Exception as e:
            return {'error': f'Error creating program needs charts: {str(e)}'}
    
    def create_priority_charts(self, priority_data):
        """Create priority analysis visualization charts"""
        charts = {}
        
        try:
            # Priority scores radar chart
            if 'priority_scores' in priority_data:
                priority_scores = priority_data['priority_scores']
                if priority_scores:
                    services = []
                    scores = []
                    
                    for service, data in priority_scores.items():
                        clean_name = service.replace('_priority', '').replace('_', ' ').title()
                        services.append(clean_name)
                        scores.append(data['average'])
                    
                    # Close the radar chart
                    services.append(services[0])
                    scores.append(scores[0])
                    
                    fig = go.Figure()
                    fig.add_trace(go.Scatterpolar(
                        r=scores,
                        theta=services,
                        fill='toself',
                        name='Priority Scores',
                        line_color=self.color_palette[0]
                    ))
                    
                    fig.update_layout(
                        polar=dict(
                            radialaxis=dict(
                                visible=True,
                                range=[0, 5]
                            )),
                        title="Service Priority Scores (1-5 Scale)",
                        height=500
                    )
                    charts['priority_radar'] = json.loads(fig.to_json())
            
            # Priority by age group heatmap
            if 'priority_by_age' in priority_data:
                age_priority_data = priority_data['priority_by_age']
                if age_priority_data:
                    age_groups = list(age_priority_data.keys())
                    priorities = list(next(iter(age_priority_data.values())).keys())
                    clean_priorities = [p.replace('_priority', '').replace('_', ' ').title() for p in priorities]
                    
                    z_values = []
                    for priority in priorities:
                        row = [age_priority_data[age].get(priority, 0) for age in age_groups]
                        z_values.append(row)
                    
                    fig = go.Figure(data=go.Heatmap(
                        z=z_values,
                        x=age_groups,
                        y=clean_priorities,
                        colorscale='RdYlBu_r',
                        showscale=True,
                        zmin=1,
                        zmax=5
                    ))
                    fig.update_layout(
                        title="Priority Scores by Age Group",
                        xaxis_title="Age Groups",
                        yaxis_title="Services",
                        height=400
                    )
                    charts['priority_by_age'] = json.loads(fig.to_json())
            
            return charts
            
        except Exception as e:
            return {'error': f'Error creating priority charts: {str(e)}'}
    
    def create_trends_charts(self, trends_data):
        """Create trend analysis visualization charts"""
        charts = {}
        
        try:
            # Monthly registrations line chart
            if 'monthly_registrations' in trends_data:
                reg_data = trends_data['monthly_registrations']
                if reg_data:
                    dates = list(reg_data.keys())
                    counts = list(reg_data.values())
                    
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(
                        x=dates,
                        y=counts,
                        mode='lines+markers',
                        name='Registrations',
                        line=dict(color=self.color_palette[0], width=3),
                        marker=dict(size=8)
                    ))
                    
                    fig.update_layout(
                        title="Monthly Registration Trends",
                        xaxis_title="Month",
                        yaxis_title="Number of Registrations",
                        height=400
                    )
                    charts['monthly_registrations'] = json.loads(fig.to_json())
            
            # Service demand trends
            if 'monthly_service_demand' in trends_data:
                service_trends = trends_data['monthly_service_demand']
                if service_trends:
                    fig = go.Figure()
                    
                    for i, (service, data) in enumerate(service_trends.items()):
                        dates = list(data.keys())
                        values = list(data.values())
                        clean_name = service.replace('_', ' ').title()
                        
                        fig.add_trace(go.Scatter(
                            x=dates,
                            y=values,
                            mode='lines+markers',
                            name=clean_name,
                            line=dict(color=self.color_palette[i % len(self.color_palette)])
                        ))
                    
                    fig.update_layout(
                        title="Service Demand Trends Over Time",
                        xaxis_title="Month",
                        yaxis_title="Number of Requests",
                        height=500,
                        legend=dict(
                            orientation="h",
                            yanchor="bottom",
                            y=1.02,
                            xanchor="right",
                            x=1
                        )
                    )
                    charts['service_demand_trends'] = json.loads(fig.to_json())
            
            return charts
            
        except Exception as e:
            return {'error': f'Error creating trend charts: {str(e)}'}
    
    def create_summary_dashboard(self, summary_stats):
        """Create a summary dashboard with key metrics"""
        try:
            # Create subplots
            fig = make_subplots(
                rows=2, cols=2,
                subplot_titles=('Age Distribution', 'Gender Distribution', 
                              'Key Metrics', 'Growth Trend'),
                specs=[[{"type": "pie"}, {"type": "bar"}],
                       [{"type": "indicator"}, {"type": "scatter"}]]
            )
            
            # Age distribution pie chart
            if 'age_distribution' in summary_stats:
                age_data = summary_stats['age_distribution']
                fig.add_trace(
                    go.Pie(
                        labels=[item['age_group'] for item in age_data],
                        values=[item['count'] for item in age_data],
                        name="Age"
                    ),
                    row=1, col=1
                )
            
            # Gender distribution bar chart
            if 'gender_distribution' in summary_stats:
                gender_data = summary_stats['gender_distribution']
                fig.add_trace(
                    go.Bar(
                        x=[item['gender'] for item in gender_data],
                        y=[item['count'] for item in gender_data],
                        name="Gender"
                    ),
                    row=1, col=2
                )
            
            # Key metrics indicator
            total_beneficiaries = summary_stats.get('total_beneficiaries', 0)
            fig.add_trace(
                go.Indicator(
                    mode="gauge+number",
                    value=total_beneficiaries,
                    title={'text': "Total Beneficiaries"},
                    gauge={'axis': {'range': [None, total_beneficiaries * 1.2]},
                           'bar': {'color': self.color_palette[0]}}
                ),
                row=2, col=1
            )
            
            fig.update_layout(
                height=800,
                title_text="Community Data Summary Dashboard",
                showlegend=False
            )
            
            return json.loads(fig.to_json())
            
        except Exception as e:
            return {'error': f'Error creating summary dashboard: {str(e)}'}