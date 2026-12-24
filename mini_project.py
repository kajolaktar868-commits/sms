#list:store student names
student_list=["rahim","Nadia","karim"]
#2. TUPLE:store fixed student information 
student_info=("s101","Rahim",85)
#3. DICTIONARY:STROE student details
students={
    "name": "rahim",
    "depermant": "cse",
    "marks": 85,
}
#4 set:store unique depermants
depermants={"cse","eee","bba"}

def main():
    print("student list Data",student_list[1])
    print("student tupple Data", student_info)
    print("student set Data", depermants)
    print("student dic Data", students["marks"])
    print("Data from Dic",students.keys())
    print("Data from Dic",students.values())
    print("Data from Dic",students.items())
    print("Show",students.get("marks","Not found"))

main()


