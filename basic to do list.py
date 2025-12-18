"""to do list app """

import json



# This function loads the list from json file


def load_tasks():
    global tasks
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []
# This func saves the list in our json file


def save_tasks():
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=1)


load_tasks()
print("To-do list uygulamasına hoşgeldiniz. \n Yapmak istediğiniz işlemin numarasını yazınız. \n 1 > Listeyi görüntüle \n 2 > Görev ekleme \n 3 > Görev silme \n 0 ile çıkış yapabilirsiniz:")


def add_tasks():
    # Input the tasks name
    taskItem = str(input("Eklemek istediğiniz görevi yazınız. :"))
    tasks.append(taskItem)
    print("Yeni liste:")  # Prints the list
    show_tasklist()


def del_tasks():
    show_tasklist()
    try:
        number = int(input("Silmek istediğiniz görevin numarasını girin: "))
        if 1 <= number <= len(tasks):
            removed= tasks.pop(number-1)
            print(f"Silinen görev : {removed}")
            save_tasks()
        else:
            print("Geçersiz numara")
            
    except ValueError:
        print("Lütfen sayı girin.")
        
        
        


#Prints the list
def show_tasklist():
    global tasks
    if not tasks:
        print("Liste boş.")  #Prints this if the list is empty
    else:
        print("Görevler:")
        for index, task in enumerate(tasks, start=1):   #Prints the list with index numbers,starts from 1
            print(f"{index} : {task}")
        


while True:
    inputcheck = int(input("Seçtiğiniz işlemi giriniz:"))

    if inputcheck == 1:
        show_tasklist()
    elif inputcheck == 2:
        add_tasks()
    elif inputcheck == 3:
        del_tasks()
    elif inputcheck == 0:
        save_tasks()
        print("Programdan çıkılıyor...")
        break
    else:
        print("Geçersiz işlem")
