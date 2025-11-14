export const fetchVideos = async (keywords: string): Promise<SearchResponse> => {
    const apiKey = 'YOUR_YOUTUBE_API_KEY'; // Replace with your YouTube API key
    const response = await fetch(`https://www.googleapis.com/youtube/v3/search?part=snippet&q=${encodeURIComponent(keywords)}&key=${apiKey}`);
    
    if (!response.ok) {
        throw new Error('Failed to fetch videos');
    }

    const data: SearchResponse = await response.json();
    return data;
};