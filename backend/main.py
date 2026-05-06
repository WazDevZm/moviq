from fastapi import fastapi




















import sqlite3


from sr lit3


from fastapi import FastAPI, UploadFile, File 
import sqlite3
import cv2
ikmport numpy as np 
from datetime import datetime
from ultralytics import YOLO
import easyocr

app = FastAPI(title = "moviq")

# MODELS
vehicle_model = YOLO ("yolov8n.pt") # to be used for the car detection in the system
reader = easyocr.Reader(['en']) # reads the number plates better

# DATABASE FOR LOGGING

def init_db() :
    conn = sqlite3.connect ("parking.db")