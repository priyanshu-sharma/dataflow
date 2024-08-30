import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from utils.csv import read_csvs

data_dict = {
    'users_with_most_review': {
        'headers': ['username', 'review_count'],
    },
    'users_with_most_review_with_multiple_business': {
        'headers': ['userid', 'username', 'distinct_states'],
    },
    'user_common_compliments': {
        'headers':['hot', 'more', 'profile', 'cute', 'list', 'note', 'plain', 'cool', 'funny', 'writer', 'photos'],
    },
    'active_users': {
        'headers': ['user_id', 'user_name', 'review_count', 'tip_count', 'total_activity'],
    },
}
data = {key: read_csvs(key, value['headers']) for key, value in data_dict.items()}


def render_user_dashboard():
    st.title('*Yelp Data Dashboard* 👋')
    st.markdown("#### *Dashboard for analyzing the Yelp Dataset.*")
    st.divider()
    st.subheader("*User Dashboard*")
    st.divider()
    with st.container(height=700, border=False):
        users_with_most_review_df = data['users_with_most_review'][:10]
        st.subheader("Users with Most Reviews")
        fig = go.Figure(data=[go.Funnel(
            x=users_with_most_review_df['review_count'],
            y=users_with_most_review_df['username'],
            name='Review Count',
            marker={"color": "orange"},
        )])
        fig.update_layout(title='Most Number of Reviews by Users',
            width=800,
            height=600,
            funnelmode="stack",
            font=dict(size=20)
        )
        st.plotly_chart(fig)
    
    st.divider()
    with st.container(height=700, border=False):
        users_with_most_review_with_multiple_business_df = data['users_with_most_review_with_multiple_business'].sort_values(by='distinct_states', ascending=False)[:40]
        st.subheader("Users with Multiple State Review")
        fig = go.Figure(data=[go.Bar(
            x=users_with_most_review_with_multiple_business_df['username'],
            y=users_with_most_review_with_multiple_business_df['distinct_states'],
            name='States Covered',
            marker_color='PaleVioletRed'
        )])
        fig.update_layout(title='User with most reviews in different states',
                          xaxis_title='Username',
                          yaxis_title='States Covered')
        st.plotly_chart(fig)
    
    st.divider()
    with st.container(height=700, border=False):
        user_common_compliments_df = data['user_common_compliments']
        st.subheader("Most Common Compliments Given to Users")
        fig = px.pie(
            names=['hot', 'more', 'profile', 'cute', 'list', 'note', 'plain', 'cool', 'funny', 'writer', 'photos'],
            values=user_common_compliments_df.iloc[0].to_list(),
            title="Common Compliments Given to Users"
        )
        fig.update_layout(title='Most Common Compliments Given to Users')
        st.plotly_chart(fig)
    
    st.divider()
    with st.container(height=700, border=False):
        active_users_df = data['active_users'].sort_values(by='total_activity', ascending=False)[:30]
        st.subheader("Most Active Users by Tip & Reviews")
        trace1 = go.Scatter(x=active_users_df['user_name'], y=active_users_df['review_count'], mode='lines', name='review count')
        trace2 = go.Scatter(x=active_users_df['user_name'], y=active_users_df['tip_count'], mode='lines', name='tip count')
        trace3 = go.Scatter(x=active_users_df['user_name'], y=active_users_df['total_activity'], mode='lines', name='total activity')
        fig = go.Figure([trace1, trace2, trace3])
        fig.update_layout(title='Active User',
                          xaxis_title='User Name',
                          yaxis_title='Total Activity')
        st.plotly_chart(fig)

render_user_dashboard()
