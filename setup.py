import sqlite3

def setup_database():
    dbconnect = sqlite3.connect("music_recs.db")
    curs = dbconnect.cursor()

    # I drop all the tables first, for a clean "slate" in case that there is already 
    # is a music_recs.db
    curs.executescript("""
        DROP TABLE IF EXISTS Users;
        DROP TABLE IF EXISTS Songs;
        DROP TABLE IF EXISTS Song_Features;
        DROP TABLE IF EXISTS Playlists;
        DROP TABLE IF EXISTS Playlist_Songs;
        DROP TABLE IF EXISTS Favorites;
        DROP TABLE IF EXISTS Recommendations;
    """)

    # I create the database 
    curs.executescript("""
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            email TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS Songs (
            song_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            artist TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS Song_Features (
            feature_id INTEGER PRIMARY KEY,
            song_id INTEGER NOT NULL,
            tempo REAL NOT NULL,
            key TEXT NOT NULL,
            duration REAL NOT NULL,
            genre TEXT NOT NULL,
            FOREIGN KEY (song_id) REFERENCES Songs (song_id)
        );

        CREATE TABLE IF NOT EXISTS Playlists (
            playlist_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES Users (user_id)
        );

        CREATE TABLE IF NOT EXISTS Playlist_Songs (
            playlist_id INTEGER NOT NULL,
            song_id INTEGER NOT NULL,
            PRIMARY KEY (playlist_id, song_id),
            FOREIGN KEY (playlist_id) REFERENCES Playlists (playlist_id),
            FOREIGN KEY (song_id) REFERENCES Songs (song_id)
        );

        CREATE TABLE IF NOT EXISTS Favorites (
            fav_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            song_id INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES Users (user_id),
            FOREIGN KEY (song_id) REFERENCES Songs (song_id)
        );

        CREATE TABLE IF NOT EXISTS Song_recommendations (
            recommendation_id INTEGER PRIMARY KEY,
            original_song_id INTEGER NOT NULL,
            recommended_song_id INTEGER NOT NULL,
            similarity_score REAL NOT NULL,
            FOREIGN KEY (original_song_id) REFERENCES Songs (song_id),
            FOREIGN KEY (recommended_song_id) REFERENCES Songs (song_id)
        );
    """)

    # Inserting sample data
    curs.executescript("""
        INSERT INTO Users (user_id, username, email) VALUES
        (1, 'Alice', 'alice@example.com'),
        (2, 'Bob', 'bob@example.com');

        INSERT INTO Songs (song_id, title, artist) VALUES
        (1, 'Song A', 'Artist 1'),
        (2, 'Song B', 'Artist 2'),
        (3, 'Song C', 'Artist 3');

        INSERT INTO Song_Features (feature_id, song_id, tempo, key, duration, genre) VALUES
        (1, 1, 120, 'C', 3.5, 'Pop'),
        (2, 2, 130, 'D', 4.0, 'Rock'),
        (3, 3, 115, 'E', 3.0, 'Jazz');

        INSERT INTO Playlists (playlist_id, user_id, name) VALUES
        (1, 1, 'Favorites'),
        (2, 2, 'Rock Collection');

        INSERT INTO Playlist_Songs (playlist_id, song_id) VALUES
        (1, 1),
        (1, 2),
        (2, 2),
        (2, 3);

        INSERT INTO Favorites (fav_id, user_id, song_id) VALUES
        (1, 1, 1),
        (2, 1, 2);

        INSERT INTO Recommendations (recommendation_id, original_song_id, recommended_song_id, similarity_score) VALUES
        (1, 1, 2, 0.9),
        (2, 1, 3, 0.8);
    """)
    dbconnect.commit()
    dbconnect.close()


if __name__ == "__main__":
    # creating the database
    setup_database()
