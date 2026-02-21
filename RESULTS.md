# Homework 1 results

Your name: Jeffrey Gordon (jg5837)

## Part 1
Paste the results of your queries for each question given in the README below:

1. Tracks with a lyricist whose name begins with "W":
(22344, 'Outburst')
(66084, 'Got My Modem Working')
(66096, 'Mistress Song')

2. Possible values of track.track_explicit field (including NULL):
(None,)
('Radio-Safe',)
('Radio-Unsafe',)
('Adults-Only',)

3. Track id and title with the most listens: (62460, 'Siesta')

4. Number of artists with related projects: 453

5. Non-null language codes with 4 tracks:
de
ru

6. Number of tracks by artists active only in the 90s: 34

7. Three artists having worked with most album producers:
Ars Sonor
U Can Unlearn Guitar
Disco Missile

8. Track with the largest difference between # of album listens vs. track listens: (76008, 'JessicaBD', 'Cody Goss')

## Part 2

- Execution time before optimization:
Mean time: 0.035 [seconds/query]
Best time: 0.007 [seconds/query]

- Execution time after optimization:
Mean time: 0.031 [seconds/query]
Best time   : 0.006 [seconds/query]

- Briefly describe how you optimized for this query:
We added a joint index to the `track` table for the `artist_id` and `album_id` columns. This is because the double join from `artist` -> `track` -> `album` is quite expensive. Since `track` is the table with the foreign key for both joins (i.e. `artist` and `album` are joined on their primary keys, which are already indexed), indexing both of these foreign keys helps speed up the query.

- Did you try anything other approaches?  How did they compare to your final answer?
Yes, we tried many other approaches, including individual indices on the foreign keys in `track`, multiple (but still separate) indices on the foreign keys in `track`, and even an index on `album(album_listens)`. None of these approaches made a practical difference on the query's runtime. Theoretically, these may have made some small performance improvement, but with the small database size here, only the `track(artist_id, album_id)` index made a measurable impact on performance.




No optimization:
Mean time: 0.035 [seconds/query]
Best time: 0.007 [seconds/query]

track(artist_id) only:
Mean time: 0.035 [seconds/query]
Best time   : 0.007 [seconds/query]

track(album_id) only:
Mean time: 0.035 [seconds/query]
Best time   : 0.007 [seconds/query]

track(artist_id), track(album_id):
Mean time: 0.035 [seconds/query]
Best time   : 0.007 [seconds/query]

track(artist_id, album_id):
Mean time: 0.031 [seconds/query]
Best time   : 0.006 [seconds/query]

track(album_id, artist_id):
Mean time: 0.031 [seconds/query]
Best time   : 0.006 [seconds/query]

album(album_listens):
Mean time: 0.035 [seconds/query]
Best time   : 0.007 [seconds/query]

track(artist_id, album_id)
album(album_listens):
Mean time: 0.031 [seconds/query]
Best time   : 0.006 [seconds/query]
