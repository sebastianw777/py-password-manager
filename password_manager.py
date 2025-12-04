import random
import os
import time
from getpass import getpass
from cryptography.fernet import Fernet
import json

PASS_FILE = "pass.json"
KEY_FILE = "master.key"
CHAR = "QWERTYUIOPASDFGHJKLZXCVBNMqwertyuiopasdfghjklzxcvbnm!@#$%^&*1234567890"

def clear():
    os.system("clear || cls")

def load_pass_file():
    if os.path.exists(PASS_FILE):
        with open(PASS_FILE, "r") as f:
            return json.load(f)
    else:
        return {"encrypted_master": "", "passwords": []}

def save_pass_file(data):
    with open(PASS_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_master_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        return key
    
def menu():
    clear()
    print("PASSWORD MANAGER")
    print("[1] - Create password")
    print("[2] - View passwords")
    print("[3] - Change master password")
    select = input("Select: ")
    if select == "1":
        menu_generate()
    elif select == "2":
        menu_show()
    elif select == "3":
        set_master_password()
    else:
        print("Incorrect choice")
        time.sleep(1)
        menu()

def menu_generate():
    clear()
    try:
        length = int(input("Set password length: "))
    except ValueError:
        print("Write a number")
        time.sleep(1)
        menu_generate()
        return
    if length < 3 or length > 200:
        print("Possible value 3-200")
        time.sleep(1)
        menu_generate()
    else:
        generate(length)

def generate(length):
    password = "".join(random.choices(CHAR, k=length))
    print("Generated password:", password)
    save_password(password)
    
def save_password(password):
    save_choice = input("Save password? Y/N: ").lower()
    if save_choice == "y":
        desc_choice = input("Add descreption to password? Y/N: ").lower()
        desc = ""
        if desc_choice == "y":
            desc = input("Add descreption: ")
        data = load_pass_file()
        key = load_master_key()
        f = Fernet(key)
        encrypted = f.encrypt(password.encode()).decode()
        data["passwords"].append({
            "password": encrypted,
            "description": desc
        })
        save_pass_file(data)
        print("Password saved!")
        time.sleep(1)
        menu()
    else:
        menu()

def menu_show():
    data = load_pass_file()
    if data["encrypted_master"]:
        typed = getpass("Master password: ")
        key = load_master_key()
        f = Fernet(key)
        try:
            decrypted = f.decrypt(data["encrypted_master"].encode()).decode()
            if typed != decrypted:
                print("Wrong password")
                input("ENTER...")
                menu()
        except Exception as e:
            print("Cryptography error:", e)
            input("ENTER...")
            menu()
    show_passwords()

def set_master_password():
    data = load_pass_file()
    key = load_master_key()
    f = Fernet(key)
    if data["encrypted_master"]:
        typed = getpass("Enter current master password: ")
        try:
            decrypted = f.decrypt(data["encrypted_master"].encode()).decode()
            if typed != decrypted:
                print("Wrong password")
                input("Press ENTER...")
                menu()
        except Exception as e:
            print("Decryption error:", e)
            input("Press ENTER...")
            menu()
    master = getpass("Enter new master password: ")
    encrypted_master = f.encrypt(master.encode()).decode()
    data["encrypted_master"] = encrypted_master
    save_pass_file(data)
    print("Master password set")
    input("Press ENTER...")
    menu()

def show_passwords():
    clear()
    data = load_pass_file()
    key = load_master_key()
    f = Fernet(key)
    for entry in data['passwords']:
        decrypted_pass = f.decrypt(entry["password"].encode()).decode()
        print("Description:", entry['description'])
        print("Password:", decrypted_pass)
        print("-" * 30)
    input("Press ENTER to continue...")
    menu()

menu()
