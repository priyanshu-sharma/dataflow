import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from utils.csv import read_csvs

data_dict = {
    'average_business_star_rating_by_city': {
        'headers': ['city', 'average_stars'],
    },
    'average_business_star_rating_by_state': {
        'headers': ['state', 'average_stars'],
    },
}
data = {key: read_csvs(key, value['headers']) for key, value in data_dict.items()}

def render_review_dashboard():
    st.title('*Yelp Data Dashboard* 👋')
    st.markdown("#### *Dashboard for analyzing the Yelp Dataset.*")
    st.divider()
    st.subheader("*Review Dashboard*")
    st.divider()
    with st.container(height=1100, border=False):
        average_business_star_rating_by_city_df = data['average_business_star_rating_by_city']
        st.subheader("Average Star Rating by City")
        fig = go.Figure(
                px.box(
                    average_business_star_rating_by_city_df,
                    y=average_business_star_rating_by_city_df['average_stars'],
                )
            )
        fig.update_layout(title='Average Star Rating',
                          yaxis_title='Average Stars',
                          width=800,
                          height=500)
        st.plotly_chart(fig)

        fig = go.Figure(data=[go.Bar(
            x=average_business_star_rating_by_city_df['city'],
            y=average_business_star_rating_by_city_df['average_stars'],
            name='Average Stars',
            marker_color='khaki'
        )])
        fig.update_layout(title='Average Star Rating by City',
                          xaxis_title='City',
                          yaxis_title='Average Stars')
        st.plotly_chart(fig)
    st.divider()
    with st.container(height=700, border=False):
        average_business_star_rating_by_state_df = data['average_business_star_rating_by_state']
        st.subheader("Top Users by Number of Reviews")
        fig = go.Figure(data=[go.Bar(
            x=average_business_star_rating_by_state_df['state'],
            y=average_business_star_rating_by_state_df['average_stars'],
            name='Average Stars',
            marker_color='lightcoral'
        )])
        fig.update_layout(title='Top 10 States with Highest Average Stars',
                          xaxis_title='States',
                          yaxis_title='Average Stars')
        st.plotly_chart(fig)


render_review_dashboard()
