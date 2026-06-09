# Import necessary libraries
import streamlit as st
import pandas as pd
import plost
import requests
import isodate

# Set page configuration
st.set_page_config(
    page_title="Youtube Rewind 2024",
    page_icon="https://cdn3.iconfinder.com/data/icons/pixel-social-media-2/16/Youtube-512.png",
    layout="wide",
)

# Load data from uploaded file
def load_data(file):
    # Load data from JSON file
    df = pd.read_json(file)
    
    # Clean and preprocess data
    df = df.drop(columns=['header', 'products', 'activityControls'])
    df['modified_title'] = df['title'].apply(lambda x: x[8:])
    df = df.drop(columns=['title'], axis=1)
    df['Type'] = df['details'].apply(lambda x: 'Valid' if type(x) == float else 'Invalid')
    df = df[df['Type'] == 'Valid']
    df['Type'] = df['subtitles'].apply(lambda x: 'Invalid' if type(x) == float else 'Valid')
    df = df[df['Type'] == 'Valid']
    df['Type'] = df['titleUrl'].apply(lambda x: 'Invalid' if type(x) == float else 'Valid')
    df = df[df['Type'] == 'Valid']
    df['Type'] = df.loc[:, 'titleUrl'].apply(lambda x: 'Video' if len(x) == 43 else 'Post')
    df = df[df['Type'] == 'Video']
    df['channel'] = df.loc[:, 'subtitles'].apply(lambda x: x[0]['name'])
    df['channelId'] = df.loc[:, 'subtitles'].apply(lambda x: x[0]['url'][32:])
    df['video_id'] = df.loc[:, 'titleUrl'].apply(lambda x: x[32:])
    df.drop(columns=['subtitles', 'titleUrl', 'Type', 'details'], axis=1, inplace=True)
    df['time'] = pd.to_datetime(df['time'], format='mixed')
    df['day'] = df['time'].dt.day
    df['month'] = df['time'].dt.month_name()
    df['day_of_week'] = df['time'].dt.day_name()
    df['year'] = df['time'].dt.year
    df = df[df['year'] == 2024]
    
    return df

# Get video details from YouTube API
def get_video_details(video_ids, api_key):
    # Initialize variables
    details = {'genre': [], 'duration': [], 'video_id': []}
    base_url = "https://www.googleapis.com/youtube/v3/videos"
    
    # Loop through video IDs in chunks of 50
    for i in range(0, len(video_ids), 50):
        chunk = video_ids[i:i+50]
        params = {
            'part': 'snippet,topicDetails,contentDetails',
            'id': ','.join(chunk),
            'key': api_key
        }
        response = requests.get(base_url, params=params)
        
        # Check if response is successful
        if response.status_code == 200:
            data = response.json().get('items', [])
            
            # Loop through each video
            for video in data:
                video_id = video['id']
                topics = video.get('topicDetails', {}).get('topicCategories', [])
                duration_iso = video.get('contentDetails', {}).get('duration', 'PT0S')
                
                # Assign genre based on topics
                video_genre = 'Other'
                for topic in topics:
                    if topic in topic_genre_mapping:
                        video_genre = topic_genre_mapping[topic]
                        break  # Use the first matched genre
                
                # Convert ISO duration to seconds
                duration_seconds = int(isodate.parse_duration(duration_iso).total_seconds())
                
                details['genre'].append(video_genre)
                details['duration'].append(duration_seconds)
                details['video_id'].append(video_id)
        
        else:
            print(f"Error: {response.status_code}, {response.text}")
    
    return details

# Main function
def main():
    # Upload file
    uploaded_file = st.file_uploader("Upload watch-history.json", type=["json"])
    
    # Check if file is uploaded
    if uploaded_file is not None:
        # Load data
        df = load_data(uploaded_file)
        
        # Get video details
        video_ids = df['video_id'].sample(n=1000).tolist()
        list_genres = get_video_details(video_ids, st.secrets['key'])
        df_genres = pd.DataFrame(list_genres)
        
        # Display data
        st.write("## Here's a summary of your YouTube activity in 2024 ")
        st.write(f'#### You watched a total of **{df.shape[0]}** videos this year.')
        st.write("##### _Thats a lot of content!_")
        
        # Display top channels
        st.header('Lets see who you watched the most')
        st.write('### At number one we have,')
        url = f'https://www.googleapis.com/youtube/v3/channels?part=snippet&id={df["channelId"].iloc[0]}&key={st.secrets["key"]}'
        response = requests.get(url).json()
        thumbnail_url = response['items'][0]['snippet']['thumbnails']['default']['url']
        col1, col2 = st.columns([1, 5])
        with col2:
            col4, col5 = st.columns([1, 5])
            with col4:
                st.image(thumbnail_url, width=50)
            with col5:
                st.write(f'### **{df["channel"].iloc[0]}**')
                st.write(f'### _with a total of ___{df["channel"].value_counts().iloc[0]}___ videos watched_.')
        
        # Display top videos
        st.write('#### While its not a competition, here are the top 10 channels you watched this year:')
        for i in range(10):
            url = f'https://www.googleapis.com/youtube/v3/channels?part=snippet&id={df["channelId"].iloc[i]}&key={st.secrets["key"]}'
            response = requests.get(url).json()
            thumbnail_url = response['items'][0]['snippet']['thumbnails']['default']['url']
            col4, col5 = st.columns([1, 10])
            with col4:
                st.image(thumbnail_url, width=40)
            with col5:
                st.write(f'#### **{df["channel"].iloc[i]}** ') 
                st.write(f'##### _with a total of ___{df["channel"].value_counts().iloc[i]}___ videos watched_.')
            st.write('')
        
        # Display genre analysis
        st.header('Now lets do a genre wise analysis')
        col1, col2 = st.columns([1, 1])
        with col1:
            st.write('#### With Shorts')
            plost.pie_chart(
                data=df_genres,
                theta='genre',
                color='genre'
            )
        with col2:
            st.write('#### Without Shorts')
            plost.pie_chart(
                data=df_genres[df_genres['duration'] > 100],
                theta='genre',
                color='genre'
            )
        
        # Display video details
        st.write(f'#### _You watched a lot of {df_genres["genre"].value_counts().index[0]} content overall, and when it comes to long-form content, it was mostly {df_genres[df_genres["duration"] > 100]["genre"].value_counts().index[0]}_')
    
    else:
        st.write('### Please upload your watch-history.json file to get started!')
        st.write('#### _Not sure how to download?_')
        st.write('### Step 1: Go to [Google Takeout](https://takeout.google.com/u/2/)')

if __name__ == "__main__":
    main()