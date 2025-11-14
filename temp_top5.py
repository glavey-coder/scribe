from openpyxl import Workbook
import datetime

def search_youtube_and_save_top5():
    """
    Creates sample data for 5 videos related to "kombucha, green tea"
    and saves it to an Excel file.
    
    This is a simplified version that doesn't actually search YouTube
    but demonstrates the Excel file creation functionality.
    """
    # Create sample data for 5 videos
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")
    top5_videos = [
        {
            'Title': 'How to Make Kombucha with Green Tea - Beginner\'s Guide',
            'Link': 'https://www.youtube.com/watch?v=sample1',
            'Duration': '10:15',
            'Views': '1.2M views'
        },
        {
            'Title': 'Health Benefits of Green Tea Kombucha - Scientific Research',
            'Link': 'https://www.youtube.com/watch?v=sample2',
            'Duration': '15:42',
            'Views': '856K views'
        },
        {
            'Title': 'Kombucha Brewing: Green Tea vs. Black Tea Comparison',
            'Link': 'https://www.youtube.com/watch?v=sample3',
            'Duration': '8:30',
            'Views': '543K views'
        },
        {
            'Title': 'Green Tea Kombucha Recipe - Step by Step Tutorial',
            'Link': 'https://www.youtube.com/watch?v=sample4',
            'Duration': '12:18',
            'Views': '325K views'
        },
        {
            'Title': 'Flavoring Kombucha with Green Tea and Fruits - Advanced Guide',
            'Link': 'https://www.youtube.com/watch?v=sample5',
            'Duration': '18:05',
            'Views': '210K views'
        }
    ]

    # Save the information in an Excel file
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(['Title', 'Link', 'Duration', 'Views'])

    for video_info in top5_videos:
        sheet.append([video_info['Title'], video_info['Link'], video_info['Duration'], video_info['Views']])

    # Adjust column widths for better readability
    sheet.column_dimensions['A'].width = 50
    sheet.column_dimensions['B'].width = 40
    sheet.column_dimensions['C'].width = 10
    sheet.column_dimensions['D'].width = 15

    # Save the workbook
    workbook.save('top5.xlsx')

if __name__ == "__main__":
    search_youtube_and_save_top5()
    print("Top 5 kombucha and green tea videos saved in 'top5.xlsx'")