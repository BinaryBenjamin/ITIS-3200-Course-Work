'''
# Lab 02 - Hashing Program
# ITIS-3200
# Author: Benjamin LaCroix
# Date: February 8, 2026
# Description: This program is able to hash any file in a chosen directory and store those files
#              and their hashes in a .json file. It can verify the hash values of those files in the 
#              directory based on a generated hash table.
'''

import os
import hashlib
import json

def validate_hashes():
    with open("hash_table.json", "r") as file:
        # Load hash table into array of dictionaries
        old_hash_array = json.load(file)

    # Generate a new array with the hash and file_path for each file.
    new_hash_array = traverse_directory()

    dic_of_new = {}
    dic_of_old = {}

    for dictionary in old_hash_array:
        dic_of_new.update({dictionary['file_path']: dictionary['hash']})
    for dictionary in new_hash_array:
        dic_of_old.update({dictionary['file_path']: dictionary['hash']})

    # Check that hashes match or if a file has been added.
    for file_path in dic_of_new:
        if file_path not in dic_of_old: # If not in old, must be a new file
            print("New file detected!")
        else:
            # File is in old, now check if hash is valid.
            if dic_of_new[file_path] == dic_of_old[file_path]:
                print(f"{file_path} hash is valid")
            else:
                print(f"{file_path} hash is invalid")
    
    # Check for deleted files
    for file_path in dic_of_old:
        if file_path not in dic_of_new:
            print("File deletion detected!")

    

def hash_file(file_path):
    # Creates new hash object with SHA-256 algorithm
    hash_function = hashlib.new('sha256')

    with open(file_path, 'rb') as file:
        # Read file in chunks of 8192 bytes
        while chunk := file.read(8192):
            hash_function.update(chunk)
    # Return hash for file
    return hash_function.hexdigest()

def traverse_directory():
    directory = input("Enter the directory to hash: ")
    hash_array = []

    for root, dirs, files, in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            hash = hash_file(file_path)
            hash_array.append({"file_path": file_path, "hash": hash})

    return hash_array

def generate_table():
    # call traverse_directory to get hashes
    hash_array = traverse_directory()
    
    with open("hash_table.json", "w") as file:
        file.write(json.dumps(hash_array, indent=4))
    # save the hashes to a .json file
    print("Hash table generated")


def main():
    while (True):
        #ask user what operation to perform:
        print('''Please select an operation:
              1. Generate a new hash table
              2. Verify hashes
              3. Exit''')
        choice = input("Enter your choice (1, 2, or 3): ")
        if choice == "1":
            #generate a new hash table
            generate_table()
        elif choice == "2":
            #verify hashes
            print("Verifying hashes...")
            validate_hashes()
        elif choice == "3":
            #exit the program
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

# Start of program
if __name__ == "__main__":
    main()