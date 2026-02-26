#!/usr/bin/env python
# -*- encoding: utf-8 -*-

# USAGE:
#   python hw2_part1.py music-small.db

import sys
import sqlite3


# The database file should be given as the first argument on the command line
# Please do not hard code the database file!
db_file = sys.argv[1]

# We connect to the database using 
with sqlite3.connect(db_file) as conn:
    # This query counts the number of artists who became active in 1990
    year = (1990,)
    for row in conn.execute('SELECT count(*) FROM artist WHERE artist_active_year_begin=?', year):
        # Since there is no grouping here, the aggregation is over all rows
        # and there will only be one output row from the query, which we can
        # print as follows:
        print('Tracks from {}: {}'.format(year[0], row[0]))
        
        # The [0] bits here tell us to pull the first column out of the 'year' tuple
        # and query results, respectively.

    # ADD YOUR CODE STARTING HERE
    
    # Question 1
    print('Question 1:')

    print('Tracks with a lyricist whose name begins with "W":')

    query1 = "SELECT id, track_title FROM track WHERE track_lyricist like 'w%'"

    for row in conn.execute(query1):
        print(row)
        
    print('---')
    
    # Question 2
    print('Question 2:')

    print('Possible values of track.track_explicit field (including NULL):')
    
    query2 = "SELECT DISTINCT track_explicit FROM track"

    for row in conn.execute(query2):
        print(row)
    
    print('---')
    
    # Question 3
    print('Question 3:')

    query3 = 'SELECT  id, track_title  FROM track ORDER BY track_listens DESC LIMIT 1'

    for row in conn.execute(query3):
        print(f'Track id and title with the most listens:', row)

        
    print('---')
    
    # Question 4
    print('Question 4:')

    query4 = 'SELECT count(*) FROM artist WHERE artist_related_projects IS NOT NULL'

    for row in conn.execute(query4):
        print('# of artists with related projects:', row[0])
        
    print('---')
    
    # Question 5
    print('Question 5:')

    language_code_count = 4
    query5 = """
SELECT track_language_code,
       Count(*) AS total_language_code
FROM   track
WHERE  track_language_code IS NOT NULL
GROUP  BY track_language_code
HAVING total_language_code = 4 
"""

    print(f'Non-null language codes with {language_code_count} tracks:')

    for row in conn.execute(query5):
        print(row[0])
    
    print('---')
    
    # Question 6
    print('Question 6:')

    query6 = """
SELECT Count(*)
FROM   track t
       INNER JOIN artist a
               ON t.artist_id = a.id
WHERE  a.artist_active_year_begin >= 1990
       AND a.artist_active_year_end >= a.artist_active_year_begin
       AND a.artist_active_year_end <= 1999 
"""    

    for row in conn.execute(query6):
        print('# of tracks by artists active only in the 90s:', row[0])
    
    print('---')
    
    # Question 7
    print('Question 7:')
    
    query7 = """
SELECT ar.artist_name
FROM   track t
       INNER JOIN album al
               ON t.album_id = al.id
       INNER JOIN artist ar
               ON t.artist_id = ar.id
GROUP  BY ar.id
ORDER  BY Count(DISTINCT( al.album_producer )) DESC
LIMIT  3
    """

    print('Three artists having worked with most album producers:')
    
    for row in conn.execute(query7):
        print(row[0])

    print('---')

    
    # Question 8
    print('Question 8:')
    
    query8 = """
SELECT t.id,
       t.track_title,
       ar.artist_name
FROM   track t
       INNER JOIN album al
               ON t.album_id = al.id
       LEFT JOIN artist ar
              ON t.artist_id = ar.id
ORDER  BY Abs(al.album_listens - t.track_listens) DESC
LIMIT  1 
    """

    for row in conn.execute(query8):
        print('Track with the largest difference between # of album listens vs. track listens:', row)
    
    print('---')
