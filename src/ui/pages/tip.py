import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from utils.csv import read_csvs

data_dict = {
    'top_business_with_most_tips': {
        'headers': ['business_name', 'tip_count'],
    },
}
data = {key: read_csvs(key, value['headers']) for key, value in data_dict.items()}

def render_tip_dashboard():
    st.title('*Yelp Data Dashboard* 👋')
    st.markdown("#### *Dashboard for analyzing the Yelp Dataset.*")
    st.divider()
    st.subheader("*Tip Dashboard*")
    st.divider()
    with st.container(height=700, border=False):
        top_business_with_most_tips_df = data['top_business_with_most_tips'].sort_values(by='tip_count', ascending=False)[:40]
        st.subheader("Top business with most tips")
        fig = go.Figure(data=[go.Bar(
            x=top_business_with_most_tips_df['business_name'],
            y=top_business_with_most_tips_df['tip_count'],
            name='Total Tip Count',
            marker_color='khaki'
        )])
        fig.update_layout(title='Business with most Tips',
                          xaxis_title='Business',
                          yaxis_title='Total Tip Count')
        st.plotly_chart(fig)
    st.divider()
    # with st.container(height=700, border=False):
    #     average_star_rating_by_state_df = data['average_star_rating_by_state']
    #     st.subheader("Top Users by Number of Reviews")
    #     fig = go.Figure(data=[go.Bar(
    #         x=average_star_rating_by_state_df['state'],
    #         y=average_star_rating_by_state_df['average_stars'],
    #         name='Average Stars',
    #         marker_color='lightcoral'
    #     )])
    #     fig.update_layout(title='Top 10 States with Highest Average Stars',
    #                       xaxis_title='States',
    #                       yaxis_title='Average Stars')
    #     st.plotly_chart(fig)

render_tip_dashboard()
