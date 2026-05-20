from db import run_update_query, run_query_select
print('-' * 100)
print('.1 הרץ 2 שאילתות לבחירתך מהתרגיל הקודם בפייטון, והדפס את התשובה למסך')
print('-' * 100)
answer = run_query_select("""
SELECT ew.song_name, sd.year,sd.language
FROM song_details sd
JOIN eurovision_winners ew on ew.year = sd.year
WHERE language like 'French'

""")
for i in answer:
    print(i)

print('-' * 100)
print('-' * 100)

# p.18 מה השיר עם הביצוע הכי קצר שהיה סולו? רמז: JOIN ומיון לפי אורך שיר בסדר עושה ואז
# pהשתמש ב - 1 LIMIT
answer2 = run_query_select("""
SELECT 
	ew.song_name,
	sd.year,
	sd.song_length_seconds 	as min_length,
	sd.solo_performance		as solo_performance
FROM song_details sd
INNER JOIN eurovision_winners ew on ew.year = sd.year
where solo_performance is True
ORDER by min_length limit 2
""")
for i in answer2:
    print(i)


print('-' * 100)
print('''הרץ שאילתת update בפייטון ובה עדכן את אורך השיר של נטע ברזילי משנת :2,018 
מ - 175 שניות ל- 180 שניות''')
print('-' * 100)

run_update_query(""" UPDATE song_details SET song_length_seconds = ? WHERE year = ?""", (180,2018))


answer3 = run_query_select("""
SELECT
    ew.song_name           as song_name,
    sd.year                as year,
    sd.song_length_seconds as song_length
FROM song_details sd
JOIN eurovision_winners ew on ew.year = sd.year
WHERE sd.year = 2018

""")
for i in answer3:
    print(i)