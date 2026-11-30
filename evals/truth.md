## Q1: Who was my top 10 artists of all time, by hours?

**Answer:**
| artist             |   hours |
|:-------------------|--------:|
| Pritam             |    42   |
| Amit Trivedi       |    21.9 |
| Anuv Jain          |    19.7 |
| Vishal-Shekhar     |    18.8 |
| Prateek Kuhad      |    18.5 |
| A.R. Rahman        |    15.6 |
| Shankar-Ehsaan-Loy |    14.6 |
| Arijit Singh       |    12.1 |
| Shankar Mahadevan  |    11.6 |
| Vishal Dadlani     |    10.8 |

**Verified:** ✅ matches my memory 

**SQL:**
```sql
SELECT artist, ROUND(SUM(ms_played) / 3.6e6, 1) AS hours
FROM plays
GROUP BY artist
ORDER BY hours DESC
LIMIT 10
```


## Q2: Who was my #1 artist each year?

**Answer:**
|   year | artist                 |   hours |   rank |
|-------:|:-----------------------|--------:|-------:|
|   2020 | Dave Malloy            |     0.9 |      1 |
|   2020 | Javed Ali              |     0.9 |      2 |
|   2020 | Prateek Kuhad          |     0.6 |      3 |
|   2020 | Taylor Swift           |     0.4 |      4 |
|   2020 | A.R. Rahman            |     0.4 |      5 |
|   2020 | Avicii                 |     0.3 |      6 |
|   2020 | Shankar-Ehsaan-Loy     |     0.3 |      7 |
|   2020 | Ed Sheeran             |     0.3 |      8 |
|   2020 | Martin Garrix          |     0.3 |      9 |
|   2020 | The Chainsmokers       |     0.3 |     10 |
|   2021 | Pritam                 |    10.7 |      1 |
|   2021 | Prateek Kuhad          |     7.4 |      2 |
|   2021 | Vishal-Shekhar         |     4.3 |      3 |
|   2021 | Amit Trivedi           |     4.3 |      4 |
|   2021 | Shankar-Ehsaan-Loy     |     3.4 |      5 |
|   2021 | A.R. Rahman            |     3.1 |      6 |
|   2021 | Arijit Singh           |     3.1 |      7 |
|   2021 | Vishal Dadlani         |     3   |      8 |
|   2021 | Benny Dayal            |     2.6 |      9 |
|   2021 | Shankar Mahadevan      |     1.7 |     10 |
|   2022 | Pritam                 |    10   |      1 |
|   2022 | Amit Trivedi           |     7.4 |      2 |
|   2022 | Prateek Kuhad          |     4.6 |      3 |
|   2022 | Shankar-Ehsaan-Loy     |     4.1 |      4 |
|   2022 | Arijit Singh           |     3.8 |      5 |
|   2022 | Vishal Dadlani         |     3.6 |      6 |
|   2022 | Shankar Mahadevan      |     3.3 |      7 |
|   2022 | Benny Dayal            |     2.9 |      8 |
|   2022 | A.R. Rahman            |     2.9 |      9 |
|   2022 | Vishal-Shekhar         |     2.4 |     10 |
|   2023 | Anuv Jain              |     3.8 |      1 |
|   2023 | Pritam                 |     3.5 |      2 |
|   2023 | Amit Trivedi           |     2.7 |      3 |
|   2023 | Vishal Dadlani         |     1.7 |      4 |
|   2023 | A.R. Rahman            |     1.4 |      5 |
|   2023 | Prateek Kuhad          |     1.4 |      6 |
|   2023 | Shankar-Ehsaan-Loy     |     1.4 |      7 |
|   2023 | Shankar Mahadevan      |     0.9 |      8 |
|   2023 | Arijit Singh           |     0.9 |      9 |
|   2023 | The Chainsmokers       |     0.8 |     10 |
|   2024 | Shankar Mahadevan      |     2.4 |      1 |
|   2024 | The Local Train        |     2   |      2 |
|   2024 | Pritam                 |     1.8 |      3 |
|   2024 | Amit Trivedi           |     1.8 |      4 |
|   2024 | A.R. Rahman            |     1.4 |      5 |
|   2024 | Agam Aggarwal          |     1.2 |      6 |
|   2024 | Vishal Dadlani         |     1   |      7 |
|   2024 | Anuv Jain              |     1   |      8 |
|   2024 | Atif Aslam             |     1   |      9 |
|   2024 | Shankar-Ehsaan-Loy     |     1   |     10 |
|   2025 | Anuv Jain              |     8.4 |      1 |
|   2025 | Pritam                 |     7.9 |      2 |
|   2025 | Vishal-Shekhar         |     5.1 |      3 |
|   2025 | A.R. Rahman            |     3.5 |      4 |
|   2025 | Amit Trivedi           |     2.8 |      5 |
|   2025 | Prateek Kuhad          |     2.4 |      6 |
|   2025 | Atif Aslam             |     2.2 |      7 |
|   2025 | Shankar Mahadevan      |     2   |      8 |
|   2025 | Shankar-Ehsaan-Loy     |     1.8 |      9 |
|   2025 | Arijit Singh           |     1.6 |     10 |
|   2026 | Pritam                 |     7.9 |      1 |
|   2026 | Vishal-Shekhar         |     5.8 |      2 |
|   2026 | Anuv Jain              |     4.8 |      3 |
|   2026 | Rishab Rikhiram Sharma |     3.3 |      4 |
|   2026 | Shaan                  |     3   |      5 |
|   2026 | Amit Trivedi           |     2.9 |      6 |
|   2026 | A.R. Rahman            |     2.9 |      7 |
|   2026 | Ritviz                 |     2.7 |      8 |
|   2026 | Shankar-Ehsaan-Loy     |     2.6 |      9 |
|   2026 | Sachin-Jigar           |     2.5 |     10 |
**Expected months:** all of each year
**Verified:** ✅ matches my memory 

**SQL:**
```sql
SELECT
    YEAR(played_at) AS year,
    artist,
    ROUND(SUM(ms_played) / 3.6e6, 1) AS hours,
    ROW_NUMBER() OVER (
        PARTITION BY YEAR(played_at)
        ORDER BY SUM(ms_played) DESC
    ) AS rank
FROM plays
GROUP BY year, artist
QUALIFY rank <= 10
ORDER BY year, rank
```

## Q3: Who was my top track for every month?

**Answer:**
| month   | track                                         | artist                 |   plays |   rank |
|:--------|:----------------------------------------------|:-----------------------|--------:|-------:|
| 2020-05 | Renegade Mastah                               | HI-LO                  |       1 |      1 |
| 2020-06 | Yummy                                         | Justin Bieber          |       2 |      1 |
| 2020-07 | Buddhu Sa Mann                                | Amaal Mallik           |       5 |      1 |
| 2020-08 | Arziyan                                       | Javed Ali              |       6 |      1 |
| 2020-09 | Android Love Song                             | Andrew R. Butler       |       5 |      1 |
| 2020-10 | Makhna                                        | Tanishk Bagchi         |       2 |      1 |
| 2020-12 | 34+35                                         | Ariana Grande          |       1 |      1 |
| 2021-01 | Buddhu Sa Mann                                | Amaal Mallik           |       4 |      1 |
| 2021-02 | Nachan Nu Jee Karda (From "Angrezi Medium")   | Romy                   |       2 |      1 |
| 2021-03 | Balam Pichkari                                | Pritam                 |       5 |      1 |
| 2021-04 | Balam Pichkari                                | Pritam                 |       5 |      1 |
| 2021-05 | Saansein                                      | Prateek Kuhad          |       5 |      1 |
| 2021-06 | Taarefon Se                                   | Amit Trivedi           |       5 |      1 |
| 2021-07 | Buddhu Sa Mann                                | Amaal Mallik           |       6 |      1 |
| 2021-08 | Kudi Nu Nachne De (From "Angrezi Medium")     | Vishal Dadlani         |       4 |      1 |
| 2021-09 | Weightless                                    | Marconi Union          |       6 |      1 |
| 2021-10 | Dil Hi Toh Hai                                | Pritam                 |       5 |      1 |
| 2021-11 | Haule Haule                                   | Salim–Sulaiman         |       4 |      1 |
| 2021-12 | fighter                                       | Prateek Kuhad          |       2 |      1 |
| 2022-01 | Pehli Baar                                    | Sukriti Kakar          |       4 |      1 |
| 2022-02 | Sooraj Dooba Hain (From "Roy")                | Arijit Singh           |       3 |      1 |
| 2022-03 | Wake Up Sid!                                  | Shankar-Ehsaan-Loy     |       5 |      1 |
| 2022-04 | Dil Dhadakne Do                               | Joi Barua              |       4 |      1 |
| 2022-05 | Roz Roz                                       | The Yellow Diary       |       6 |      1 |
| 2022-06 | Rangi Saari                                   | Kavita Seth            |       4 |      1 |
| 2022-07 | Chaand Baaliyan                               | Aditya A               |       3 |      1 |
| 2022-08 | Saansein                                      | Prateek Kuhad          |       3 |      1 |
| 2022-09 | Roz Roz                                       | The Yellow Diary       |       5 |      1 |
| 2022-10 | Naina Da Kya Kasoor                           | Amit Trivedi           |       5 |      1 |
| 2022-11 | Tu Hi Hai                                     | Amit Trivedi           |       3 |      1 |
| 2022-12 | Roz Roz                                       | The Yellow Diary       |       7 |      1 |
| 2023-01 | Alag Aasmaan                                  | Anuv Jain              |       3 |      1 |
| 2023-02 | Alag Aasmaan (Acoustic)                       | Anuv Jain              |       4 |      1 |
| 2023-03 | Dil Ke Dastakk                                | Karthik Rao            |       3 |      1 |
| 2023-04 | Adhoore                                       | Vishal Dadlani         |       2 |      1 |
| 2023-05 | Rangi Saari                                   | Kavita Seth            |       2 |      1 |
| 2023-06 | Tere Naina                                    | Shankar Mahadevan      |       2 |      1 |
| 2023-07 | KTMBK                                         | Zaeden                 |       2 |      1 |
| 2023-08 | Do Dil Mil Rahe Hai                           | Kumar Sanu             |       2 |      1 |
| 2023-09 | Heeriye (feat. Arijit Singh)                  | Jasleen Royal          |       2 |      1 |
| 2023-10 | Jugni                                         | Amit Trivedi           |       2 |      1 |
| 2023-11 | Kasoor                                        | Prateek Kuhad          |       1 |      1 |
| 2023-12 | Rangi Saari                                   | Kavita Seth            |       2 |      1 |
| 2024-01 | Mazey Mein                                    | When Chai Met Toast    |       1 |      1 |
| 2024-02 | Alag Aasmaan - Acoustic                       | Anuv Jain              |       1 |      1 |
| 2024-05 | Mitwa                                         | Shankar-Ehsaan-Loy     |       2 |      1 |
| 2024-06 | Chale Jaana Phir (Humko Tere Bina)            | Denny                  |       1 |      1 |
| 2024-08 | Maahi Ve                                      | A.R. Rahman            |       4 |      1 |
| 2024-09 | Shri Krishna Govind Hare Murari               | Simpal Kharel          |       2 |      1 |
| 2024-10 | Pal Behta Jaaye                               | Vismay Patel           |       8 |      1 |
| 2024-11 | Sarveshaam Svastir Bhavatu - Universal Prayer | Rajalakshmee Sanjay    |       3 |      1 |
| 2024-12 | Taare Zameen Par (From "Taare Zameen Par")    | Shankar Mahadevan      |       2 |      1 |
| 2025-01 | Adiyoginam Pranamamyaham                      | Sounds of Isha         |       3 |      1 |
| 2025-02 | Jo Tum Mere Ho                                | Anuv Jain              |       8 |      1 |
| 2025-03 | Voh                                           | Prateek Kuhad          |       2 |      1 |
| 2025-04 | Pal Behta Jaaye                               | Vismay Patel           |       2 |      1 |
| 2025-05 | Jhol                                          | Maanu                  |       2 |      1 |
| 2025-06 | O Sanam                                       | Lucky Ali              |       4 |      1 |
| 2025-07 | Disco Disco                                   | Sachin-Jigar           |       3 |      1 |
| 2025-08 | Husn                                          | Anuv Jain              |       8 |      1 |
| 2025-09 | Tumse Hi Tumse                                | Vishal-Shekhar         |       6 |      1 |
| 2025-10 | Finding Her                                   | Kushagra               |       5 |      1 |
| 2025-11 | Tujhko Jo Paaya - Instrumental                | ycid                   |       5 |      1 |
| 2025-12 | O Re Piya - Lofi Mix                          | Salim–Sulaiman         |       1 |      1 |
| 2026-01 | Aye Khuda                                     | Salim Merchant         |       4 |      1 |
| 2026-02 | Tumse Hi Tumse                                | Vishal-Shekhar         |       4 |      1 |
| 2026-03 | Abhi Kuch Dino Se                             | Pritam                 |       3 |      1 |
| 2026-04 | Sage                                          | Ritviz                 |       4 |      1 |
| 2026-05 | Ocean                                         | Anuv Jain              |       2 |      1 |
| 2026-06 | Pakeezah                                      | Gulraj Singh           |       3 |      1 |
| 2026-07 | Liggi                                         | Ritviz                 |       2 |      1 |
| 2026-08 | Offo                                          | Aditi Singh Sharma     |       2 |      1 |
| 2026-09 | Arz Kiya Hai | Coke Studio Bharat             | Anuv Jain              |       4 |      1 |
| 2026-10 | Tu Hain Toh (From "Mr. And Mrs. Mahi")        | Bunny                  |       3 |      1 |
| 2026-11 | The Burning Ghat                              | Rishab Rikhiram Sharma |       4 |      1 |

**Verified:** ✅ matches my memory 

**SQL:**
```sql
SELECT
    strftime(played_at, '%Y-%m') AS month,
    track,
    artist,
    COUNT(*) AS plays,
    ROW_NUMBER() OVER (
        PARTITION BY strftime(played_at, '%Y-%m')
        ORDER BY COUNT(*) DESC
    ) AS rank
FROM plays
WHERE counted
GROUP BY month, track, artist
QUALIFY rank = 1
ORDER BY month
```


## Q4: Who was my biggest one-month obsession in each year (one row per year)

**Answer:**
|   year | month   | track                   | artist           |   plays |
|-------:|:--------|:------------------------|:-----------------|--------:|
|   2020 | 2020-08 | Arziyan                 | Javed Ali        |       6 |
|   2021 | 2021-07 | Buddhu Sa Mann          | Amaal Mallik     |       6 |
|   2022 | 2022-12 | Roz Roz                 | The Yellow Diary |       7 |
|   2023 | 2023-02 | Alag Aasmaan (Acoustic) | Anuv Jain        |       4 |
|   2024 | 2024-10 | Pal Behta Jaaye         | Vismay Patel     |       8 |
|   2025 | 2025-02 | Jo Tum Mere Ho          | Anuv Jain        |       8 |
|   2026 | 2026-01 | Aye Khuda               | Salim Merchant   |       4 |

**Verified:** ✅ matches my memory 

**SQL:**
```sql
WITH monthly AS (
    SELECT
        YEAR(played_at) AS year,
        strftime(played_at, '%Y-%m') AS month,
        track, artist,
        COUNT(*) AS plays
    FROM plays
    WHERE counted
    GROUP BY year, month, track, artist
)
SELECT *
FROM monthly
QUALIFY ROW_NUMBER() OVER (PARTITION BY year ORDER BY plays DESC) = 1
ORDER BY year
```


## Q5: When was the month I first played Pritam?

**Answer:**
| first_month   | first_play          | first_track   |
|:--------------|:--------------------|:--------------|
| 2020-06       | 2020-06-03 04:13:39 | Badtameez Dil |

**Verified:** ✅ matches my memory 

**SQL:**
```sql
SELECT
    strftime(MIN(played_at), '%Y-%m') AS first_month,
    MIN(played_at) AS first_play,
    arg_min(track, played_at) AS first_track
FROM plays
WHERE artist ILIKE '%pritam%'
  AND counted
```


## Q6: What was my most late-night month (midnight to 4am)?

**Answer:**
| month   |   total_plays |   late_night_plays |   late_night_pct |
|:--------|--------------:|-------------------:|-----------------:|
| 2020-06 |           110 |                109 |             99.1 |
| 2022-06 |           182 |                158 |             86.8 |
| 2022-02 |           215 |                172 |             80   |
| 2022-08 |           113 |                 86 |             76.1 |
| 2021-09 |           201 |                136 |             67.7 |
| 2025-04 |            84 |                 56 |             66.7 |
| 2026-08 |           137 |                 91 |             66.4 |
| 2024-09 |           129 |                 83 |             64.3 |
| 2025-06 |           147 |                 88 |             59.9 |
| 2025-03 |           116 |                 69 |             59.5 |
**Verified:** ✅ matches my memory 

**SQL:**
```sql
SELECT
    strftime(played_at, '%Y-%m') AS month,
    COUNT(*) AS total_plays,
    COUNT(*) FILTER (WHERE hour(played_at) BETWEEN 0 AND 4) AS late_night_plays,
    ROUND(100.0 * late_night_plays / total_plays, 1) AS late_night_pct
FROM plays
WHERE counted
GROUP BY month
HAVING total_plays >= 50
ORDER BY late_night_pct DESC
LIMIT 10
```


## Q7: When were the months I streamed from outside the US?

**Answer:**
| month   | country   |   plays | first_day           | last_day            |
|:--------|:----------|--------:|:--------------------|:--------------------|
| 2020-05 | IN        |      36 | 2020-05-30 00:00:00 | 2020-05-31 00:00:00 |
| 2020-06 | IN        |     156 | 2020-06-01 00:00:00 | 2020-06-23 00:00:00 |
| 2020-07 | IN        |     123 | 2020-07-02 00:00:00 | 2020-07-31 00:00:00 |
| 2020-07 | ZZ        |       6 | 2020-07-23 00:00:00 | 2020-07-23 00:00:00 |
| 2020-08 | ZZ        |      35 | 2020-08-17 00:00:00 | 2020-08-17 00:00:00 |
| 2020-08 | IN        |      25 | 2020-08-04 00:00:00 | 2020-08-26 00:00:00 |
| 2020-09 | IN        |      68 | 2020-09-01 00:00:00 | 2020-09-24 00:00:00 |
| 2020-10 | IN        |      43 | 2020-10-04 00:00:00 | 2020-10-20 00:00:00 |
| 2020-12 | IN        |       8 | 2020-12-25 00:00:00 | 2020-12-26 00:00:00 |
| 2021-01 | IN        |      33 | 2021-01-01 00:00:00 | 2021-01-01 00:00:00 |
| 2021-12 | IN        |      13 | 2021-12-21 00:00:00 | 2021-12-21 00:00:00 |
| 2022-01 | IN        |      22 | 2022-01-07 00:00:00 | 2022-01-07 00:00:00 |
| 2022-07 | IN        |      34 | 2022-07-30 00:00:00 | 2022-07-30 00:00:00 |
| 2022-08 | IN        |      15 | 2022-08-16 00:00:00 | 2022-08-16 00:00:00 |
| 2022-12 | IN        |     105 | 2022-12-28 00:00:00 | 2022-12-28 00:00:00 |
| 2023-01 | IN        |     147 | 2023-01-02 00:00:00 | 2023-01-19 00:00:00 |
| 2023-08 | IN        |      28 | 2023-08-13 00:00:00 | 2023-08-13 00:00:00 |
| 2023-12 | IN        |      14 | 2023-12-31 00:00:00 | 2023-12-31 00:00:00 |
| 2023-12 | DE        |       1 | 2023-12-31 00:00:00 | 2023-12-31 00:00:00 |
| 2024-01 | DE        |      17 | 2024-01-20 00:00:00 | 2024-01-20 00:00:00 |
| 2024-06 | IN        |       3 | 2024-06-16 00:00:00 | 2024-06-26 00:00:00 |
| 2024-08 | IN        |       2 | 2024-08-14 00:00:00 | 2024-08-27 00:00:00 |
| 2024-09 | IN        |      69 | 2024-09-18 00:00:00 | 2024-09-30 00:00:00 |
| 2024-10 | IN        |      85 | 2024-10-02 00:00:00 | 2024-10-30 00:00:00 |
| 2024-11 | IN        |      89 | 2024-11-06 00:00:00 | 2024-11-28 00:00:00 |
| 2024-12 | IN        |      16 | 2024-12-05 00:00:00 | 2024-12-24 00:00:00 |
| 2025-01 | IN        |     190 | 2025-01-07 00:00:00 | 2025-01-26 00:00:00 |
| 2025-02 | IN        |      59 | 2025-02-20 00:00:00 | 2025-02-25 00:00:00 |
| 2025-12 | IN        |      35 | 2025-12-04 00:00:00 | 2025-12-26 00:00:00 |
| 2026-01 | IN        |     163 | 2026-01-07 00:00:00 | 2026-01-28 00:00:00 |
| 2026-02 | IN        |      83 | 2026-02-02 00:00:00 | 2026-02-23 00:00:00 |
| 2026-03 | IN        |     144 | 2026-03-02 00:00:00 | 2026-03-25 00:00:00 |

**Verified:** ✅ matches my memory 

**SQL:**
```sql
SELECT
    strftime(played_at, '%Y-%m') AS month,
    country,
    COUNT(*) AS plays,
    MIN(played_at)::DATE AS first_day,
    MAX(played_at)::DATE AS last_day
FROM plays
WHERE country IS NOT NULL
  AND country <> 'US'
GROUP BY month, country
ORDER BY month, plays DESC
```


## Q8: Which are the 5 songs I've skipped most frequently?

**Answer:**
| track               | artist             |   skips |   total_plays |   skip_pct |
|:--------------------|:-------------------|--------:|--------------:|-----------:|
| Kal Ho Naa Ho - Sad | Shankar-Ehsaan-Loy |      14 |            14 |      100   |
| The Wakhra Song     | Navv Inder         |      12 |            12 |      100   |
| Bang Bang           | Benny Dayal        |      12 |            13 |       92.3 |
| Haan Main Galat     | Pritam             |       9 |            10 |       90   |
| Ocean               | Anuv Jain          |      14 |            16 |       87.5 |

**Verified:** ✅ matches my memory 

**SQL:**
```sql
SELECT
    track,
    artist,
    COUNT(*) FILTER (WHERE skipped OR NOT counted) AS skips,
    COUNT(*) AS total_plays,
    ROUND(100.0 * skips / total_plays, 1) AS skip_pct
FROM plays
GROUP BY track, artist
HAVING total_plays >= 10
ORDER BY skip_pct DESC
LIMIT 5
```


## Q9: When was the first time I heard Tumse Hi Tumse song?

**Answer:**
| track          | artist         | first_heard         | first_real_listen   |   total_plays | last_heard          |
|:---------------|:---------------|:--------------------|:--------------------|--------------:|:--------------------|
| Tumse Hi Tumse | Vishal-Shekhar | 2025-04-01 00:31:33 | 2025-07-04 18:28:51 |            25 | 2026-11-14 02:12:37 |


**Verified:** ✅ matches my memory 

**SQL:**
```sql
SELECT
    track,
    artist,
    MIN(played_at) AS first_heard,
    MIN(played_at) FILTER (WHERE counted) AS first_real_listen,
    COUNT(*) FILTER (WHERE counted) AS total_plays,
    MAX(played_at) AS last_heard
FROM plays
WHERE track ILIKE '%tumse hi tumse%' and artist like '%Vishal-Shekhar%'
GROUP BY track, artist
ORDER BY first_heard
```


## Q10: During what time buckets do I listen to music the most?

**Answer:**
| time_of_day              |   hours |   pct |
|:-------------------------|--------:|------:|
| 1. Morning (5am–12pm)    |    62.4 |  13.5 |
| 2. Afternoon (12–5pm)    |    62.3 |  13.5 |
| 3. Evening (5–10pm)      |   112.6 |  24.4 |
| 4. Late night (10pm–5am) |   224.7 |  48.6 |

**Verified:** ✅ matches my memory 

**SQL:**
```sql
SELECT
    CASE
        WHEN hour(played_at) BETWEEN 5 AND 11  THEN '1. Morning (5am–12pm)'
        WHEN hour(played_at) BETWEEN 12 AND 16 THEN '2. Afternoon (12–5pm)'
        WHEN hour(played_at) BETWEEN 17 AND 21 THEN '3. Evening (5–10pm)'
        ELSE '4. Late night (10pm–5am)'
    END AS time_of_day,
    ROUND(SUM(ms_played) / 3.6e6, 1) AS hours,
    ROUND(100.0 * SUM(ms_played) / SUM(SUM(ms_played)) OVER (), 1) AS pct
FROM plays
WHERE counted
GROUP BY time_of_day
ORDER BY time_of_day
```

