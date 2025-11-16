# ==============================
# Part A: Searching Algorithms
# ==============================

def linear_search(student_ids, target):
    comparisons = 0 #this variable counts how many comparison the algorithmmakes while searching for target.
    for i in range(len(student_ids)): #The loop goes through every index of the list from 0 to len(student_ids) - 1
        comparisons += 1 #Each time an element is checked, we add 1 to the comparison counter
        if student_ids[i] == target: #is target found it will return i + 1 or else -1.
            return i + 1, comparisons
    return -1, comparisons


def binary_search(scores, target):   #
    left, right = 0, len(scores) - 1  # this mark the current serach range
    comparisons = 0
    while left <= right:
        comparisons += 1 #Increase comparison count 
        mid = (left + right) // 2  #find the middle index of the current search range
        if scores[mid] == target:  #If the middle value matches the target → return its position and comparison count.
            return mid + 1, comparisons
        elif scores[mid] < target:  #If the middle value is smaller → search the right half
            left = mid + 1
        else:  #If larger → search the left half.
            right = mid - 1
    return -1, comparisons


def searching_program(): #id list and scores list
    student_ids = [1001, 1005, 1002, 1008, 1003, 1010, 1004, 1009, 1007, 1012,
                   1011, 1015, 1014, 1013, 1017, 1016, 1018, 1019, 1020, 1006]

    scores = [45, 52, 58, 63, 67, 72, 75, 78, 82, 85, 88, 90, 92, 95, 98, 99, 100, 102, 104, 110]

    while True: #This part of the program creates an infinite loop that repeatedly displays a menu with three options
        print("\n=== Searching Algorithms Menu ===")
        print("1. Linear Search - Find Student ID")
        print("2. Binary Search - Find Score")
        print("3. Exit program")

        choice = input("Enter your choice: ")

        if choice == '1':  #This block runs when the user selects option 1
            print(f"\nSearching in the list: {student_ids}")
            target = int(input("Enter Student ID to search: "))
            pos, comps = linear_search(student_ids, target)
            if pos != -1:
                print(f"Result: Student ID {target} found at position {pos} Comparisons made: {comps}")
            else:
                print(f"Result: Student ID {target} not found. Comparisons made: {comps}")

        elif choice == '2': #This block runs when the user selects option 2
            print(f"\nSorted scores: {scores}")
            target = int(input("Enter score to search: "))
            pos, comps = binary_search(scores, target)
            if pos != -1:
                print(f"Result: Score {target} found at position {pos} Comparisons made: {comps}")
            else:
                print(f"Result: Score {target} not found. Comparisons made: {comps}")

        elif choice == '3': #This block runs when the user selects option 3
            print("\nThank you for using the search program!")
            break

        else: #This block runs when the user enters an invalid choice
            print("Invalid choice. Please select 1-3.")
            continue

        again = input("\nWould you like to perform another search? (y/n): ").lower()
        if again != 'y':
            print("\nThank you for using the search program!")
            break


if __name__ == "__main__":
    searching_program()




