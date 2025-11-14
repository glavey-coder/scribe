import React from 'react';

interface VideoCardProps {
    title: string;
    thumbnail: string;
    description: string;
}

const VideoCard: React.FC<VideoCardProps> = ({ title, thumbnail, description }) => {
    return (
        <div className="video-card">
            <img src={thumbnail} alt={title} />
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
    );
};

export default VideoCard;