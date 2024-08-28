import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from utils import read_csvs


def render_dashboard():
    st.title('*Yelp Data Dashboard* 👋')
    st.markdown("#### *Dashboard for analyzing the Yelp Dataset.*")
    st.divider()
    st.balloons()

    with st.container(height=400, border=False):
        st.markdown(
            """
        ##### *Documentation* - [Link](https://www.yelp.com/dataset/documentation/main)

        ##### *Dataset* - [Link](https://www.yelp.com/dataset)

        
        ##### *Components of Dataset*

        1. Business: - Information about businesses including name, address, 
        coordinates, categories, hours of operation, and attributes (e.g., 
        wheelchair accessible, accepts credit cards).

        2. Review: - User reviews of businesses, including the review text, 
        star rating, date, and votes for usefulness, funny, and cool.

        3. User: - Information about users who write reviews, including user 
        ID, name, review count, average star rating, and various other user 
        activity statistics.

        4. Tip: - Information about tips at businesses, which can be used 
        to analyze amazing places.
        
        """
        )
        st.divider()
    st.page_link("pages/Business.py", label="Business", icon="1️⃣")
    st.page_link("pages/Review.py", label="Review", icon="2️⃣")
    st.page_link("pages/User.py", label="User", icon="1️⃣")
    st.page_link("pages/Tip.py", label="Tip", icon="2️⃣")


data_dict = {
    'review_business': {
        'headers': ['business_name', 'review_count'],
    },
    'most_review_users': {
        'headers': ['user_name', 'review_count'],
    },
    'average_stars_rating_by_city': {
        'headers': ['city', 'average_stars'],
    },
    'business_with_most_useful_review': {
        'headers': ['business_name', 'total_useful'],
    },
    'average_star_rating_by_state': {
        'headers': ['state', 'average_stars'],
    },
    'highest_average_rating_business': {
        'headers': ['city', 'business_name', 'average_stars'],
    },
    'common_compliement_given_to_user': {
        'headers': ['hot', 'more', 'profile', 'cute', 'list', 'note', 'plain', 'cool', 'funny', 'writer', 'photos'],
    },
    'active_users': {
        'headers': ['user_id', 'user_name', 'review_count', 'tip_count', 'total_activity'],
    },
}
data = {key: read_csvs(key, value['headers']) for key, value in data_dict.items()}
render_dashboard()


# # # Display selected tab's content
# if selected_tab:
#     key = tabs[selected_tab]

#     if key == "review_business":
#         st.subheader("Top 10 Most Reviewed Restaurants")
#         fig = go.Figure(data=[go.Bar(
#             x=data[key]['business_name'],
#             y=data[key]['review_count'],
#             name='Review Count',
#             marker_color='lightgreen'
#         )])
#         fig.update_layout(title='Top 10 Most Reviewed Restaurants',
#                           xaxis_title='Restaurant Name',
#                           yaxis_title='Review Count',
#                           width=800,
#             height=600,)
#         st.plotly_chart(fig)

#     elif key == "most_review_users":
#         st.subheader("Users with Most Reviews")
#         fig = go.Figure(data=[go.Funnel(
#             x=data[key]['review_count'],
#             y=data[key]['user_name'],
#             name='Review Count',
#             marker={"color": "orange"},
#         )])
#         fig.update_layout(title='Most Number of Reviews by Users',
#             width=800,
#             height=600,
#             funnelmode="stack",
#             font=dict(size=20)
#         )
#         st.plotly_chart(fig)

#     elif key == "average_stars_rating_by_city":
#         st.subheader("Average Star Rating by City")
#         fig = go.Figure(
#                 px.box(
#                     data[key],
#                     y=data[key]['average_stars'],
#                 )
#             )
#         fig.update_layout(title='Average Star Rating',
#                           yaxis_title='Average Stars',
#                           width=800,
#                           height=500)
#         st.plotly_chart(fig)

#         fig = go.Figure(data=[go.Bar(
#             x=data[key]['city'],
#             y=data[key]['average_stars'],
#             name='Average Stars',
#         )])
#         fig.update_layout(title='Average Star Rating by City',
#                           xaxis_title='City',
#                           yaxis_title='Average Stars')
#         st.plotly_chart(fig)

#     elif key == "business_with_most_useful_review":
#         st.subheader("Businesses with the Most Useful Reviews")
#         fig = px.pie(
#             names=data[key]['business_name'],
#             values=data[key]['total_useful'],
#             title='Most Useful Business'
#         )
#         fig.update_layout(title='Businesses with the Most Useful Reviews')
#         st.plotly_chart(fig)

#     elif key == "average_star_rating_by_state":
#         st.subheader("Top Users by Number of Reviews")
#         fig = go.Figure(data=[go.Bar(
#             x=data[key]['state'],
#             y=data[key]['average_stars'],
#             name='Average Stars',
#             marker_color='red'
#         )])
#         fig.update_layout(title='Top 10 States with Highest Average Stars',
#                           xaxis_title='States',
#                           yaxis_title='Average Stars')
#         st.plotly_chart(fig)

#     elif key == "highest_average_rating_business":
#         st.subheader("Businesses with the Highest Average Rating in Each City")
#         df = data[key]
#         selected_city = st.selectbox(
#             "Select a City",
#             options=df['city'].unique()
#         )
#         filtered_df = df[df['city'] == selected_city]
#         fig = go.Figure(data=[go.Bar(
#             x=filtered_df['business_name'],
#             y=filtered_df['average_stars'],
#             name='Highest Average Rating'
#         )])
#         fig.update_layout(title='Top 10 Businesses by Useful Reviews',
#                           xaxis_title='Business Name',
#                           yaxis_title='Average Stars')
#         st.plotly_chart(fig)

#     elif key == "common_compliement_given_to_user":
#         st.subheader("Most Common Compliments Given to Users")
#         fig = px.pie(
#             names=['hot', 'more', 'profile', 'cute', 'list', 'note', 'plain', 'cool', 'funny', 'writer', 'photos'],
#             values=data[key].iloc[0].to_list(),
#             title="Sample Pie Chart"
#         )
#         fig.update_layout(title='Most Common Compliments Given to Users')
#         st.plotly_chart(fig)

#     elif key == "active_users":
#         st.subheader("Most Active Users by Tip & Reviews")
#         trace1 = go.Scatter(x=data[key]['user_name'], y=data[key]['review_count'], mode='lines', name='review count')
#         trace2 = go.Scatter(x=data[key]['user_name'], y=data[key]['tip_count'], mode='lines', name='tip count')
#         trace3 = go.Scatter(x=data[key]['user_name'], y=data[key]['total_activity'], mode='lines', name='total activity')
#         fig = go.Figure([trace1, trace2, trace3])
#         fig.update_layout(title='Active User',
#                           xaxis_title='User Name',
#                           yaxis_title='Total Activity')
#         st.plotly_chart(fig)
