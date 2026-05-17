from tkinter import *
from tkinter.messagebox import *
from tkinter.scrolledtext import *
from sqlite3 import *

	
def ma():
	mw.withdraw()
	aw.deiconify()
def am():
	aw.withdraw()
	mw.deiconify()
def mv():
	mw.withdraw()
	vw.deiconify()
	view()
def vm():
	vw.withdraw()
	mw.deiconify()
def mu():
	mw.withdraw()
	uw.deiconify()
def um():
	uw.withdraw()
	mw.deiconify()
def md():
	mw.withdraw()
	dw.deiconify()

def dm():
	dw.withdraw()
	mw.deiconify()

def save():
	try:
		rno=int(aw_ent_rno.get())
	except ValueError:
		showerror("rno issue","Please enter integer ")
		aw_ent_rno.delete(0,END)
		aw_ent_rno.focus()
		return

	if rno<1:
		showerror("rno issue","Roll Number should be positive")
		aw_ent_rno.delete(0,END)
		aw_ent_rno.focus()
		return

	name=aw_ent_name.get()
	if name=="":
		showerror("name issue","Name should not be empty")
		aw_ent_name.focus()
		return
	if not name.isalpha():
		showerror("name issue","Name should contain only alphabets")
		aw_ent_name.delete(0,END)
		aw_ent_name.focus()
		return
	try:
		s1=float(aw_ent_s1.get())
	except ValueError:
		showerror("marks issue","Please enter number ")
		aw_ent_s1.delete(0,END)
		aw_ent_s1.focus()
		return
	
	try:
		s2=float(aw_ent_s2.get())
	except ValueError:
		showerror("marks issue","Please enter number ")
		aw_ent_s2.delete(0,END)
		aw_ent_s2.focus()
		return
	try:
		s3=float(aw_ent_s3.get())
	except ValueError:
		showerror("marks issue","Please enter number ")
		aw_ent_s3.delete(0,END)
		aw_ent_s3.focus()
		return
	
	con=None #initialize connection
	try:
		con=connect("sms.db")
		sql="insert into student values('%d','%s','%f','%f','%f')"
		cursor=con.cursor()
		cursor.execute(sql%(rno,name,s1,s2,s3))
		con.commit() #saves changes permanently in db
		showinfo("success","record created")
		aw_ent_rno.delete(0,END)
		aw_ent_name.delete(0,END)
		aw_ent_s1.delete(0,END)
		aw_ent_s2.delete(0,END)
		aw_ent_s3.delete(0,END)
		aw_ent_rno.focus()

	except Exception as e:
		con.rollback()
		showerror("issue","Roll No already exists")
	finally:
		if con is not None:
			con.close()

def view():
	vw_st_data.delete(1.0,END)
	con=None
	try:
		con=connect("sms.db")
		sql="select * from student order by rno asc"
		cursor=con.cursor()
		cursor.execute(sql)
		data=cursor.fetchall()
		info=""
		for d in data:
			info=info+"rno="+str(d[0])+"\t"+" name="+str(d[1])+"\t"+"   s1="+str(d[2])+"\t"+" s2="+str(d[3])+"\t"+" s3="+str(d[4])+"\n"
		vw_st_data.insert(1.0,info)

	except Exception as e:
		showerror("issue",str(e))
	finally:
		if con is not None:
			con.close()

def update():
	try:
		rno=int(uw_ent_rno.get())
	except ValueError:
		showerror("rno issue","Please enter integer")
		print(e)
		uw_ent_rno.delete(0,END)
		uw_ent_rno.focus()
		return

	if rno<1:
		showerror("rno issue","Roll Number should be positive")
		uw_ent_rno.delete(0,END)
		uw_ent_rno.focus()
		return

	name=uw_ent_name.get()
	if name=="":
		showerror("name issue","Name should not be empty")
		uw_ent_name.focus()
		return
	if not name.isalpha():
		showerror("name issue","Name should contain only alphabets")
		uw_ent_name.delete(0,END)
		uw_ent_name.focus()
		return
	try:
		s1=float(uw_ent_s1.get())
	except ValueError:
		showerror("marks issue","Please enter number ")
		uw_ent_s1.delete(0,END)
		uw_ent_s1.focus()
		return
	
	try:
		s2=float(uw_ent_s2.get())
	except ValueError:
		showerror("marks issue","Please enter number ")
		uw_ent_s2.delete(0,END)
		uw_ent_s2.focus()
		return
	try:
		s3=float(uw_ent_s3.get())
	except ValueError:
		showerror("marks issue","Please enter number ")
		uw_ent_s3.delete(0,END)
		uw_ent_s3.focus()
		return
	
	con=None
	try:
		con=connect("sms.db")
		cursor=con.cursor()
		cursor.execute("select * from student where rno=?",(rno,))
		res=cursor.fetchone()
		if res:
			sql="update student set name='%s',s1='%f',s2='%f',s3='%f' where rno='%d'"
			cursor.execute(sql%(name,s1,s2,s3,rno))
			con.commit()
			showinfo("success","record updated")
			uw_ent_rno.delete(0,END)
			uw_ent_name.delete(0,END)
			uw_ent_s1.delete(0,END)
			uw_ent_s2.delete(0,END)
			uw_ent_s3.delete(0,END)
			uw_ent_rno.focus()
		else:
			showerror("Roll No error","Roll No does not exists")
			uw_ent_rno.delete(0,END)
			uw_ent_name.delete(0,END)
			uw_ent_s1.delete(0,END)
			uw_ent_s2.delete(0,END)
			uw_ent_s3.delete(0,END)
			uw_ent_rno.focus()

	except Exception as e:
		con.rollback()
		showerror("issue",str(e))
		print(e)
	finally:
		if con is not None:
			con.close()

def delete():
	rno=int(dw_ent_rno.get())
	con=None
	try:
		con=connect("sms.db")
		cursor=con.cursor()
		cursor.execute("select * from student where rno = ?", (rno,))
		res=cursor.fetchone()
		if res:
			sql="delete from student where rno=%d"
			cursor.execute(sql%(rno))
			con.commit()
			showinfo("Success","Record Deleted!")
			print("Record deleted")

		else:
			showerror("Roll No error","Roll Number does not exists!")
		dw_ent_rno.delete(0,END)
		dw_ent_rno.focus()
	except Exception as e:
		con.rollback()
		print("issue",e)
	finally:
		if con is not None:
			con.close()
	
mw=Tk()
mw.title("S.M.S")
mw.geometry("900x600+100+20")
mw.configure(bg="#FAD0C4")
mw.resizable(False,False)
f=("Cambria",20,"bold")

mw_label_header=Label(mw,text="Student Management System!",font=("Georgia",30,"bold"),bg="#FAD0C4").place(x=160,y=50)

mw_btn_add=Button(mw,text="Add",font=f,bg="beige",activebackground="#FAD0C4",width=10,command=ma)
mw_btn_view=Button(mw,text="View",font=f,width=10,bg="beige",activebackground="#FAD0C4",command=mv)
mw_btn_upd=Button(mw,text="Update",font=f,width=10,bg="beige",activebackground="#FAD0C4",command=mu)
mw_btn_del=Button(mw,text="Delete",font=f,width=10,bg="beige",activebackground="#FAD0C4",command=md)
mw_btn_add.place(x=250,y=150)
mw_btn_view.place(x=450,y=150)
mw_btn_upd.place(x=250, y=250)
mw_btn_del.place(x=450, y=250)

aw=Toplevel() #add window
aw.title("Add Student ")
aw.geometry("900x900+300+50")
aw.configure(bg="#FFFF99")

aw_lab_rno=Label(aw,text="Enter Roll No : ",font=("Georgia",20,"bold"),bg="#FFFF99")
aw_ent_rno=Entry(aw,font=f,width=40,bg="beige")
aw_lab_name=Label(aw,text="Enter Name : ",font=("Georgia",20,"bold"),bg="#FFFF99")
aw_ent_name=Entry(aw,font=f,width=40,bg="beige")
aw_lab_s1=Label(aw,text="Enter Subject Marks 1 :",font=("Georgia",20,"bold"),bg="#FFFF99")
aw_ent_s1=Entry(aw,font=f,width=40,bg="beige")
aw_lab_s2=Label(aw,text="Enter Subject Marks 2 : ",font=("Georgia",20,"bold"),bg="#FFFF99")
aw_ent_s2=Entry(aw,font=f,width=40,bg="beige")
aw_lab_s3=Label(aw,text="Enter Subject Marks 3 : ",font=("Georgia",20,"bold"),bg="#FFFF99")
aw_ent_s3=Entry(aw,font=f,width=40,bg="beige")

aw_btn_save=Button(aw,text="Save",font=("Comic Sans MS",20,"bold"),bg="beige",  activebackground="gray",width=10,command=save)
aw_btn_back=Button(aw,text="Back",font=("Comic Sans MS",20,"bold"),bg="beige",activebackground="#FFFF99",width=10,command=am)

aw_lab_rno.pack(pady=2)
aw_ent_rno.pack(pady=5)
aw_lab_name.pack(pady=5)
aw_ent_name.pack(pady=5)
aw_lab_s1.pack(pady=5)
aw_ent_s1.pack(pady=5)
aw_lab_s2.pack(pady=5)
aw_ent_s2.pack(pady=5)
aw_lab_s3.pack(pady=5)
aw_ent_s3.pack(pady=5)
aw_btn_save.pack(pady=5)
aw_btn_back.pack(pady=5)

aw.withdraw()

vw=Toplevel()
vw.title("View Student")
vw.geometry("900x600+300+20")
vw.configure(bg="#FFFF99")

vw_st_data=ScrolledText(vw,width=60,height=10,font=("Cambria",15),bg="lightyellow")
vw_btn_back=Button(vw,text="Back to Main",font=("Georgia",20,"bold"),bg="beige",command=vm)
vw_st_data.pack(padx=10,pady=10)
vw_btn_back.pack(pady=10)

vw.withdraw()

uw=Toplevel()		
uw.title("Update Student")
uw.geometry("800x800+300+20")
uw.configure(bg="#FFFF99")

uw_lab_rno=Label(uw,text="Enter Roll No : ",font=("Georgia",20,"bold"),bg="#FFFF99")
uw_ent_rno=Entry(uw,font=f,width=40)
uw_lab_name=Label(uw,text="Enter Name : ",font=("Georgia",20,"bold"),bg="#FFFF99")
uw_ent_name=Entry(uw,font=f,width=40)
uw_lab_s1=Label(uw,text="Enter Subject Marks 1 :",font=("Georgia",20,"bold"),bg="#FFFF99")
uw_ent_s1=Entry(uw,font=f,width=40)
uw_lab_s2=Label(uw,text="Enter Subject Marks 2 : ",font=("Georgia",20,"bold"),bg="#FFFF99")
uw_ent_s2=Entry(uw,font=f,width=40)
uw_lab_s3=Label(uw,text="Enter Subject Marks 3 : ",font=("Georgia",20,"bold"),bg="#FFFF99")
uw_ent_s3=Entry(uw,font=f,width=40)

uw_btn_save=Button(uw,text="Save",font=("Comic Sans MS",20,"bold"),bg="beige",  activebackground="gray",width=10,command=update)
uw_btn_back=Button(uw,text="Back",font=("Comic Sans MS",20,"bold"),bg="beige",activebackground="lightgray",width=10,command=am)

uw_lab_rno.pack(pady=2)
uw_ent_rno.pack(pady=5)
uw_lab_name.pack(pady=5)
uw_ent_name.pack(pady=5)
uw_lab_s1.pack(pady=5)
uw_ent_s1.pack(pady=5)
uw_lab_s2.pack(pady=5)
uw_ent_s2.pack(pady=5)
uw_lab_s3.pack(pady=5)
uw_ent_s3.pack(pady=5)
uw_btn_save.pack(pady=5)
uw_btn_back.pack(pady=5)

uw.withdraw()

dw=Toplevel()		
dw.title("Delete Student")
dw.geometry("800x600+300+20")
dw.configure(bg="#FFCCCB")

dw_lab_rno=Label(dw,text="Enter Roll No : ",font=("Georgia",20,"bold"),bg="#FFCCCB")
dw_ent_rno=Entry(dw,font=("Georgia",20,"bold"))
dw_btn_save=Button(dw,text="Save",font=("Georgia",20,"bold"),fg="white",bg="red",command=delete)
dw_btn_back=Button(dw,text="Back",font=("Georgia",20,"bold"),bg="#FFFF99",command=dm)


dw_lab_rno.pack(pady=5)
dw_ent_rno.pack(pady=5)
dw_btn_save.pack(pady=5)
dw_btn_back.pack(pady=5)

dw.withdraw()


mw.mainloop()