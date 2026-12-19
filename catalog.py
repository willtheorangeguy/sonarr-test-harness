from client import *
import sqlite3

db = sqlite3.connect('/config/'+APP+('3' if APP=='whisparr' else '')+'.db')
def add(table, **row):
    sql = f"INSERT INTO {table} ({','.join(row)}) VALUES ({','.join('?' for _ in row)})"
    return db.execute(sql,list(row.values())).lastrowid

profile = int((exchange/'profile').read_text())
title = 'Quartz Meadow'
folder = '/data/library/'+title
now = '2024-01-01 00:00:00'
if not db.execute('SELECT 1 FROM Series WHERE TvdbId=990001').fetchone():
    sid = add('Series',TvdbId=990001,TvRageId=0,TvMazeId=0,Title=title,TitleSlug='quartz-meadow',
              CleanTitle='quartzmeadow',SortTitle='quartz meadow',Status=1,Images='[]',Path=folder,
              Monitored=1,SeasonFolder=0,Runtime=1,SeriesType=0,UseSceneNumbering=0,Year=2024,
              Seasons='[{"seasonNumber":1,"monitored":true}]',Actors='[]',Ratings='{}',Genres='[]',
              QualityProfileId=profile,Tags='[]',Added=now,OriginalLanguage=1)
    for i in (1,2):
        add('Episodes',SeriesId=sid,SeasonNumber=1,EpisodeNumber=i,Title='Part '+str(i),
            EpisodeFileId=0,Monitored=1,AirDate='2024-01-01',AirDateUtc=now,Images='[]',
            UnverifiedSceneNumbering=0,TvdbId=9900010+i,Runtime=1)
db.commit()
