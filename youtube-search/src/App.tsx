import React, { useState } from 'react';
import SearchBar from './components/SearchBar';
import SearchResults from './components/SearchResults';
import { Video } from './types';

const App: React.FC = () => {
    const [searchKeywords, setSearchKeywords] = useState<string>('');
    const [videos, setVideos] = useState<Video[]>([]);

    const handleSearch = (keywords: string) => {
        setSearchKeywords(keywords);
        // Call the YouTube API to fetch videos based on keywords
        // Update the videos state with the results
    };

    return (
        <div>
            <h1>YouTube Search</h1>
            <SearchBar onSearch={handleSearch} />
            <SearchResults videos={videos} />
        </div>
    );
};

export default App;