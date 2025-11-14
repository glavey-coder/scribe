# youtube-search

This project is a front-end application designed to capture search keywords for searching YouTube videos. It allows users to enter keywords and view the search results in a user-friendly interface.

## Features

- **Search Bar**: Users can input keywords to search for YouTube videos.
- **Search Results**: Displays a list of videos based on the search query.
- **Video Cards**: Each video is represented with its title, thumbnail, and relevant information.

## Project Structure

```
youtube-search
├── src
│   ├── components
│   │   ├── SearchBar.tsx
│   │   ├── SearchResults.tsx
│   │   └── VideoCard.tsx
│   ├── services
│   │   └── youtubeApi.ts
│   ├── types
│   │   └── index.ts
│   ├── App.tsx
│   └── index.tsx
├── public
│   └── index.html
├── package.json
├── tsconfig.json
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd youtube-search
   ```
3. Install dependencies:
   ```
   npm install
   ```

## Usage

To start the application, run:
```
npm start
```

This will launch the application in your default web browser.

## License

This project is licensed under the MIT License.