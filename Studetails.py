from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox, Toplevel, Label, ttk
import mysql.connector
import cv2
import cv2.face
import os
import numpy as np
import sys
import threading
import numpy as np

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # For PyInstaller executable
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))  # Corrected here

    return os.path.join(base_path, relative_path)


class Studetails:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1366x768+0+0")
        self.root.title("Student Details")


        self.var_name=StringVar()
        self.var_Rollno=StringVar()
        self.var_branch=StringVar()
        self.var_section=StringVar()
        self.var_year=StringVar()
        self.var_semester=StringVar()
        self.var_email=StringVar()
        self.var_phone=StringVar()
        self.var_photo=StringVar(value="")        

        #background image
        img_path = resource_path(os.path.join("images", "cvr.jpg"))
        img_1 = Image.open(img_path)
        img_1 = img_1.resize((1366, 768))
        self.pic_bg = ImageTk.PhotoImage(img_1)

        lable_1=Label(self.root,image=self.pic_bg)
        lable_1.place(x=0,y=0,width=1368,height=768)

        lable_title=Label(lable_1,text="Student Details",font=("times new roman",35,"bold"),fg="black",relief=RIDGE,bd=5,bg="white")
        lable_title.place(x=445,y=0,width=500,height=70)

        m_frame=Frame(lable_1,bd=5,relief=RIDGE,bg="white")
        m_frame.place(x=10,y=85,width=1341,height=610)
        
        L_frame=LabelFrame(m_frame,bd=3,relief=RIDGE,bg="white",text="Student Information",font=("Times new roman",18,"bold"),fg="black")
        L_frame.place(x=13,y=10,width=680,height=590)
        
        course_frame=LabelFrame(L_frame,bd=2,relief=RIDGE,bg="white",text="Current course",font=("Times new roman",18,"bold"),fg="black")
        course_frame.place(x=10,y=3,width=650,height=105)
        
        branch=Label(course_frame, text="Branch",font=("Times new roman",15),bg="white")
        branch.grid(row=0,column=0,padx=2,pady=2,sticky=W)
        
        branch_combo=ttk.Combobox(course_frame,textvariable=self.var_branch,font=("Times new roman",15),state="readonly")
        branch_combo["values"]=("Select Branch","CSE","AIML","AIDS","CSM","CSD","CSC","CSBS","IT","Mech","Civil","EEE","ECE","EIE")
        branch_combo.current(0)
        branch_combo.grid(row=0,column=1,padx=2,pady=2,sticky=W)
        
        section=Label(course_frame, text="Section",font=("Times new roman",15),bg="white")
        section.grid(row=0,column=2,padx=25,pady=2,sticky=W)
        
        section_combo=ttk.Combobox(course_frame,textvariable=self.var_section,font=("Times new roman",15),state="readonly")
        section_combo["values"]=("Select Section","A","B","C","D","E")
        section_combo.current(0)
        section_combo.grid(row=0,column=3,padx=0,pady=2,sticky=W)

        year=Label(course_frame, text="Year",font=("Times new roman",15),bg="white")
        year.grid(row=1,column=0,padx=2,pady=2,sticky=W)
        
        year_combo=ttk.Combobox(course_frame,textvariable=self.var_year,font=("Times new roman",15),state="readonly")
        year_combo["values"]=("Select Year","1","2","3","4")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=2,pady=2,sticky=W)
        
        semester=Label(course_frame, text="Semester",font=("Times new roman",15),bg="white")
        semester.grid(row=1,column=2,padx=25,pady=2,sticky=W)
        
        sem_combo=ttk.Combobox(course_frame,textvariable=self.var_semester,font=("Times new roman",15),state="readonly")
        sem_combo["values"]=("Select Semester","1","2")
        sem_combo.current(0)
        sem_combo.grid(row=1,column=3,padx=0,pady=2,sticky=W)
        
        credentials_frame=LabelFrame(L_frame,bd=2,relief=RIDGE,bg="white",text="Current course",font=("Times new roman",18,"bold"),fg="black")
        credentials_frame.place(x=10,y=120,width=650,height=123)
        
        Name=Label(credentials_frame, text="Name",font=("Times new roman",15),bg="white")
        Name.grid(row=0,column=0,padx=5,pady=2,sticky=W)
        
        Name_entry=ttk.Entry(credentials_frame,textvariable=self.var_name,width=18,font=("Times new roman",15))
        Name_entry.grid(row=0,column=1,padx=2,pady=2,sticky=W)
        
        roll=Label(credentials_frame, text="Roll Number",font=("Times new roman",15),bg="white")
        roll.grid(row=0,column=2,padx=5,pady=2,sticky=W)
        
        roll_entry=ttk.Entry(credentials_frame,textvariable=self.var_Rollno,width=18,font=("Times new roman",15))
        roll_entry.grid(row=0,column=3,padx=2,pady=2,sticky=W)        
        
        email=Label(credentials_frame, text="E-mail",font=("Times new roman",15),bg="white")
        email.grid(row=1,column=0,padx=5,pady=2,sticky=W)
        
        email_entry=ttk.Entry(credentials_frame,textvariable=self.var_email,width=18,font=("Times new roman",15))
        email_entry.grid(row=1,column=1,padx=2,pady=2,sticky=W)
        
        phno=Label(credentials_frame, text="Phone Number",font=("Times new roman",15),bg="white")
        phno.grid(row=1,column=2,padx=5,pady=2,sticky=W)
        
        phno_entry=ttk.Entry(credentials_frame,textvariable=self.var_phone,width=18,font=("Times new roman",15))
        phno_entry.grid(row=1,column=3,padx=2,pady=2,sticky=W)      
        
        radionbtn1=ttk.Radiobutton(credentials_frame,text="Take Photo Sample",variable=self.var_photo,value="Yes")
        radionbtn1.grid(row=2,column=0,padx=5,pady=5,sticky=W) 
    
        radionbtn2=ttk.Radiobutton(credentials_frame,text="No Photo Sample",variable=self.var_photo,value="No")
        radionbtn2.grid(row=2,column=2,padx=5,pady=5,sticky=W)  
        
        action_frame=LabelFrame(L_frame,bd=2,relief=RIDGE,bg="white",text="Actions",font=("Times new roman",18,"bold"),fg="black")
        action_frame.place(x=10,y=255,width=650,height=138)
        
        save_btn=Button(action_frame, text="Save",command=self.save_details,bg="lightblue",width=21,font=("Times new roman",17,"bold"),fg="black",relief=RIDGE,bd=2)
        save_btn.grid(row=0,column=0,padx=7,pady=2,sticky=W) 
        
        update_btn=Button(action_frame, text="Update",command=self.update_details,bg="lightblue",width=21,font=("Times new roman",17,"bold"),fg="black",relief=RIDGE,bd=2)
        update_btn.grid(row=0,column=1,padx=4,pady=2,sticky=W) 
        
        Del_btn=Button(action_frame, text="Delete",command=self.delete_details,bg="lightblue",width=21,font=("Times new roman",17,"bold"),fg="black",relief=RIDGE,bd=2)
        Del_btn.grid(row=1,column=0,padx=7,pady=2,sticky=W) 
        
        reset_btn=Button(action_frame, text="Reset",command=self.reset_details,bg="lightblue",width=21,font=("Times new roman",17,"bold"),fg="black",relief=RIDGE,bd=2)
        reset_btn.grid(row=1,column=1,padx=4,pady=2,sticky=W) 
        
        imgact_frame=LabelFrame(L_frame,bd=2,relief=RIDGE,bg="white",text="Image Actions",font=("Times new roman",18,"bold"),fg="black")
        imgact_frame.place(x=10,y=400,width=650,height=145)
        
        input_btn=Button(imgact_frame, text="Input new image",command=self.generate_data,bg="lightblue",width=43,font=("Times new roman",18,"bold"),fg="black",relief=RIDGE,bd=2)
        input_btn.grid(row=0,column=0,padx=10,pady=2,sticky=W) 
        
        updateimg_btn=Button(imgact_frame, text="Update existing image",command=self.generate_data,bg="lightblue",width=43,font=("Times new roman",18,"bold"),fg="black",relief=RIDGE,bd=2)
        updateimg_btn.grid(row=1,column=0,padx=10,pady=2,sticky=W)

        #right frame

        R_frame=LabelFrame(m_frame,bd=3,relief=RIDGE,bg="white",text="Student Data",font=("Times new roman",18,"bold"),fg="black")
        R_frame.place(x=700,y=10,width=620,height=660)        
        
        search_frame=LabelFrame(R_frame,bd=2,relief=RIDGE,bg="white",text="Search System",font=("Times new roman",18,"bold"),fg="black")
        search_frame.place(x=10,y=5,width=600,height=80)
        
        search_lable=Label(search_frame, text="Search by:",font=("Times new roman",15),bg="white")
        search_lable.grid(row=0,column=0,padx=5,pady=5,sticky=W)
        
        self.var_search=StringVar()
        self.var_search_text=StringVar()  
        
        search_combo=ttk.Combobox(search_frame,textvariable=self.var_search,font=("Times new roman",13),state="readonly")
        search_combo["values"]=("Select","Name","RollNumber")
        search_combo.current(0)
        search_combo.grid(row=0,column=1,padx=5,pady=5,sticky=W)      
        
        self.button_state = "Search"
        
        search_entry=ttk.Entry(search_frame,textvariable=self.var_search_text,width=10,font=("Times new roman",15))
        search_entry.grid(row=0,column=2,padx=5,pady=5,sticky=W)
        
        self.search_btn=Button(search_frame,text="Search",command=self.toggle_Search,width=12,bg="lightblue",font=("Times new roman",12,"bold"),fg="White",relief=RIDGE,bd=2)
        self.search_btn.grid(row=0,column=3,padx=5,pady=5,sticky=W)
        
        table_frame=LabelFrame(R_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=10,y=90,width=690,height=300)
        
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
        
        self.stu_table=ttk.Treeview(table_frame,columns=("Name","RollNumber","Branch","Section","Year","Semester","Email","Phone","Photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.stu_table.xview)
        scroll_y.config(command=self.stu_table.yview)
        
        self.stu_table.heading("Name",text="Name")
        self.stu_table.heading("RollNumber",text="RollNumber")
        self.stu_table.heading("Branch",text="Branch")
        self.stu_table.heading("Section",text="Section")
        self.stu_table.heading("Year",text="Year")
        self.stu_table.heading("Semester",text="Semester")
        self.stu_table.heading("Email",text="Email")
        self.stu_table.heading("Phone",text="Phone")
        self.stu_table.heading("Photo",text="Photo")
        self.stu_table["show"]="headings"
        
        self.stu_table.column("Name",width="100")
        self.stu_table.column("RollNumber",width="100")
        self.stu_table.column("Branch",width="100")
        self.stu_table.column("Section",width="100")
        self.stu_table.column("Year",width="100")
        self.stu_table.column("Semester",width="100")
        self.stu_table.column("Email",width="100")
        self.stu_table.column("Phone",width="100")
        self.stu_table.column("Photo",width="100")
        
        self.stu_table.pack(fill=BOTH,expand=1)
        self.stu_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()
        
        image_data_frame=LabelFrame(R_frame,bd=2,relief=RIDGE,bg="white",text="Image Data",font=("Times new roman",18,"bold"),fg="black")
        image_data_frame.place(x=10,y=395,width=600,height=160)
        
        train_btn=Button(image_data_frame, text="Train Model",command=self.train_classifier,bg="lightblue",width=40,font=("Times new roman",18,"bold"),fg="black",relief=RIDGE,bd=2)
        train_btn.grid(row=0,column=0,padx=10,pady=2,sticky=W) 
        
        showimg_btn=Button(image_data_frame, text="Image Database",command=self.open_img,bg="lightblue",width=40,font=("Times new roman",18,"bold"),fg="black",relief=RIDGE,bd=2)
        showimg_btn.grid(row=1,column=0,padx=10,pady=2,sticky=W)

        back_btn=Button(R_frame, text="Back",command=self.go_back,bg="lightblue",font=("Times new roman",20,"bold"),fg="White",relief=RIDGE,bd=2)
        back_btn.place(x=550,y=560,height=40,width=150)

    def save_details(self):
        if self.var_branch.get()=="Select Branch" or self.var_email.get()=="" or self.var_phone.get()=="" or self.var_Rollno.get()=="" or self.var_name.get()=="" or self.var_section.get()=="Select Section" or self.var_year.get()=="Select Year" or self.var_semester.get()=="Select Semester" or self.var_photo.get() == "":
            messagebox.showerror("Error","All feilds required",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Bhavani@2108",database="attendancesystem")
                my_cursor=conn.cursor()
                my_cursor.execute("Insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                            self.var_name.get(),
                                                                                            self.var_Rollno.get(),
                                                                                            self.var_branch.get(),
                                                                                            self.var_section.get(),
                                                                                            self.var_year.get(),
                                                                                            self.var_semester.get(),
                                                                                            self.var_email.get(),
                                                                                            self.var_phone.get(),
                                                                                            self.var_photo.get()                                            
                ) )
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student details has been added successfully",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due to :{str(es)}",parent=self.root)

    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Bhavani@2108",database="attendancesystem")
        my_cursor=conn.cursor()
        my_cursor.execute("Select * from student")
        data=my_cursor.fetchall()
        
        if len(data)!=0:
            self.stu_table.delete(*self.stu_table.get_children())
            for i in data:
                self.stu_table.insert("",END,values=i)
            conn.commit()
        conn.close()
        
        
    def get_cursor(self,event=""):
        cursor_focus=self.stu_table.focus()
        contents=self.stu_table.item(cursor_focus)
        data=contents["values"]
        
        self.var_name.set(data[0]),
        self.var_Rollno.set(data[1]),
        self.var_branch.set(data[2]),
        self.var_section.set(data[3]),
        self.var_year.set(data[4]),
        self.var_semester.set(data[5]),
        self.var_email.set(data[6]),
        self.var_phone.set(data[7]),
        self.var_photo.set(data[8])
    
    def update_details(self):
        if self.var_branch.get()=="Select Branch" or self.var_email.get()=="" or self.var_phone.get()=="" or self.var_Rollno.get()=="" or self.var_name.get()=="" or self.var_section.get()=="Select Section" or self.var_year.get()=="Select Year" or self.var_semester.get()=="Select Semester" or self.var_photo.get() == "":
            messagebox.showerror("Error","All feilds required",parent=self.root)
        else:
            try:
                Update=messagebox.askyesno("Update","Do you want to update the student details",parent=self.root)
                if Update>0:
                    conn=mysql.connector.connect(host="localhost",username="root",password="Bhavani@2108",database="attendancesystem")
                    my_cursor=conn.cursor()                    
                    my_cursor.execute("update student set Name=%s,Branch=%s,Section=%s,Year=%s,Semester=%s,Email=%s,Phone=%s,Photo=%s where RollNumber=%s",(
                                                                                            self.var_name.get(),
                                                                                            self.var_branch.get(),
                                                                                            self.var_section.get(),
                                                                                            self.var_year.get(),
                                                                                            self.var_semester.get(),
                                                                                            self.var_email.get(),
                                                                                            self.var_phone.get(),
                                                                                            self.var_photo.get(),
                                                                                            self.var_Rollno.get()   
                    ))
                else:
                    if not Update:
                        return
                messagebox.showinfo("Success","Student details has been updated successfully",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()                
            except Exception as es:
                messagebox.showerror("Error",f"Due to :{str(es)}",parent=self.root)
                
    def delete_details(self):
        if self.var_Rollno.get()=="":
            messagebox.showerror("Error","Roll Number is required", parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Student Delete Page","Do you want to delete this student",parent=self.root)
                if delete>0:
                    conn=mysql.connector.connect(host="localhost",username="root",password="Bhavani@2108",database="attendancesystem")
                    my_cursor=conn.cursor()
                    my_cursor.execute("delete from student where RollNumber=%s",(self.var_Rollno.get(),))
                else:
                    if not delete:
                        return                            
                messagebox.showinfo("Success","Student details has been deleted successfully",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()                
            except Exception as es:
                messagebox.showerror("Error",f"Due to :{str(es)}",parent=self.root)
                
                
    def reset_details(self):
        self.var_name.set("")
        self.var_Rollno.set("")
        self.var_branch.set("Select Branch")
        self.var_section.set("Select Section")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_photo.set("")      

    def generate_data(self):

            if (
                self.var_branch.get() == "Select Branch"
                or self.var_email.get().strip() == ""
                or self.var_phone.get().strip() == ""
                or self.var_Rollno.get().strip() == ""
                or self.var_name.get().strip() == ""
                or self.var_section.get() == "Select Section"
                or self.var_year.get() == "Select Year"
                or self.var_semester.get() == "Select Semester"
                or self.var_photo.get().strip() == ""
                ):
                messagebox.showerror("Error", "All fields are required", parent=self.root)
                return

            rollno = self.var_Rollno.get().strip()

            if not rollno.isdigit():
                messagebox.showerror("Error", "Roll Number must be numeric", parent=self.root)
                return

            try:
                loading_popup = Toplevel()
                loading_popup.title("Initializing camera")
                loading_popup.geometry("350x100")
                loading_popup.config(bg="white")

                Label(loading_popup, text="Loading camera\nPlease wait.", font=("Times new roman", 12), bg="white").pack(pady=30)

                loading_popup.update_idletasks()

                conn = mysql.connector.connect(host="localhost", username="root", password="Bhavani@2108", database="attendancesystem")
                my_cursor = conn.cursor()
                my_cursor.execute("UPDATE student SET Name=%s, Branch=%s, Section=%s, Year=%s, Semester=%s, Email=%s, Phone=%s, Photo=%s WHERE RollNumber=%s",
                                    (
                                        self.var_name.get(), self.var_branch.get(), self.var_section.get(),
                                        self.var_year.get(), self.var_semester.get(), self.var_email.get(),
                                        self.var_phone.get(), self.var_photo.get(), rollno,
                                    ))
                conn.commit()
                conn.close()

                cascades = ["haarcascade_frontalface_default.xml", "haarcascade_frontalface_alt.xml","haarcascade_eye.xml","haarcascade_eye_tree_eyeglasses.xml","haarcascade_frontalcatface.xml","haarcascade_frontalcatface_extended.xml","haarcascade_frontalface_alt_tree.xml","haarcascade_frontalface_alt2.xml","haarcascade_lefteye_2splits.xml","haarcascade_profileface.xml","haarcascade_righteye_2splits.xml","haarcascade_smile.xml"]
                face_classifiers = [cv2.CascadeClassifier(resource_path(cascade)) for cascade in cascades]

                def detect_faces(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    for classifier in face_classifiers:
                        faces = classifier.detectMultiScale(gray, 1.3, 5)
                        if len(faces) > 0:
                            return faces
                    return []

                cap = cv2.VideoCapture(0)
                img_id = 0
                loading_popup.destroy()

                while True:
                    ret, my_frame = cap.read()
                    faces = detect_faces(my_frame)
                    if len(faces) > 0:
                        for (x, y, w, h) in faces:
                            img_id += 1
                            face = cv2.resize(my_frame[y:y+h, x:x+w], (450, 450))
                            face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                            file_name_path = f"data/user.{rollno}.{img_id}.jpg"
                            cv2.imwrite(file_name_path, face)
                            cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 2)
                            cv2.imshow("Cropped Face", face)

                    if cv2.waitKey(1) == 13 or img_id == 80:
                        break

                cap.release()
                cv2.destroyAllWindows()

                messagebox.showinfo("Success", "Data has been stored successfully", parent=self.root)

            except Exception as es:
                messagebox.showerror("Error", f"Due to : {str(es)}", parent=self.root)

    def open_img(self):
        os.startfile("data")     
           
    def go_back(self):
        self.root.destroy()


    def train_classifier(self):
        data_dir = "data"

        if not os.path.exists(data_dir):
            messagebox.showerror("Error", f"Folder '{data_dir}' does not exist.", parent=self.root)
            return

        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        if not path:
            messagebox.showerror("Error", "No images found in the data folder.", parent=self.root)
            return

        trained_images_file = "trained_images.txt"
        trained_images = set()

        if os.path.exists(trained_images_file):
            with open(trained_images_file, "r") as file:
                trained_images = set(line.strip() for line in file)

        new_faces = []
        new_ids = []

        for image_path in path:
            relative_path = os.path.relpath(image_path, data_dir)
            if relative_path not in trained_images:
                try:
                    img = Image.open(image_path).convert('L')
                    imageNp = np.array(img, 'uint8')
                    id = int(os.path.split(image_path)[1].split('.')[1])

                    new_faces.append(imageNp)
                    new_ids.append(id)
                    trained_images.add(relative_path)

                except Exception as e:
                    print(f"Skipping {image_path} due to error: {e}")

        if not new_faces:
            messagebox.showinfo("No New Images", "No new images found for training.", parent=self.root)
            return

        progress_popup = Toplevel(self.root)
        progress_popup.title("Training Progress")
        progress_popup.geometry("400x100")
        progress_popup.config(bg="white")

        progress_label = Label(progress_popup, text="Training model...", font=("Times new roman", 12), bg="white")
        progress_label.pack(pady=10)

        progress_bar = ttk.Progressbar(progress_popup, orient="horizontal", length=350, mode="determinate")
        progress_bar.pack(pady=10)

        def train_thread():
            clf = cv2.face.LBPHFaceRecognizer_create()
            if os.path.exists("classifier.xml"):
                clf.read("classifier.xml")

            total_images = len(new_faces)
            for index, (face, id) in enumerate(zip(new_faces, new_ids)):
                clf.update([face], np.array([id]))
                progress = ((index + 1) / total_images) * 100
                progress_bar['value'] = progress
                progress_label.config(text=f"Training Progress: {progress:.2f}%")
                progress_popup.update_idletasks()

            clf.write("classifier.xml")

            with open(trained_images_file, "w") as file:
                for image in trained_images:
                    file.write(f"{image}\n")

            progress_popup.destroy()
            messagebox.showinfo("Success", "Training has been completed successfully", parent=self.root)

        threading.Thread(target=train_thread).start()



    def toggle_Search(self):
        if self.button_state == "Search":
            success = self.Search()
            if success:
                self.search_btn.config(text="Clear Search")
                self.button_state = "Clear Search"
        else:
            self.fetch_data()
            self.search_btn.config(text="Search")
            self.button_state = "Search"

              
    def Search(self):
        if self.var_search.get()=="" or self.var_search_text.get()=="":
            messagebox.showerror("Error","Please select option",parent=self.root)
            return False
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Bhavani@2108", database="attendancesystem")
                my_cursor=conn.cursor()
                query = "SELECT * FROM student WHERE `{}` LIKE %s".format(self.var_search.get())
                search_value = "%" + str(self.var_search_text.get()) + "%"
                my_cursor.execute(query, (search_value,))
                data=my_cursor.fetchall()
                if len(data) !=0:
                    self.stu_table.delete(*self.stu_table.get_children())
                    for i in data:
                        self.stu_table.insert("",END,values=i)
                conn.close()
                return True

            except Exception as es:
                messagebox.showerror("Error",f"Due to:{str(es)}",parent=self.root)
                return False


                



if __name__=="__main__":
    root=Tk()
    obj=Studetails(root)
    root.mainloop()        