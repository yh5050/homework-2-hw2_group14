# Homework 1 results

Your name: Jeffrey Gordon (jg5837), Ishan Malik (im2854), Yihe Huang (yh5050)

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
('Ars Sonor',)
('U Can Unlearn Guitar',)
('Disco Missile',)

8. Track with the largest difference between # of album listens vs. track listens: (76008, 'JessicaBD', 'Cody Goss')

## Part 2

- Execution time before optimization:
Mean time: 0.044 [seconds/query]
Best time: 0.009 [seconds/query]

- Execution time after optimization:
Mean time: 0.038 [seconds/query]
Best time   : 0.008 [seconds/query]

- Briefly describe how you optimized for this query:
We added two different indices to the database. The first index is on `album(id)`. We chose to add this index because we noticed that the album table does not have an explicitly specified primary key. Therefore, without an index, a full table scan will occur during the INNER JOIN operation. Alone, this index helped to improve the query time significantly. In addition, we added a joint index to the `track` table for the `artist_id` and `album_id` columns. This is because the double join from `artist` -> `track` -> `album` is quite computationally expensive. Since `track` is the table with the foreign key for both joins, indexing both of these columns helps speed up the query further.

- Did you try anything other approaches?  How did they compare to your final answer?
Yes, we tried many different approaches, such as creating indices on `track(artist_id)`, `track(album_id)` and `album(id, album_listens)`. However, none of these approaches improved the performance at all. When analyzing the dataset and the query, we found that the indices might have improved performance if the database were very large. However, in our case, the dataset is too small for this approach to have a measureable impact. The database in our case can easily fit into the memory cache, so the added overhead of traversing these indices did not make any significant improvment.