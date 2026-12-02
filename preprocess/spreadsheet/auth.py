
from __future__ import print_function
import os
from googleapiclient.discovery import build
from google.oauth2 import service_account
SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive'
]
# Path to your Google service account key, set via the GOOGLE_APPLICATION_CREDENTIALS env var (see .env.example)
credentials = service_account.Credentials.from_service_account_file(
    os.environ['GOOGLE_APPLICATION_CREDENTIALS'], scopes=SCOPES)
spreadsheet_service = build('sheets', 'v4', credentials=credentials)
drive_service = build('drive', 'v3', credentials=credentials)
