from tkinter import*
from tkinter import ttk
from tkinter import messagebox
import mysql.connector
#py -m pip install mysql-connector-python    python hospital.py
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from v_caredata import u,v,w

class Hospital:
    def __init__(self,root):
        self.root=root
        self.root.title("Hospital Management System - Param Saxena")
        self.root.geometry("1540x800+0+0")
        self.root.configure(background="powder blue")

        self.patientname=StringVar()
        self.patientid=StringVar()
        self.ref=StringVar()
        self.sex=StringVar()
        self.age=StringVar()
        self.disease=StringVar()
        self.doctor=StringVar()
        self.admittedon=StringVar()
        self.patientno=StringVar()
        self.dob=StringVar()
        self.patientadd=StringVar() 
        self.medicine=StringVar()
        self.furtherinfo=StringVar()
        self.bp=StringVar()
        self.storage=StringVar()
        self.dailydose=StringVar()
        self.temp=StringVar()
        self.dischargedon=StringVar()

        lblTitle=Label(self.root,bd=20,relief=SOLID,bg="white",fg="red",font=("times new roman",50,"bold"),text="+ Hospital Management System +",padx=10)
        lblTitle.pack(side=TOP,fill=X)

        # ======Dataframe======================================================================================
        DataFrame=Frame(self.root,bd=20,padx=20,relief=RAISED)
        DataFrame.place(x=0,y=130,width=1530,height=400)
        
        DataFrameLeft=LabelFrame(DataFrame,bd=10,padx=20,relief=SUNKEN,
                                                font=("arial",12,"bold"),text="Patient Information")
        DataFrameLeft.place(x=0,y=5,width=980,height=350)

        DataFrameRight=LabelFrame(DataFrame,bd=10,padx=20,relief=SUNKEN,
                                            font=("arial",12,"bold"),text="Prescription")
        DataFrameRight.place(x=990,y=5,width=460,height=350)

        # ===========Buttonframe================================================================================
        ButtonFrame=Frame(self.root,bd=20,padx=20,relief=RAISED)
        ButtonFrame.place(x=0,y=530,width=1530,height=70)

        # =======Framedetails===================================================================================
        FrameDetails=Frame(self.root,bd=20,padx=20,relief=RAISED)
        FrameDetails.place(x=0,y=600,width=1530,height=195)

        # ===============================DataFrame Left==========================================================
      
        lblsex=Label(DataFrameLeft,font=("arial",12,"bold"),text="Sex",padx=2,pady=6)
        lblsex.grid(row=3,column=0,sticky=W)

        comsex=ttk.Combobox(DataFrameLeft,textvariable=self.sex,state="readonly",
                                                        font=("arial",12,"bold"),width=33)
        comsex['value']=("Male","Female","Rather not say")
        comsex.current(0)
        comsex.grid(row=3,column=1)

        lblref=Label(DataFrameLeft,font=("arial",12,"bold"),text="Reference No:",padx=2)
        lblref.grid(row=2,column=0,sticky=W)
        txtref=Entry(DataFrameLeft,font=("arial",13,"bold"),textvariable=self.ref,width=35)
        txtref.grid(row=2,column=1)

        lbldailydose=Label(DataFrameLeft,font=("arial",12,"bold"),text="Daily Dose:",padx=2,pady=4)
        lbldailydose.grid(row=6,column=2,sticky=W)
        txtdailydose=Entry(DataFrameLeft,font=("arial",13,"bold"),textvariable=self.dailydose,width=35)
        txtdailydose.grid(row=6,column=3)

        lblage=Label(DataFrameLeft,font=("arial",12,"bold"),text="Age:",padx=2,pady=6)
        lblage.grid(row=4,column=0,sticky=W)
        txtage=Entry(DataFrameLeft,font=("arial",13,"bold"),textvariable=self.age,width=35)
        txtage.grid(row=4,column=1)

        lbldisease=Label(DataFrameLeft,font=("arial",12,"bold"),text="Disease:",padx=2,pady=6)
        lbldisease.grid(row=5,column=0,sticky=W)
        txtdisease=Entry(DataFrameLeft,font=("arial",13,"bold"),textvariable=self.disease,width=35)
        txtdisease.grid(row=5,column=1)

        lbldoctor=Label(DataFrameLeft,font=("arial",12,"bold"),text="Doctor:",padx=2,pady=6)
        lbldoctor.grid(row=6,column=0,sticky=W)
        txtdoctor=Entry(DataFrameLeft,font=("arial",13,"bold"),textvariable=self.doctor,width=35)
        txtdoctor.grid(row=6,column=1)

        lbladmittedon=Label(DataFrameLeft,font=("arial",12,"bold"),text="Admitted_on:",padx=2,pady=6)
        lbladmittedon.grid(row=7,column=0,sticky=W)
        txtadmittedon=Entry(DataFrameLeft,font=("arial",13,"bold"),textvariable=self.admittedon,width=35)
        txtadmittedon.grid(row=7,column=1)

        lblpatientno=Label(DataFrameLeft,font=("arial",12,"bold"),text="Patient_no:",padx=2,pady=4)
        lblpatientno.grid(row=8,column=0,sticky=W)
        txtpatientno=Entry(DataFrameLeft,font=("arial",13,"bold"),textvariable=self.patientno,width=35)
        txtpatientno.grid(row=8,column=1)

        lbldob=Label(DataFrameLeft,font=("arial",12,"bold"),text="DOB:",padx=2,pady=6)
        lbldob.grid(row=0,column=2,sticky=W)
        txtdob=Entry(DataFrameLeft,font=("arial",13,"bold"),textvariable=self.dob,width=35)
        txtdob.grid(row=0,column=3)

        lblfurtherinfo=Label(DataFrameLeft,font=("arial",12,"bold"),text="Further Information:",padx=2)
        lblfurtherinfo.grid(row=3,column=2,sticky=W)
        txtfurtherinfo=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.furtherinfo,width=35)
        txtfurtherinfo.grid(row=3,column=3)

        lblbp=Label(DataFrameLeft,font=("arial",12,"bold"),text="Blood Pressure:",padx=2,pady=6)
        lblbp.grid(row=4,column=2,sticky=W)
        txtbp=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.bp,width=35)
        txtbp.grid(row=4,column=3)

        lblstorage=Label(DataFrameLeft,font=("arial",12,"bold"),text="Storage:",padx=2,pady=6)
        lblstorage.grid(row=5,column=2,sticky=W)
        txtstorage=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.storage,width=35)
        txtstorage.grid(row=5,column=3)

        lblmedicine=Label(DataFrameLeft,font=("arial",12,"bold"),text="Medication:",padx=2,pady=6)
        lblmedicine.grid(row=2,column=2,sticky=W)
        txtmedicine=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.medicine,width=35)
        txtmedicine.grid(row=2,column=3,sticky=W)

        lblpatientid=Label(DataFrameLeft,font=("arial",12,"bold"),text="Patient Id:",padx=2,pady=6)
        lblpatientid.grid(row=1,column=0,sticky=W)
        txtpatientid=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.patientid,width=35)
        txtpatientid.grid(row=1,column=1)

        lbltemp=Label(DataFrameLeft,font=("arial",12,"bold"),text="Temperature:",padx=2,pady=6)
        lbltemp.grid(row=7,column=2,sticky=W)
        txttemp=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.temp,width=35)
        txttemp.grid(row=7,column=3)
        lblpatientname=Label(DataFrameLeft,font=("arial",12,"bold"),text="Patient Name",padx=2,pady=6)
        lblpatientname.grid(row=0,column=0,sticky=W)
        txtpatientname=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.patientname,width=35)
        txtpatientname.grid(row=0,column=1)
   
        lbldischargedon=Label(DataFrameLeft,font=("arial",12,"bold"),text="Discharged_on:",padx=2,pady=6)
        lbldischargedon.grid(row=8,column=2,sticky=W)
        txtdischargedon=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.dischargedon,width=35)
        txtdischargedon.grid(row=8,column=3)
   
        lblpatientadd=Label(DataFrameLeft,font=("arial",12,"bold"),text="Patient Address:",padx=2,pady=6)
        lblpatientadd.grid(row=1,column=2,sticky=W)
        txtpatientadd=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.patientadd,width=35)
        txtpatientadd.grid(row=1,column=3)

        # ===================================DataframeRight====================================

        self.txtPrescription=Text(DataFrameRight,font=("arial",12,"bold"),width=45,height=16,padx=2,pady=6)
        self.txtPrescription.grid(row=0,column=0)

        # ===================================ButtonFrame=====================================
        btnPrescription=Button(ButtonFrame,text="Prescription",command=self.iPrescription,font=("arial",12,"bold"),width=20,bg="lightgreen",fg="black")
        btnPrescription.grid(row=0,column=0)

        btnReceipt=Button(ButtonFrame,text="Save",command=self.iPrescriptionData,font=("arial",12,"bold"),width=20,bg="lightblue",fg="black")
        btnReceipt.grid(row=0,column=1)
        
        btnGraph=Button(ButtonFrame,text="Graph",command=self.iGraph,font=("arial",12,"bold"),width=20,bg="blue",fg="lightyellow")
        btnGraph.grid(row=0,column=2)

        btnUpdate=Button(ButtonFrame,text="Update",command=self.update_data,font=("arial",12,"bold"),width=20,bg="orange",fg="black")
        btnUpdate.grid(row=0,column=3)

        btnDelete=Button(ButtonFrame,text="Delete",command=self.iDelete,font=("arial",12,"bold"),width=20,bg="pink",fg="black")
        btnDelete.grid(row=0,column=4)

        btnReset=Button(ButtonFrame,text="Reset",command=self.iReset,font=("arial",12,"bold"),width=20,bg="gold",fg="black")
        btnReset.grid(row=0,column=5)

        btnExit=Button(ButtonFrame,text="Exit",command=self.iExit,font=("arial",12,"bold"),width=20,bg="cyan",fg="black")
        btnExit.grid(row=0,column=6)

        # =======Scrollbar=====================================================================================
        scroll_x=ttk.Scrollbar(FrameDetails,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(FrameDetails,orient=VERTICAL)
        self.hospital_table=ttk.Treeview(FrameDetails,column=("patientname","patientid","ref","sex","age","disease","doctor","admittedon","patientno","dob","patientadd","medicine","dischargedon"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
       
        scroll_x=ttk.Scrollbar(command=self.hospital_table.xview)
        scroll_y=ttk.Scrollbar(command=self.hospital_table.yview)

        self.hospital_table.heading("patientname",text="Patient Name")
        self.hospital_table.heading("patientid",text="Patient_id")
        self.hospital_table.heading("ref",text="Reference No")
        self.hospital_table.heading("sex",text="Sex")
        self.hospital_table.heading("age",text="Age")
        self.hospital_table.heading("disease",text="Disease")
        self.hospital_table.heading("doctor",text="Doctor")
        self.hospital_table.heading("admittedon",text="Admitted_on")
        self.hospital_table.heading("patientno",text="Patient_no")
        self.hospital_table.heading("dob",text="DOB")
        self.hospital_table.heading("patientadd",text="Patient Address")
        self.hospital_table.heading("medicine",text="Medication")
        self.hospital_table.heading("dischargedon",text="Discharged_on")

        self.hospital_table["show"]="headings"
   
        self.hospital_table.column("patientname",width=100)
        self.hospital_table.column("patientid",width=100)
        self.hospital_table.column("ref",width=100)
        self.hospital_table.column("sex",width=100)
        self.hospital_table.column("age",width=100)
        self.hospital_table.column("disease",width=100)
        self.hospital_table.column("doctor",width=100)
        self.hospital_table.column("admittedon",width=100)
        self.hospital_table.column("patientno",width=100)
        self.hospital_table.column("dob",width=100)
        self.hospital_table.column("patientadd",width=100)
        self.hospital_table.column("medicine",width=100)
        self.hospital_table.column("dischargedon",width=100)

        self.hospital_table.pack(fill=BOTH,expand=1)
        self.hospital_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fatch_data()

    def get_cursor(self,event=""):
        cursor_row=self.hospital_table.focus()
        content=self.hospital_table.item(cursor_row)
        row=content["values"]
        if len(row) < 18:
            return
        self.patientname.set(row[0])
        self.patientid.set(row[1])
        self.ref.set(row[2])
        self.sex.set(row[3])
        self.age.set(row[4])
        self.disease.set(row[5])
        self.doctor.set(row[6])
        self.admittedon.set(row[7])
        self.patientno.set(row[8])
        self.dob.set(row[9])
        self.patientadd.set(row[10])
        self.medicine.set(row[11])
        self.dischargedon.set(row[12])
        self.furtherinfo.set(row[13])
        self.bp.set(row[14])
        self.storage.set(row[15])
        self.dailydose.set(row[16])
        self.temp.set(row[17])

  # ======================================Function Declaration=============================================

    
    def iPrescriptionData(self):
        if self.patientname.get()=="" or self.ref.get()=="":
            messagebox.showerror("Error","All fields are required")
        else:
            conn=mysql.connector.connect(host='localhost',username='root',password='ok@89',database='v-care')
            my_cursor=conn.cursor()
            my_cursor.execute("insert into hospital (patientname, patientid, ref, sex, age, disease, doctor, admittedon, patientno, dob, patientadd, medicine, dischargedon, furtherinfo, bp, storage, dailydose, temp) values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                        self.patientname.get(),
                                                                                                        self.patientid.get(),
                                                                                                        self.ref.get(),
                                                                                                        self.sex.get(),
                                                                                                        self.age.get(),
                                                                                                        self.disease.get(),
                                                                                                        self.doctor.get(),
                                                                                                        self.admittedon.get(),
                                                                                                        self.patientno.get(),
                                                                                                        self.dob.get(),
                                                                                                        self.patientadd.get(),
                                                                                                        self.medicine.get(),
                                                                                                        self.dischargedon.get(),
                                                                                                        self.furtherinfo.get(),
                                                                                                        self.bp.get(),
                                                                                                        self.storage.get(),
                                                                                                        self.dailydose.get(),
                                                                                                        self.temp.get()
                                                                                                      
                                                                                                            ))
 

            conn.commit()
            self.fatch_data()
            self.iReset()
            conn.close()
            messagebox.showinfo("Success","Record has been inserted")

    def update_data(self):
        conn=mysql.connector.connect(host='localhost',username='root',password='ok@89',database='v-care')
        my_cursor=conn.cursor()
        my_cursor.execute("update hospital set patientname=%s,patientid=%s,sex=%s,age=%s,disease=%s,doctor=%s,admittedon=%s,patientno=%s,dob=%s,patientadd=%s,medicine=%s,dischargedon=%s  where ref=%s",(
                                                                                
                                                                                    
                                                                                                        self.patientname.get(),
                                                                                                        self.patientid.get(),
                                                                                                        self.sex.get(),
                                                                                                        self.age.get(),
                                                                                                        self.disease.get(),
                                                                                                        self.doctor.get(),
                                                                                                        self.admittedon.get(),
                                                                                                        self.patientno.get(),
                                                                                                        self.dob.get(),
                                                                                                        self.patientadd.get(),
                                                                                                        self.medicine.get(),
                                                                                                        self.dischargedon.get(),
                                                                                                        self.ref.get(),
                                                                                   
                                                                                                     ))
        conn.commit()
        self.fatch_data()
        self.iReset()
        conn.close()
        messagebox.showinfo("UPDATE","Record has been updated successfully")

    def fatch_data(self):
        conn=mysql.connector.connect(host='localhost',username='root',password='ok@89',database='v-care')
        my_cursor=conn.cursor()
        my_cursor.execute("select * from hospital")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.hospital_table.delete(*self.hospital_table.get_children())
            for i in rows:
                self.hospital_table.insert("",END,values=i)
            conn.commit()
        conn.close()
                                                                                           
    
    def iExit(self):
        iExit=messagebox.askyesno("V-CARE","Confirm you want to exit")
        if iExit>0:
            root.destroy()
            return

    def iPrescription(self):
        self.txtPrescription.insert(END,"Patient Name:\t\t\t" + self.patientname.get() + "\n")
        self.txtPrescription.insert(END,"Patient_id:\t\t\t" + self.patientid.get() + "\n")
        self.txtPrescription.insert(END,"Reference No:\t\t\t" + self.ref.get() + "\n")
        self.txtPrescription.insert(END,"Sex:\t\t\t" + self.sex.get() + "\n")
        self.txtPrescription.insert(END,"Age:\t\t\t" + self.age.get() + "\n")
        self.txtPrescription.insert(END,"Disease:\t\t\t" + self.disease.get() + "\n")
        self.txtPrescription.insert(END,"Doctor:\t\t\t" + self.doctor.get() + "\n")
        self.txtPrescription.insert(END,"Admitted_on:\t\t\t" + self.admittedon.get() + "\n")
        self.txtPrescription.insert(END,"Patient_no:\t\t\t" + self.patientno.get() + "\n")
        self.txtPrescription.insert(END,"DOB:\t\t\t" + self.dob.get() + "\n")
        self.txtPrescription.insert(END,"Patient Address:\t\t\t" + self.patientadd.get() + "\n")
        self.txtPrescription.insert(END,"Medication:\t\t\t" + self.medicine.get() + "\n")
        self.txtPrescription.insert(END,"Further Information:\t\t\t" + self.furtherinfo.get() + "\n")
        self.txtPrescription.insert(END,"Blood Pressure:\t\t\t" + self.bp.get() + "\n")
        self.txtPrescription.insert(END,"Storage:\t\t\t" + self.storage.get() + "\n")
        self.txtPrescription.insert(END,"Temperature:\t\t\t" + self.temp.get() + "\n")
        self.txtPrescription.insert(END,"Discharged_on:\t\t\t" + self.dischargedon.get() + "\n")

    def iDelete(self):
        conn=mysql.connector.connect(host='localhost',username='root',password='ok@89',database='v-care')
        my_cursor=conn.cursor()
        query="delete from hospital where ref=%s"
        value=(self.ref.get(),)
        my_cursor.execute(query,value)
                
        conn.commit()
        conn.close()
        self.fatch_data()
        # self.iReset() 
        messagebox.showinfo("DELETE","Patient has been Deleted successfully")
                 
    def iReset(self):
        self.patientname.set("")
        # self.comNameTablet.current(0)
        self.patientid.set("")
        self.ref.set("")
        self.sex.set("")
        self.age.set("")
        self.disease.set("")
        self.doctor.set("")
        self.admittedon.set("")
        self.patientno.set("")
        self.dob.set("")
        self.patientadd.set("")
        self.medicine.set("")
        self.furtherinfo.set("")
        self.bp.set("")
        self.storage.set("")
        self.dailydose.set("")
        self.temp.set("")
        self.dischargedon.set("")
        self.txtPrescription.delete("1.0",END)
    

    def iGraph(self):
        # self.new_win=Toplevel(self.root)
        # self.new_obj=graph(self.new_win)

        # bar chart1
        disease=['Hypertension','Diabetes','Arthritis','Asthma','Dengue Fever','Other']
        fig1, ax1 = plt.subplots()
        ax1.bar(disease,u)
        ax1.set_title("ANALYSIS OF DISEASES")
        ax1.set_xlabel("DISEASES")
        ax1.set_ylabel("NO. OF PATIENTS")

        # bar chart2
        age=['0-10','11-20','21-30','31-40','41-50','51-60','61-70','71-80','81-90','91-100','>100']
        fig2, ax2 = plt.subplots()
        ax2.bar(age,v)
        ax2.set_title("ANALYSIS OF AGE")
        ax2.set_xlabel("AGE")
        ax2.set_ylabel("NO. OF PATIENTS")

        # pie chart
        sex=['Male','Female','Rather not say']
        fig3, ax3 = plt.subplots()
        ax3.pie(w,labels=sex,autopct='%1.1f%%')
        ax3.set_title("ANALYSIS OF SEX")

        class graph:
            def __init__(self,root):
                self.root=root
                # self.root.geometry("1300x600+120+80")
                # self.root.title("Healthcare data analysis         |       Developed by CODER ASSASSINS")
                # self.root.config(bg="white")
                
                
            root = tk.Tk()
            root.title("Healthcare data analysis")
            root.state('zoomed')

            side_frame = tk.Frame(root, bg="#4C2A85")
            side_frame.pack(side="left", fill="y")

            label = tk.Label(side_frame, bg="#4C2A85", fg="#FFF", font=25)
            label.pack(pady=50, padx=20)

            charts_frame = tk.Frame(root)
            charts_frame.pack()

            upper_frame = tk.Frame(charts_frame)
            upper_frame.pack(fill="both", expand=True)

            lower_frame = tk.Frame(charts_frame)
            lower_frame.pack(fill="both", expand=True)

            canvas1 = FigureCanvasTkAgg(fig1, upper_frame)
            canvas1.draw()
            canvas1.get_tk_widget().pack(side="left", fill="both", expand=True)

            canvas2 = FigureCanvasTkAgg(fig2, upper_frame)
            canvas2.draw()
            canvas2.get_tk_widget().pack(side="left", fill="both", expand=True)

            canvas3 = FigureCanvasTkAgg(fig3, lower_frame)
            canvas3.draw()
            canvas3.get_tk_widget().pack(side="left", fill="both",expand=True)
                
        if __name__ == "__main__":
            root=Tk()
            application=graph(root)
            root.mainloop()


if __name__ == "__main__":
    root=Tk()
    application=Hospital(root)
    root.mainloop()

