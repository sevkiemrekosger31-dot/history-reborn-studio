"""Snapshot the most recent uploads for private, short-lived comparison reports."""
import csv
import json
from datetime import datetime,timezone
from pathlib import Path

def snapshot(yt):
    channel=yt.channels().list(mine=True,part='contentDetails').execute()['items'][0]
    import os
    if channel['id']!=os.environ['YOUTUBE_CHANNEL_ID']:
        raise ValueError('Channel mismatch')
    uploads=channel['contentDetails']['relatedPlaylists']['uploads']
    items=yt.playlistItems().list(part='contentDetails',playlistId=uploads,maxResults=50).execute()['items']
    ids=[x['contentDetails']['videoId'] for x in items]
    if not ids:
        return []
    return yt.videos().list(part='snippet,status,statistics',id=','.join(ids)).execute()['items']

def report(items):
    Path('output').mkdir(exist_ok=True)
    entries=[json.loads(p.read_text()) for p in Path('records').glob('*.json')]
    known={x['publication']['id']:x for x in entries}
    now=datetime.now(timezone.utc).isoformat()
    with Path('output/performance.csv').open('w',newline='',encoding='utf-8-sig') as file:
        out=csv.writer(file)
        out.writerow(['snapshot_utc','published_at','url','title','template','views','likes','comments',
                      'estimated_api_usd','estimated_api_usd_per_1000_views','processing_status'])
        for item in items:
            if item['status'].get('privacyStatus')!='public':
                continue
            entry=known.get(item['id'],{})
            stats=item['statistics']
            views=int(stats.get('viewCount',0))
            cost=entry.get('estimated_usd') if entry.get('unpriced_responses')==0 else None
            unit=round(1000*cost/views,4) if views and cost is not None else None
            title=item['snippet']['title']
            if title.lstrip().startswith(('=','-','+','@')):
                title="'"+title
            out.writerow([now,item['snippet']['publishedAt'],'https://youtu.be/'+item['id'],title,
                          entry.get('template'),stats.get('viewCount'),stats.get('likeCount'),
                          stats.get('commentCount'),cost,unit,item['status'].get('uploadStatus')])

if __name__=='__main__':
    from upload_youtube import get_youtube
    report(snapshot(get_youtube(readonly=True)))
