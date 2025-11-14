import React from 'react';
import { Video } from '../types';

interface SearchResultsProps {
    results: Video[];
}

const SearchResults: React.FC<SearchResultsProps> = ({ results }) => {
    return (
        <div>
            <h2>Search Results</h2>
            <ul>
                {results.map(video => (
                    <li key={video.id}>
                        <h3>{video.title}</h3>
                        <img src={video.thumbnail} alt={video.title} />
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default SearchResults;