import sqlite3


def get_recommendations(song_id):
    #connect to the database 
    dbconnect = sqlite3.connect("music_recs.db")
    curs = dbconnect.cursor()
    #we write the sql query 
    #this query, we select a song from the recommendations table where the original song id 
    #is equal to the paramter song id
    query = """
    SELECT r.recommended_song_id, s.title, s.artist, r.similarity_score
    FROM Song_recommendations r
    JOIN Songs s ON r.recommended_song_id = s.song_id
    WHERE r.original_song_id = ?; 
    """
    #then execute it with the paramater "song_id"
    curs.execute(query, (song_id,))

    output = curs.fetchall()
    dbconnect.close()

    return output

def add_to_favorites(user_id, song_id):

    dbconnect = sqlite3.connect("music_recs.db")
    curs = dbconnect.cursor()
    query = """
            INSERT INTO Favorites (user_id, song_id)
            VALUES (?, ?);
        """
    # simple insert query 
    try:
        curs.execute(query, (user_id, song_id))
        curs.commit()
        print("Song favourited.")
    except sqlite3.IntegrityError:
        #check if their is a error 
        print("Error.")
    finally:
        curs.close()

def remove_from_favorites(user_id, song_id):
    dbconnect = sqlite3.connect("music_recs.db")
    curs = dbconnect.cursor()
    query = """
        DELETE FROM Favorites
        WHERE user_id = ? AND song_id = ?;
    """
    #simple delete query 
    curs.execute(query, (user_id, song_id))
    dbconnect.commit()
    dbconnect.close()
    print("Song unfavourited.")


def view_favorites(user_id):
    dbconnect = sqlite3.connect("music_recs.db")
    curs = dbconnect.cursor()
    #selecting the favourite songs of the user, by finding the favourited songs with that id 
    query = """
    SELECT f.song_id, s.title, s.artist
    FROM Favorites f
    JOIN Songs s ON f.song_id = s.song_id
    WHERE f.user_id = ?;
    """
    curs.execute(query, (user_id,))
    output = curs.fetchall()
    dbconnect.close()

    return output

def view_playlist(playlist_id):
    dbconnect = sqlite3.connect("music_recs.db")
    curs = dbconnect.cursor()
    #displays the songs of a playlist, by selecting the songs that have the playlist id attached 
    query = """
    SELECT ps.song_id, s.title, s.artist
    FROM Playlist_Songs ps
    JOIN Songs s ON ps.song_id = s.song_id
    WHERE ps.playlist_id = ?;
    """
    curs.execute(query, (playlist_id,))
    output = curs.fetchall()
    dbconnect.close()

    return output


def add_song_to_playlist(playlist_id, song_id):
    dbconnect = sqlite3.connect("music_recs.db")
    curs = dbconnect.cursor()
    # insert the playlist id and song id into playlist songs 
    query = """
    INSERT INTO Playlist_Songs (playlist_id, song_id)
    VALUES (?, ?);
    """
    try:
        curs.execute(query, (playlist_id, song_id))
        dbconnect.commit()
        print("Song added to playlist successfully.")
        #integrity errors are caught, to deter things like foreign keys not being correct
    except sqlite3.IntegrityError as e:
        print("Error:", e)
    finally:
        dbconnect.close()


def create_playlist(user_id, name):
    dbconnect = sqlite3.connect("music_recs.db")
    curs = dbconnect.cursor()

    query = """
    INSERT INTO Playlists (user_id, name)
    VALUES (?, ?);
    """
    curs.execute(query, (user_id, name))
    dbconnect.commit()
    print("Playlist created.")
    dbconnect.close()


def delete_playlist(playlist_id):
    dbconnect = sqlite3.connect("music_recs.db")
    curs = dbconnect.cursor()

    query = """
    DELETE FROM Playlists
    WHERE playlist_id = ?;
    """
    curs.execute(query, (playlist_id,))
    dbconnect.commit()
    print("Playlist deleted.")
    dbconnect.close()


def main():
    #create a menu 
    print("Music Recommendation Database")
    while True:
        print("\n1. Get Recommendations")
        print("2. View Playlist")
        print("3. Add Song to Playlist")
        print("4. Create New Playlist")
        print("5. Delete Playlist")
        print("6. View Favorite Songs") 
        print("7. Add Song to Favorites")
        print("8. Remove Song from Favourites")
        print("9. Exit")
        choice = input("Enter a value: ")
        #each option has different code 
        if choice == "1":
            #take input and run it through the get_recommendations method 
            song_id = int(input("Enter the song ID for recommendations: "))
            recommendations = get_recommendations(song_id)
            print("\nRecommended Songs:")
            #we cycle through every recommended song and output them
            for rec in recommendations:
                print(f"Song ID: {rec[0]}, Title: {rec[1]}, Artist: {rec[2]}, Similarity: {rec[3]}")

        elif choice == "2":

            playlist_id = int(input("Enter the playlist ID: "))
            playlist = view_playlist(playlist_id)
            print("\nPlaylist Songs:")
            #cycle through each song in the playlist and print them 
            for song in playlist:
                print(f"Song ID: {song[0]}, Title: {song[1]}, Artist: {song[2]}")

        elif choice == "3":

            playlist_id = int(input("Enter the playlist ID: "))
            song_id = int(input("Enter the song ID: "))
            add_song_to_playlist(playlist_id, song_id)

        elif choice == "4":

            user_id = int(input("Enter your user ID: "))
            name = input("Enter the playlist name: ")
            create_playlist(user_id, name)

        elif choice == "5":
            playlist_id = int(input("Enter the playlist ID: "))
            delete_playlist(playlist_id)

        elif choice == "6":
            user_id = int(input("Enter your user ID: "))
            favorites = view_favorites(user_id)
            print("\n Favorited Songs:")
            #cycle through fav
            for song in favorites:
                print(f"Song ID: {song[0]}, Title: {song[1]}, Artist: {song[2]}")

        elif choice == "7":
            user_id = int(input("Enter your user ID: "))
            song_id = int(input("Enter the song ID to favorite: "))
            add_to_favorites(user_id, song_id)

        elif choice == "8":
            user_id = int(input("Enter your user ID: "))
            song_id = int(input("Enter the song ID to remove from favorites: "))
            remove_from_favorites(user_id, song_id)

        elif choice == "9":
            break
        else:
            print("Choose again. ")


if __name__ == "__main__":
    main()
