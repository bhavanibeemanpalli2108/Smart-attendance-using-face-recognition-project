from tkinter import *
from PIL import Image, ImageTk, ImageDraw
import sys
import os
from Studetails import Studetails
import cv2
import mysql.connector
from tkinter import messagebox, Toplevel, Label
import numpy as np
from datetime import datetime
#from attendance import attendance
from Developer import Developer


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # For PyInstaller executable
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))  # Corrected here

    return os.path.join(base_path, relative_path)


class Frs:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face Recognition System")

        #background image
        img_path = resource_path(os.path.join("images", "cvr.jpg"))
        img_1 = Image.open(img_path)
        img_1 = img_1.resize((1366, 768))
        self.pic_bg = ImageTk.PhotoImage(img_1)

        lable_1=Label(self.root,image=self.pic_bg)
        lable_1.place(x=0,y=0,width=1368,height=768)

        #title
        lable_title=Label(lable_1,text="Attendance Using Face Recognition(OpenCV)",relief=RIDGE,bd=5,font=("Times new roman",35,"bold"),fg="black",bg="white")
        lable_title.place(x=143,y=0,width=1075,height=75)

        #studentdetails
        img_student = resource_path(os.path.join("images", "studentdetails.jpg"))
        img_2 = Image.open(img_student)
        img_2 = img_2.resize((250, 250))

        mask = Image.new('L', (250, 250), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, 250, 250), fill=255)

        img_2.putalpha(mask)

        self.pic_student = ImageTk.PhotoImage(img_2)

        lable_2=Label(self.root,image=self.pic_student, bg=self.root["bg"])
        lable_2.place(x=125,y=200,width=250,height=250)

        b1 = Button(self.root, image=self.pic_student, command=self.stu_details,cursor="hand2")
        b1.place(x=125, y=200, width=250, height=250)

        b1_t1 = Button(self.root, text="Student Details",command=self.stu_details, cursor="hand2", relief=RIDGE, bd=2, highlightthickness=0,bg=self.root["bg"],font=("Times new roman", 15, "bold"), fg="darkblue")
        b1_t1.place(x=125, y=440, width=250, height=30)     


        #attendance marking
        img_attmark = resource_path(os.path.join("images", "attendancemarking.jpg"))
        img_3 = Image.open(img_attmark)
        img_3 = img_3.resize((250, 250))

        mask = Image.new('L', (250, 250), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, 250, 250), fill=255)

        img_3.putalpha(mask)

        self.pic_attmark = ImageTk.PhotoImage(img_3)

        lable_3=Label(self.root,image=self.pic_attmark, bg=self.root["bg"])
        lable_3.place(x=405,y=200,width=250,height=250)

        b3 = Button(self.root, image=self.pic_attmark,command=self.face_recognition, cursor="hand2")
        b3.place(x=405, y=200, width=250, height=250)

        b3_t3 = Button(self.root, text="Attendance Marking", command=self.face_recognition,cursor="hand2", relief=RIDGE, bd=2, highlightthickness=0,bg=self.root["bg"],font=("Times new roman", 15, "bold"), fg="darkblue")
        b3_t3.place(x=405, y=440, width=250, height=30)


        #attendance details
        img_attdetails = resource_path(os.path.join("images", "attendancedetails.jpg"))
        img_4 = Image.open(img_attdetails)
        img_4 = img_4.resize((250, 250))

        mask = Image.new('L', (250, 250), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, 250, 250), fill=255)

        img_4.putalpha(mask)

        self.pic_attdetails = ImageTk.PhotoImage(img_4)

        lable_4=Label(self.root,image=self.pic_attdetails, bg=self.root["bg"])
        lable_4.place(x=685,y=200,width=250,height=250)

        b4 = Button(self.root, image=self.pic_attdetails, cursor="hand2")
        b4.place(x=685, y=200, width=250, height=250)

        b4_t4 = Button(self.root, text="Attendance details",  cursor="hand2", relief=RIDGE, bd=2, highlightthickness=0,bg=self.root["bg"],font=("Times new roman", 15, "bold"), fg="darkblue")
        b4_t4.place(x=685, y=440, width=250, height=30)



        #developer details
        img_dd = resource_path(os.path.join("images", "developer.jpg"))
        img_5 = Image.open(img_dd)
        img_5 = img_5.resize((250, 250))

        mask = Image.new('L', (250, 250), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, 250, 250), fill=255)

        img_5.putalpha(mask)

        self.pic_dd = ImageTk.PhotoImage(img_5)

        lable_5=Label(self.root,image=self.pic_dd, bg=self.root["bg"])
        lable_5.place(x=965,y=200,width=250,height=250)

        b5 = Button(self.root, command=self.developer_data, image=self.pic_dd, cursor="hand2")
        b5.place(x=960.5, y=200, width=250, height=250)

        b5_t5 = Button(self.root, text="Developer Details", command=self.developer_data, cursor="hand2", relief=RIDGE, bd=2, highlightthickness=0,bg=self.root["bg"],font=("Times new roman", 15, "bold"), fg="darkblue")
        b5_t5.place(x=960.5, y=440, width=250, height=30)


    def stu_details(self):
        self.new_win = Toplevel(self.root)
        self.app = Studetails(self.new_win)
    
    def developer_data(self):
        self.new_win=Toplevel(self.root)
        self.app=Developer(self.new_win)        




    def face_recognition(self):
        # Loading Popup
        loading_popup = Toplevel(self.root)
        loading_popup.title("Initializing camera")
        loading_popup.geometry("350x100")
        loading_popup.config(bg="white")

        Label(loading_popup, text="Loading camera\nPlease wait.", font=("Times new roman", 12), bg="white").pack(pady=30)
        loading_popup.update()

        # Center the loading popup
        w = loading_popup.winfo_width()
        h = loading_popup.winfo_height()
        x = (loading_popup.winfo_screenwidth() // 2) - (w // 2)
        y = (loading_popup.winfo_screenheight() // 2) - (h // 2)
        loading_popup.geometry(f"{w}x{h}+{x}+{y}")
        loading_popup.update()

        # Load multiple face cascade files
        cascades = [
            cv2.CascadeClassifier("haarcascade_frontalface_default.xml"),
            cv2.CascadeClassifier("haarcascade_profileface.xml"),
            cv2.CascadeClassifier("haarcascade_frontalface_alt.xml"),
            cv2.CascadeClassifier("haarcascade_frontalface_alt2.xml"),
            cv2.CascadeClassifier("haarcascade_frontalface_alt2.xml")


        ]

        # Initialize face recognizer
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")
        loading_popup.destroy()

        video_cap = cv2.VideoCapture(0)
        video_cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        video_cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

        def mark_attendance(name, roll, branch, year):
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Bhavani@2108", database="attendancesystem")
                my_cursor = conn.cursor()
                current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                my_cursor.execute("SELECT * FROM attendance_record WHERE RollNumber = %s AND DATE(timestamp) = CURDATE()", (roll,))
                record = my_cursor.fetchone()

                if not record:
                    my_cursor.execute("INSERT INTO attendance_record (Name, RollNumber, Branch, Year, timestamp) VALUES (%s, %s, %s, %s, %s)", (name, roll, branch, year, current_time))
                    conn.commit()
                conn.close()

            except mysql.connector.Error as e:
                print(f"[ERROR] Database Error while marking attendance: {e}")

        while True:
            ret, frame = video_cap.read()
            if not ret:
                print("[ERROR] Unable to access camera.")
                messagebox.showerror("Error", "Unable to access camera", parent=self.root)
                break

            gray_image = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = []

            for cascade in cascades:
                faces = cascade.detectMultiScale(gray_image, scaleFactor=1.1, minNeighbors=10)
                if len(faces) > 0:
                    break

            for (x, y, w, h) in faces:
                face_roi = gray_image[y:y+h, x:x+w]
                id, predict = clf.predict(face_roi)
                confidence = int(100 * (1 - predict / 300))

                color = (0, 255, 0) if confidence > 80 else (0, 0, 255)

                if confidence > 80:
                    conn = mysql.connector.connect(host="localhost", username="root", password="Bhavani@2108", database="attendancesystem")
                    my_cursor = conn.cursor()
                    my_cursor.execute("SELECT Name, RollNumber, Branch, Year FROM student WHERE RollNumber = %s", (id,))
                    data = my_cursor.fetchone()
                    conn.close()

                    if data:
                        name, roll, branch, year = data
                        mark_attendance(name, roll, branch, year)
                    else:
                        name, roll, branch, year = "Unknown", "Unknown", "Unknown", "Unknown"
                else:
                    name, roll, branch, year = "Unknown", "Unknown", "Unknown", "Unknown"

                cv2.rectangle(frame, (x, y), (x + w, y + h), color, 3)
                cv2.putText(frame, f"Name: {name}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, color, 2)

            cv2.imshow("Face Recognition", frame)

            key = cv2.waitKey(1)
            if key == 27 or cv2.getWindowProperty("Face Recognition", cv2.WND_PROP_VISIBLE) < 1:
                break

        video_cap.release()
        cv2.destroyAllWindows()

    



if __name__ == "__main__":
    root = Tk()
    app = Frs(root)
    root.mainloop()
