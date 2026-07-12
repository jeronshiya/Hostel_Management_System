
from datetime import datetime
students=[]
rooms=[str(i) for i in range(101,301)]
outpasses=[]
ADMIN_PASSWORD="admin123"
def add_student():
    name=input("Name: ")
    reg=input("Register No: ")
    if not rooms:
        print("No rooms available"); return
    room=rooms.pop(0)
    students.append({"name":name,"reg":reg,"room":room,"attendance":"Present","mess":"Present"})
    print("Student Added. Room:",room)
def view_students():
    if not students:
        print("No students"); return
    for s in students:
        print(s)
def search_student():
    reg=input("Register No: ")
    for s in students:
        if s["reg"]==reg:
            print(s); return
    print("Not found")
def delete_student():
    reg=input("Register No: ")
    for s in students:
        if s["reg"]==reg:
            rooms.append(s["room"])
            students.remove(s)
            print("Deleted"); return
    print("Not found")
def apply_outpass():
    reg = input("Register No: ")
    name = input("Name: ")

    # Out Date
    while True:
        out_date = input("Out Date (DD/MM/YYYY): ")

        if len(out_date) != 8 or not out_date.isdigit():
            print("Invalid! Example: 12072026")
            continue

        out_date = out_date[:2] + "-" + out_date[2:4] + "-" + out_date[4:]

        try:
            datetime.strptime(out_date, "%d-%m-%Y")
            break
        except ValueError:
            print("Invalid Date!")

    # Out Time
    while True:
        out_time = input("Out Time (HH:MM): ")

        if len(out_time) != 4 or not out_time.isdigit():
            print("Invalid! Example: 1030")
            continue

        out_time = out_time[:2] + ":" + out_time[2:]

        try:
            datetime.strptime(out_time, "%H:%M")
            break
        except ValueError:
            print("Invalid Time!")

    # In Date
    while True:
        in_date = input("In Date (DD/MM/YYYY): ")

        if len(in_date) != 8 or not in_date.isdigit():
            print("Invalid! Example: 13072026")
            continue

        in_date = in_date[:2] + "-" + in_date[2:4] + "-" + in_date[4:]

        try:
            datetime.strptime(in_date, "%d-%m-%Y")
            break
        except ValueError:
            print("Invalid Date!")

    # In Time
    while True:
        in_time = input("In Time (HH:MM): ")

        if len(in_time) != 4 or not in_time.isdigit():
            print("Invalid! Example: 1830")
            continue

        in_time = in_time[:2] + ":" + in_time[2:]

        try:
            datetime.strptime(in_time, "%H:%M")
            break
        except ValueError:
            print("Invalid Time!")
    reason = input("Reason: ")
    out_datetime = datetime.strptime(
        out_date + " " + out_time,
        "%d-%m-%Y %H:%M"
    )
    in_datetime = datetime.strptime(
        in_date + " " + in_time,
        "%d-%m-%Y %H:%M"
    )
    if in_datetime <= out_datetime:
        print("In Date & Time must be greater than Out Date & Time.")
        return
    outpasses.append({
        "reg": reg,
        "name": name,
        "out_date": out_date,
        "out_time": out_time,
        "in_date": in_date,
        "in_time": in_time,
        "reason": reason,
        "status": "Pending"
    })
    print("Outpass Applied Successfully")
while True:
    print("\n1.Student\n2.Admin\n3.Exit")
    ch=input("Choice: ")
    if ch=="1":
        while True:
            print("\n1.Apply Outpass\n2.Back")
            c=input("Choice: ")
            if c=="1":
                apply_outpass()
            else:
                break
    elif ch=="2":
        if input("Password: ")!=ADMIN_PASSWORD:
            print("Wrong Password"); continue
        while True:
            print("\n1.Add Student\n2.View Students\n3.Search Student\n4.Delete Student\n5.View Outpasses\n6.Approve/Reject\n7.Back")
            a=input("Choice: ")
            if a=="1": add_student()
            elif a=="2": view_students()
            elif a=="3": search_student()
            elif a=="4": delete_student()
            elif a=="5":
                for o in outpasses: print(o)
            elif a=="6":
                reg=input("Register No: ")
                for o in outpasses:
                    if o["reg"]==reg:
                        o["status"]="Accepted" if input("A/R: ").upper()=="A" else "Rejected"
                        print("Updated")
                        break
            elif a=="7":
                break
    elif ch=="3":
        break
