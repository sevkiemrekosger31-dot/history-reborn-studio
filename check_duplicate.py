"""Fail closed if an upload already exists with the same exact title."""
import json, os
from pathlib import Path
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

metadata = json.loads(Path('output/metadata.json').read_text(encoding='utf-8'))
title = str(metadata['title'])[:100]
credentials = Credentials(token=None, refresh_token=os.environ['YOUTUBE_REFRESH_TOKEN'],
    token_uri='https://oauth2.googleapis.com/token',
    client_id=os.environ['YOUTUBE_CLIENT_ID'],
    client_secret=os.environ['YOUTUBE_CLIENT_SECRET'],
    scopes=['https://www.googleapis.com/auth/youtube.upload','https://www.googleapis.com/auth/youtube.readonly'])
credentials.refresh(Request())
youtube = build('youtube','v3',credentials=credentials,cache_discovery=False)
channel = youtube.channels().list(part='contentDetails',mine=True).execute()['items'][0]
if channel['id'] != os.environ['YOUTUBE_CHANNEL_ID']:
    raise SystemExit('Authorized channel mismatch; upload stopped')
playlist = channel['contentDetails']['relatedPlaylists']['uploads']
page = None
while True:
    result = youtube.playlistItems().list(part='snippet',playlistId=playlist,maxResults=50,pageToken=page).execute()
    for item in result.get('items',[]):
        if item['snippet']['title'] == title:
            raise SystemExit('Duplicate title already uploaded; publishing stopped: '+title)
    page = result.get('nextPageToken')
    if not page: break
print('No exact-title duplicate found; proceed with upload')
