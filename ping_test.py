#!/usr/bin/python3
# Adam Moughrabi 09/11/2025

import os
import subprocess

# This method clears the terminal so it is ready for use.
def clear_terminal():
    os.system("clear")

# This method locates the default gateway of this device.
def locate_gateway():

    try:
        ip = subprocess.check_output("ip r | grep default | awk '{print $3}'", shell = True, text = True)
        return ip.strip()
    except subprocess.CalledProcessError:
        return "Default gateway can not be found."
    
# This method sends a ping to target ip address with a count of 4 ICMP echo messages.
def ping_ip(target):
    try:
        subprocess.run(["ping", "-c", "4", target], check=True)
    except subprocess.CalledProcessError:
        print("Ping to", target, "Failed")

def main():
    find_gateway = locate_gateway()
    
    while True:
        clear_terminal()
        print("1. Display Default Gateway\n" \
              "2. Test Local Connectivity\n" \
              "3. Test Remote Connectivity\n" \
              "4. Test DNS Resolution\n" \
              "5. Exit/Quit the script")
        user = input("Enter a value 1-5 to run a test: ")

        if user == "1":
            print(find_gateway)
        elif user == "2":
            print("Testing local connectivity...")
            ping_ip(find_gateway)
        elif user == "3":
            print("Testing remote connectivity...")
            ping_ip("129.21.3.17")
        elif user == "4":
            print("Testing DNS resolution...")
            ping_ip("www.google.com")
        elif user == "5":
            print("Closing Program")
            break
        else:
            "Input invalid. Please try again."
    
        input("Press enter to continue")
    

if __name__ == "__main__":
    main()

        
        
        

        