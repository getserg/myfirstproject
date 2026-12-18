from tkinter import *
from tkinter import ttk
import tkinter as tk
import pymysql

#подключение
def cursor_db(*args):
    connection = pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='1111',
        database='проект н',
        charset='utf8mb4'
    )
    return connection
connection = cursor_db()

root = Tk()
root.configure(bg='skyblue')
root.title('Моя база')

#главная
columns = ("адрес", "колкомнат", "площадь", "цена", "Фамилия", "Имя", "Отчество", "Номер", "start", "end")
t = ttk.Treeview(columns=columns, show="headings")
t.pack(side=RIGHT,anchor=tk.N,pady=10)
t.heading("адрес", text="Адресс")
t.heading("колкомнат", text="Кол.комнат")
t.heading("площадь", text="Плоощадь м2")
t.heading("цена", text="Сумма в меясяц")
t.heading("Фамилия", text="Фамилия")
t.heading("Имя", text="Имя")
t.heading("Отчество", text="Отчество")
t.heading("Номер", text="Номер")
t.heading("start", text="Начало сдачи")
t.heading("end", text="Конец сдачи")

t.column('адрес',width=800)
t.column('колкомнат',width=100)
t.column('площадь',width=100)
t.column('цена',width=100)
t.column('Фамилия',width=100)
t.column('Имя',width=100)
t.column('Отчество',width=100)
t.column('Номер',width=100)
t.column('start',width=100)
t.column('end',width=100)

for i in t.get_children():
    t.delete(i)

with connection.cursor() as cursor:
    cursor.execute("""select adres.id,адрес,колкомнат,площадь,цена,arenda.фамилия,arenda.Имя,arenda.Отчество,arenda.Номер,svazad.start,svazad.end 
from adres
join svazad on adres.id=svazad.Adres_id
join arenda on arenda.id=svazad.Arenda_id""")
#главная^^^

    for element in cursor.fetchall():
        t.insert('', END, iid=str(element[0]), values=element[1:])
#главная^^^

#стиль таблиц
style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview",
                background="skyblue",
                foreground="black",
                rowheight=30,
                fieldbackground="skyblue",
                bordercolor="black",
                borderwidth=6)
style.configure("Treeview.Heading",
                background="white",
                foreground="black",
                font=("Arial", 10, "bold"),
                bordercolor = "black",
                borderwidth = 1)

#мелоч:
#сумма
columns1=('доход')
t_sum=ttk.Treeview(columns=columns1,show="headings")
t_sum.place(x=203,y=407)
t_sum.heading('доход',text='Доход за месяц')

#средняя цены
columns2=('сред')
t_sr=ttk.Treeview(columns=columns2,show="headings")
t_sr.place(x=400,y=407)
t_sr.heading('сред',text='Средняя цена сдачи')

#максимальная цена
columns3=('адрес','м')
t_max=ttk.Treeview(columns=columns3,show="headings")
t_max.place(x=600,y=407)
t_max.heading('м',text='Максимальная цена сдачи')
t_max.heading('адрес',text='Адрес')

#минимальная цена
columns4=('адрес','мин')
t_min=ttk.Treeview(columns=columns4,show="headings")
t_min.place(x=1000,y=407)
t_min.heading('мин',text='Минимальная цена сдачи')
t_min.heading('адрес',text='Адрес')
#мелоч^^^^^

#удобства\запреты
lb=tk.Listbox(width=130,bg='skyblue')
lb.place(x=215,y=233)
lb1=tk.Listbox(width=130,bg='skyblue')
lb1.place(x=1080,y=233)
#листбоксы^^^

#перемещение минитаблиц
drag_data = {"x": 0, "y": 0}
def start_drag(event):
    event.widget.drag_x = event.x
    event.widget.drag_y = event.y

def do_drag(event):
    widget = event.widget
    x = widget.winfo_x() + event.x - widget.drag_x
    y = widget.winfo_y() + event.y - widget.drag_y
    widget.place(x=x, y=y)

t_sum.bind("<Button-3>", start_drag)
t_sum.bind("<B3-Motion>", do_drag)
t_sr.bind("<Button-3>", start_drag)
t_sr.bind("<B3-Motion>", do_drag)
t_max.bind("<Button-3>", start_drag)
t_max.bind("<B3-Motion>", do_drag)
t_min.bind("<Button-3>", start_drag)
t_min.bind("<B3-Motion>", do_drag)
#перемещение^^^^

#fram c добавлением
frame1 = Frame(root, bg="skyblue",width=200,height=1000,relief=SOLID,borderwidth=1)
frame1.pack(fill=BOTH,pady=10)

# добавление адреса
l=tk.Label(frame1,text='Добавить в таблицу адрес',width=27,background='white')
l.place(x=0,y=0)

ld=tk.Label(frame1,text='Добавить адрес',background='skyblue')
ld.place(x=5,y=30)
e=tk.Entry(frame1,width=20)
e.place(x=0,y=50)

ld=tk.Label(frame1,text='Добавить кол. комнат',background='skyblue')
ld.place(x=5,y=80)
e1=tk.Entry(frame1,width=20)
e1.place(x=0,y=100)

ld=tk.Label(frame1,text='Добавить площадь',background='skyblue')
ld.place(x=5,y=130)
e2=tk.Entry(frame1,width=20)
e2.place(x=0,y=150)

ld=tk.Label(frame1,text='Добавить цену',background='skyblue')
ld.place(x=5,y=180)
e3=tk.Entry(frame1,width=20)
e3.place(x=0,y=200)

bb=tk.Button(frame1,text='добавить')
bb.place(x=0,y=230)

# ===== БЛОК: СВЯЗАТЬ ЗАПРЕТ =====
l=tk.Label(frame1,text='Связать запрет',width=27,background='white')
l.place(x=0,y=270)

ld=tk.Label(frame1,text='Выбрать запрет',background='skyblue')
ld.place(x=5,y=300)
c=ttk.Combobox(frame1)
c.place(x=0,y=320)

bb_zapret = tk.Button(frame1, text='Связать запрет')
bb_zapret.place(x=0,y=350)

# ===== БЛОК: СВЯЗАТЬ УДОБСТВО =====
l=tk.Label(frame1,text='Связать удобство',width=27,background='white')
l.place(x=0,y=390)

ld=tk.Label(frame1,text='Выбрать удобство',background='skyblue')
ld.place(x=5,y=420)
c1=ttk.Combobox(frame1)
c1.place(x=0,y=440)

bb_udob = tk.Button(frame1, text='Связать удобство')
bb_udob.place(x=0,y=470)

#смешные рисунки
ca=tk.Canvas(root,width=1800,height=100,background='skyblue',highlightthickness=0)
ca.place(x=216,y=900)
ca.create_rectangle(0, 90, 2000, 180,fill='#532608')
ca.create_rectangle(0, 80, 2000, 90,fill='#2BDB38')

ca.create_rectangle(90, 85, 95, 60,fill='#532608')
ca.create_oval(80,65,105,30, fill="#2BDB38", )

ca.create_rectangle(130, 85, 135, 60,fill='#532608')
ca.create_oval(120,65,145,30, fill="#2BDB38", )

ca.create_rectangle(300, 85, 305, 60,fill='#532608')
ca.create_oval(290,65,315,30, fill="#2BDB38", )

ca.create_rectangle(1000, 85, 1005, 60,fill='#532608')
ca.create_oval(990,65,1015,30, fill="#2BDB38", )

ca.create_rectangle(1040, 85, 1045, 60,fill='#532608')
ca.create_oval(1030,65,1055,30, fill="#2BDB38", )

ca.create_rectangle(1500, 85, 1505, 60,fill='#532608')
ca.create_oval(1490,65,1515,30, fill="#2BDB38", )

ca.create_rectangle(500, 85, 560, 5,fill='#434D50')
ca.create_rectangle(505, 70, 520, 60,fill='#B6D0D8')
ca.create_rectangle(505, 50, 520, 40,fill='#B6D0D8')
ca.create_rectangle(505, 30, 520, 20,fill='#B6D0D8')
ca.create_rectangle(540, 30, 555, 20,fill='#B6D0D8')
ca.create_rectangle(540, 50, 555, 40,fill='#B6D0D8')
ca.create_rectangle(540, 70, 555, 60,fill='#B6D0D8')

ca.create_rectangle(650, 85, 710, 5,fill='#434D50')
ca.create_rectangle(655, 70, 670, 60,fill='#B6D0D8')
ca.create_rectangle(655, 50, 670, 40,fill='#B6D0D8')
ca.create_rectangle(655, 30, 670, 20,fill='#B6D0D8')
ca.create_rectangle(690, 30, 705, 20,fill='#B6D0D8')
ca.create_rectangle(690, 50, 705, 40,fill='#B6D0D8')
ca.create_rectangle(690, 70, 705, 60,fill='#B6D0D8')

ca.create_rectangle(1230, 85, 1280, 78,fill='#434D50')
ca.create_rectangle(1230, 78, 1280, 40,fill='#F2D3F4')
ca.create_polygon(1225, 40, 1255, 10, 1285, 40,fill='#71452C')
ca.create_rectangle(1240, 70, 1250, 55,fill='#B6D0D8')
ca.create_rectangle(1260, 70, 1270, 55,fill='#B6D0D8')

#слонце
sun=tk.Canvas(root,width=100,height=100,background='skyblue',highlightthickness=0)
sun.create_oval(50,80,105,30, fill="#F4CA16",outline='#F4CA16')
sun.create_line(0,40,50,50,fill='#F4CA16',width=3)
sun.create_line(0,75,100,60,fill='#F4CA16',width=3)
sun.create_line(40,100,65,75,fill='#F4CA16',width=3)
sun.create_line(80,100,85,80,fill='#F4CA16',width=3)
sun.create_line(0,10,80,50,fill='#F4CA16',width=3)
sun.create_line(50,5,80,50,fill='#F4CA16',width=3)

sun.place(x=1800,y=400)
#рисунки^^^

#данные в мини таблицах
def meloch():
    with connection.cursor() as cursor:
        cursor.execute("""
        select sum(цена) as доход from adres
        """)
        for element in cursor.fetchall():
            t_sum.insert('', END, iid=str(element[0]), values=element)

    with connection.cursor() as cursor:
        cursor.execute("""
        select avg(цена) as сред from adres
        """)
        for element in cursor.fetchall():
            t_sr.insert('', END, iid=str(element[0]), values=element)

    with connection.cursor() as cursor:
        cursor.execute("""
        select адрес,max(цена) as м from adres where цена=(select max(цена) from adres)
        """)
        for element in cursor.fetchall():
            t_max.insert('', END, iid=str(element[0]), values=element)

    with connection.cursor() as cursor:
        cursor.execute("""
        select адрес,min(цена) as мин from adres where цена= (select min(цена) from adres)
        """)
        for element in cursor.fetchall():
            t_min.insert('', END, iid=str(element[0]), values=element)
meloch()
#данные в мини таблицах

#данные в листбоксах
def on_select(event):
    lb.delete(0, END)
    lb1.delete(0, END)
    selected = t.selection()
    if not selected:
        return

    adres_id = selected[0]

    with connection.cursor() as cursor:
        cursor.execute("""
            select udob.удобство from udob
            join svazu on udob.id=svazu.Udob_id
            WHERE svazu.Adres_id = %s
            """, (adres_id,))
        for row in cursor.fetchall():
            lb.insert(END, f"удобство: {row[0]}")

    with connection.cursor() as cursor:
        cursor.execute("""
            select zapret.запрет from zapret
            join svazz on zapret.id=svazz.Zapret_id
            WHERE svazz.Adres_id = %s
            """, (adres_id,))
        for row in cursor.fetchall():
            lb1.insert(END, f"запрет:{row[0]}")

t.bind("<<TreeviewSelect>>", on_select)

# данные в combobox
def fill_comboboxes():
    with connection.cursor() as cursor:
        cursor.execute("SELECT id, запрет FROM zapret")
        zaprety = cursor.fetchall()
    global zapret_dict
    zapret_dict = {name: id_ for id_, name in zaprety}
    c['values'] = [name for _, name in zaprety]

    with connection.cursor() as cursor:
        cursor.execute("SELECT id, удобство FROM udob")
        udoby = cursor.fetchall()
    global udob_dict
    udob_dict = {name: id_ for id_, name in udoby}
    c1['values'] = [name for _, name in udoby]

fill_comboboxes()

# добавление адреса
def add_adres():
    adres = e.get()
    kol = e1.get()
    plosh = e2.get()
    cena = e3.get()

    if not adres or not kol or not plosh or not cena:
        return

    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO adres (адрес, колкомнат, площадь, цена) VALUES (%s, %s, %s, %s)",
            (adres, kol, plosh, cena)
        )
    connection.commit()

    e.delete(0, END)
    e1.delete(0, END)
    e2.delete(0, END)
    e3.delete(0, END)

    reload_main_table()
    reload_meloch()

bb.config(command=add_adres)

# связывание с запретом
def bind_zapret():
    selected = t.selection()
    adres_id = selected[0]
    zapret_name = c.get()
    zapret_id = zapret_dict[zapret_name]

    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO svazz (Adres_id, Zapret_id) VALUES (%s, %s)",
            (adres_id, zapret_id)
        )
    connection.commit()

    c.set('')
    on_select(None)

bb_zapret.config(command=bind_zapret)

# связывание с удобством
def bind_udob():
    selected = t.selection()
    adres_id = selected[0]
    udob_name = c1.get()
    udob_id = udob_dict[udob_name]

    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO svazu (Adres_id, Udob_id) VALUES (%s, %s)",
            (adres_id, udob_id)
        )
    connection.commit()

    c1.set('')
    on_select(None)

bb_udob.config(command=bind_udob)

# перезагрузка таблиц
def reload_main_table():
    for i in t.get_children():
        t.delete(i)

    with connection.cursor() as cursor:
        cursor.execute("""select adres.id,адрес,колкомнат,площадь,цена,arenda.фамилия,arenda.Имя,arenda.Отчество,arenda.Номер,svazad.start,svazad.end
        from adres
        join svazad on adres.id=svazad.Adres_id
        join arenda on arenda.id=svazad.Arenda_id""")
        for element in cursor.fetchall():
            t.insert('', END, iid=str(element[0]), values=element[1:])

def reload_meloch():
    for i in t_sum.get_children():
        t_sum.delete(i)
    for i in t_sr.get_children():
        t_sr.delete(i)
    for i in t_max.get_children():
        t_max.delete(i)
    for i in t_min.get_children():
        t_min.delete(i)
    meloch()
#перезагрузка таблиц

def on_closing():
    try:
        connection.close()
    except:
        pass
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

root.mainloop()