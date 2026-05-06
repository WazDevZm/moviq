import ultralytics
from fastapi import FastAPI, UploadFile, File 
import sqlite3
import cv2
import numpy as np
from datetime import datetime
from ultralytics import YOLO
import easyocr

app = FastAPI(title = "moviq")

# MODELS 
vehicle_model = YOLO ("yolov8n.pt") # to be used for the car detection in the system
reader = easyocr.Reader(['en']) # reads the number plates better

# DATABASE FOR LOGGING DATA

def init_db() :
    conn = sqlite3.connect ("parking.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS parking (
    if INTEGER PRIMARY KEY AUTOINCREMENT,
    plate TEXT, 
    entry_time TEXT, 
    exit_time TEXT,
    fee REAL,
    status TEXT, ) 
    """
       )
    conn.commit()
    conn.close()
'''
in this stack we are using :
- YOLO
- EasyOCR
- FastAPI
- SQLite
and many other tools that will be listed in the requirements.txt file that will be used to run this project.

'''


init_db() # calling the function that has just been declared in the main body of this code block


