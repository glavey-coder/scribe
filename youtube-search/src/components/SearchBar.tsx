import React, { useState } from 'react';

const SearchBar: React.FC<{ onSearch: (keywords: string) => void }> = ({ onSearch }) => {
    const [keywords, setKeywords] = useState('');

    const handleSearch = () => {
        onSearch(keywords);
        setKeywords('');
    };

    return (
        <div>
            <input
                type="text"
                value={keywords}
                onChange={(e) => setKeywords(e.target.value)}
                placeholder="Search YouTube..."
            />
            <button onClick={handleSearch}>Search</button>
        </div>
    );
};

export default SearchBar;