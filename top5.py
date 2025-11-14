import requests
from openpyxl import Workbook
import json
from datetime import timedelta
import re

def parse_duration(duration):
    # Convert YouTube duration format (PT1H2M3S) to readable format
    match = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', duration)
    if not match:
        return 'N/A'
    
    hours, minutes, seconds = match.groups()
    time_dict = {
        'hours': int(hours) if hours else 0,
        'minutes': int(minutes) if minutes else 0,
        'seconds': int(seconds) if seconds else 0
    }
    
    td = timedelta(**time_dict)
    if time_dict['hours'] > 0:
        return f"{int(td.total_seconds() // 3600)}:{int((td.total_seconds() % 3600) // 60):02d}:{int(td.total_seconds() % 60):02d}"
    else:
        return f"{int((td.total_seconds() % 3600) // 60):02d}:{int(td.total_seconds() % 60):02d}"

def format_view_count(views):
    views = int(views)
    if views >= 1000000:
        return f"{views/1000000:.1f}M views"
    elif views >= 1000:
        return f"{views/1000:.1f}K views"
    else:
        return f"{views} views"

def search_youtube_and_save_top5(api_key=None):
    # Search YouTube for kombucha and green tea videos using YouTube Data API
    if api_key is None:
        api_key = input("Please enter your YouTube API key: ")
    search_query = "kombucha, green tea"
    
    # First API call: Search for videos
    search_url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={search_query}&type=video&maxResults=5&key={api_key}"
    search_response = requests.get(search_url)
    
    # Extract information about the top 5 videos
    top5_videos = []
    if search_response.status_code == 200:
        search_data = search_response.json()
        video_ids = [item['id']['videoId'] for item in search_data.get('items', [])]
        
        # Second API call: Get video details (duration and views)
        if video_ids:
            details_url = f"https://www.googleapis.com/youtube/v3/videos?part=contentDetails,statistics&id={','.join(video_ids)}&key={api_key}"
            details_response = requests.get(details_url)
            
            if details_response.status_code == 200:
                details_data = details_response.json()
                video_details = {item['id']: item for item in details_data.get('items', [])}
                
                for item in search_data.get('items', []):
                    video_id = item['id']['videoId']
                    details = video_details.get(video_id, {})
                    
                    video_info = {
                        'Title': item['snippet']['title'],
                        'Link': f'https://www.youtube.com/watch?v={video_id}',
                        'Duration': parse_duration(details.get('contentDetails', {}).get('duration', 'PT0S')),
                        'Views': format_view_count(details.get('statistics', {}).get('viewCount', '0'))
                    }
        top5_videos.append(video_info)

    # Save the information in an Excel file
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(['Title', 'Link', 'Duration', 'Views'])

    for video_info in top5_videos:
        sheet.append([video_info['Title'], video_info['Link'], video_info['Duration'], video_info['Views']])

    workbook.save('top5.xlsx')

if __name__ == "__main__":
    search_youtube_and_save_top5()
    print("Top 5 kombucha and green tea videos saved in 'top5.xlsx'")
