
import subprocess
import sys

def main():
    while True:
        print("\n===== MODULE 7 HANDS-ON LAB =====")
        print("1. Binary Tree Traversals")
        print("2. Height and Size Toolkit")
        print("3. BST from Scratch")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            subprocess.run([sys.executable, "problem1.py"])

        elif choice == "2":
            subprocess.run([sys.executable, "problem2.py"])

        elif choice == "3":
            subprocess.run([sys.executable, "problem3.py"])

        elif choice == "4":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
