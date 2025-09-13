from tkinter import*
from PIL import Image,ImageTk
from tkinter import filedialog
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # For PyInstaller executable
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))  # Corrected here

    return os.path.join(base_path, relative_path)

class Developer:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1366x768+0+0")
        self.root.title("Student Details")

        img_path = resource_path(os.path.join("images", "cvr.jpg"))
        img_1 = Image.open(img_path)
        img_1 = img_1.resize((1366, 768))
        self.pic_bg = ImageTk.PhotoImage(img_1)

        lable_1=Label(self.root,image=self.pic_bg)
        lable_1.place(x=0,y=0,width=1368,height=768)

        lable_title=Label(lable_1,text="Developer Details",font=("times new roman",35,"bold"),fg="black",relief=RIDGE,bd=5,bg="white")
        lable_title.place(x=445,y=0,width=500,height=70)

        m_frame=Frame(lable_1,bd=5,relief=RIDGE,bg="white")
        m_frame.place(x=10,y=85,width=1341,height=610)

        L_frame=LabelFrame(m_frame,bd=5,relief=RIDGE,bg="white",text=" Bhavani Beemanpalli ",font=("Times new roman",18,"bold"),fg="black")
        L_frame.place(x=15,y=10,width=420,height=580)

        img_path_1 = resource_path(os.path.join("images", "bhavani.jpeg"))
        img_bhavani = Image.open(img_path_1)
        img_bhavani = img_bhavani.resize((350,350))
        self.pic_img_bhavani = ImageTk.PhotoImage(img_bhavani)

        self.btn_bhavani=Button(L_frame,command=self.open_img_Bhavani,image=self.pic_img_bhavani,cursor="hand2")
        self.btn_bhavani.place(x=10,y=10,width=350,height=350)

        bhavani_label = Label(L_frame, text="Board member of CSI-SB at CVR College Of \nEngineering. Part of Infosys Pragati-Path to Future Cohort-3. Member of ISTE-SB at CVR College \nOf Engineering. Interested in Intereactive AI.\n\nLinkedIn - linkedin.com/in/bhavani2108/\nEmail - bhavanibheemanpally2005@gmail.com",font=("Arial", 13),bg="white",wraplength=445,anchor="w",justify="left")
        bhavani_label.place(x=10,y=365)

        mid_frame=LabelFrame(m_frame,bd=5,relief=RIDGE,bg="white",text=" Jatin Gupta ",font=("Times new roman",20,"bold"),fg="black")
        mid_frame.place(x=455,y=10,width=420,height=580)

        img_path_2 = resource_path(os.path.join("images", "jatin.jpeg"))
        img_jatin = Image.open(img_path_2)
        img_jatin=img_jatin.resize((350,350))
        self.photoimg_jatin=ImageTk.PhotoImage(img_jatin)

        self.btn_jatin = Button(mid_frame,command=self.open_img_Jatin, image=self.photoimg_jatin, cursor="hand2")
        self.btn_jatin.place(x=10, y=10, width=350, height=350)
       
        jatin_label = Label(mid_frame, text="I am Jatin Gupta, currently studying in CVR College persuing my B.Tech in AI&ML. I am interested in mountaineering, reading books and playing games\n\n\nLinkedIn - linkedin.com/in/jatin-gupta-8b720b303/\nEmail - jaggug205@gmail.com",font=("Arial", 13), bg="white",wraplength=445,anchor="w",justify="left")
        jatin_label.place(x=10,y=365)


        r_frame=LabelFrame(m_frame,bd=5,relief=RIDGE,bg="white",text="Sankalp Joshi",font=("Times new roman",20,"bold"),fg="black")
        r_frame.place(x=895,y=10,width=420,height=580)

        img_path_3 = resource_path(os.path.join("images", "sj.jpeg"))
        img_sj = Image.open(img_path_3)
        img_sj=img_sj.resize((350,350))
        self.photoimg_sj=ImageTk.PhotoImage(img_sj)

        self.btn_sankalp = Button(r_frame,command=self.open_img_Sankalp, image=self.photoimg_sj, cursor="hand2")
        self.btn_sankalp.place(x=10, y=10, width=350, height=350)

        
        sj_label = Label(r_frame, text="Ex-Nestle Intern, Operational Head of the Art Club at \nCVR College. Interested in AI technologies and Web \ndevelopment. I seek perfectionism and deliver more \nthan what is expected.\n\nLinkedIn - linkedin.com/in/sankalp2005/\nEmail - sankalpjoshi2005@gmail.com",font=("Arial", 13), bg="white",wraplength=445,anchor="w",justify="left")
        sj_label.place(x=10,y=365)


    def open_img_Bhavani(self):
        fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open Images",filetypes=(("All File", "*.*"),("JPG File", "*.jpg"), ("PNG File", "*.png")),parent=self.root)
        img_browse=Image.open(fln)
        img_browse=img_browse.resize((440,440))
        self.photoimg_browse=ImageTk.PhotoImage(img_browse)
        self.btn_bhavani.config(image=self.photoimg_browse)


        

    def open_img_Jatin(self):
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open Images", filetypes=(("All File", "*.*"),("JPG File", "*.jpg"), ("PNG File", "*.png")),parent=self.root)
        img_browse = Image.open(fln)
        img_browse = img_browse.resize((440, 440))
        self.photoimg_browse_jatin = ImageTk.PhotoImage(img_browse)
        self.btn_jatin.config(image=self.photoimg_browse_jatin)


    def open_img_Sankalp(self):
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open Images", filetypes=(("All File", "*.*"),("JPG File", "*.jpg"), ("PNG File", "*.png")),parent=self.root)
        img_browse = Image.open(fln)
        img_browse = img_browse.resize((440, 440))
        self.photoimg_browse_sankalp = ImageTk.PhotoImage(img_browse)
        self.btn_sankalp.config(image=self.photoimg_browse_sankalp)

        




if __name__=="__main__":
    root=Tk()
    obj=Developer(root)
    root.mainloop()
