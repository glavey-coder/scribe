// This file defines TypeScript interfaces for video data and API responses.

export interface Video {
    id: string;
    title: string;
    thumbnail: string;
    description: string;
    channelTitle: string;
    publishedAt: string;
}

export interface SearchResponse {
    items: Video[];
    nextPageToken?: string;
}