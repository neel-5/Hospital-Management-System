# from tkinter import*
# import tkinter as tk
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# import matplotlib.pyplot as plt
# import mysql.connector as c
# from v_caredata import u,v,w

# # bar chart1
# disease=['Hypertension','Diabetes','Arthritis','Asthma','Dengue Fever','Other']
# fig1, ax1 = plt.subplots()
# ax1.bar(disease,u)
# ax1.set_title("ANALYSIS OF DISEASES")
# ax1.set_xlabel("DISEASES")
# ax1.set_ylabel("NO. OF PATIENTS")

# # bar chart2
# age=['0-10','11-20','21-30','31-40','41-50','51-60','61-70','71-80','81-90','91-100','>100']
# fig2, ax2 = plt.subplots()
# ax2.bar(age,v)
# ax2.set_title("ANALYSIS OF AGE")
# ax2.set_xlabel("AGE")
# ax2.set_ylabel("NO. OF PATIENTS")

# # pie chart
# sex=['Male','Female','Rather not say']
# fig3, ax3 = plt.subplots()
# ax3.pie(w,labels=sex,autopct='%1.1f%%')
# ax3.set_title("ANALYSIS OF SEX")

# class graph:
#     def __init__(self,root):
#         self.root=root
#         self.root.geometry("1300x600+120+80")
#         self.root.title("Healthcare data analysis         |       Developed by CODER ASSASSINS")
#         self.root.config(bg="white")
        
         
    # root = tk.Tk()
    # root.title("Dashboard")
    # root.state('zoomed')

    # side_frame = tk.Frame(root, bg="#4C2A85")
    # side_frame.pack(side="left", fill="y")

    # label = tk.Label(side_frame, text="Dashboard", bg="#4C2A85", fg="#FFF", font=25)
    # label.pack(pady=50, padx=20)

    # charts_frame = tk.Frame(root)
    # charts_frame.pack()

    # upper_frame = tk.Frame(charts_frame)
    # upper_frame.pack(fill="both", expand=True)

    # canvas1 = FigureCanvasTkAgg(fig1, upper_frame)
    # canvas1.draw()
    # canvas1.get_tk_widget().pack(side="left", fill="both", expand=True)

    # canvas2 = FigureCanvasTkAgg(fig2, upper_frame)
    # canvas2.draw()
    # canvas2.get_tk_widget().pack(side="left", fill="both", expand=True)

    # canvas3 = FigureCanvasTkAgg(fig3, upper_frame)
    # canvas3.draw()
    # canvas3.get_tk_widget().pack(side="left", fill="both",expand=True)
          
# if __name__ == "__main__":
#     root=Tk()
#     application=graph(root)
#     root.mainloop()