import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from utils.csv import read_csvs

data_dict = {
    'most_reviewed_business': {
        'headers': ['business_name', 'review_count'],
    },
    'business_with_most_useful_review': {
        'headers': ['business_name', 'total_useful'],
    },
    'business_with_highest_rating_city_wise': {
        'headers': ['city', 'business_name', 'average_stars'],
    }
}
data = {key: read_csvs(key, value['headers']) for key, value in data_dict.items()}

def render_business_dashboard():
    st.title('*Yelp Data Dashboard* 👋')
    st.markdown("#### *Dashboard for analyzing the Yelp Dataset.*")
    st.divider()
    st.subheader("*Business Dashboard*")
    st.divider()
    with st.container(height=700, border=False):
        most_reviewed_business_df = data['most_reviewed_business'].sort_values(by='review_count', ascending=False)[:100]
        st.subheader("Top 10 Most Reviewed Restaurants")
        fig = go.Figure(data=[go.Bar(
            x=most_reviewed_business_df['business_name'],
            y=most_reviewed_business_df['review_count'],
            name='Review Count',
            marker_color='lightgreen'
        )])
        fig.update_layout(title='Top 10 Most Reviewed Restaurants',
                          xaxis_title='Restaurant Name',
                          yaxis_title='Review Count',
                          width=800,
            height=600,)
        st.plotly_chart(fig)
    st.divider()
    with st.container(height=700, border=False):
        st.subheader("Businesses with the Most Useful Reviews")
        business_with_most_useful_review_df = data['business_with_most_useful_review'].sort_values(by='total_useful', ascending=False)[:40]
        fig = px.pie(
            names=business_with_most_useful_review_df['business_name'],
            values=business_with_most_useful_review_df['total_useful'],
            title='Most Useful Business'
        )
        fig.update_layout(title='Businesses with the Most Useful Reviews')
        st.plotly_chart(fig)
    st.divider()
    with st.container(height=700, border=False):
        st.subheader("Businesses with the Highest Average Rating in Each City")
        business_with_highest_rating_city_wise_df = data['business_with_highest_rating_city_wise'].sort_values(by='city', ascending=True)
        selected_city = st.selectbox(
            "Select a City",
            options=business_with_highest_rating_city_wise_df['city'].unique()
        )
        filtered_df = business_with_highest_rating_city_wise_df[business_with_highest_rating_city_wise_df['city'] == selected_city]
        fig = go.Figure(data=[go.Bar(
            x=filtered_df['business_name'],
            y=filtered_df['average_stars'],
            name='Highest Average Rating',
            marker_color='mistyrose'
        )])
        fig.update_layout(title='Top 10 Businesses by Useful Reviews',
                          xaxis_title='Business Name',
                          yaxis_title='Average Stars')
        st.plotly_chart(fig)
    

render_business_dashboard()
