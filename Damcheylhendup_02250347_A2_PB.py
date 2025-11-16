# sorting_algorithms.py
# Part B: Sorting Algorithms Implementation

def bubble_sort(names):  #This function sorts a list of names using the bubble sort method. It repeatedly compares neighboring items and swaps them if they are in the wrong order. After several passes, all names are arranged in ascending order, and the sorted list is returned.
    n = len(names)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if names[j] > names[j + 1]:
                names[j], names[j + 1] = names[j + 1], names[j]
    return names


def insertion_sort(scores):  #This function uses **insertion sort**, placing each score into its correct position.
                              #  And in the sorted part of the list until the entire list is ordered.

    for i in range(1, len(scores)):
        key = scores[i]
        j = i - 1
        while j >= 0 and key < scores[j]:
            scores[j + 1] = scores[j]
            j -= 1
        scores[j + 1] = key
    return scores


def quick_sort(prices, recursive_counter):  #This function sorts a list using quick sort. It picks a pivot, divides the list into smaller parts (less than, equal to, and greater than the pivot), and then recursively sorts the smaller parts. Each recursive call is counted. Finally, all parts are combined to produce the fully sorted list.
    if len(prices) <= 1:
        return prices, recursive_counter

    pivot = prices[len(prices) // 2]
    left = [x for x in prices if x < pivot]
    middle = [x for x in prices if x == pivot]
    right = [x for x in prices if x > pivot]

    recursive_counter[0] += 1
    left_sorted, recursive_counter = quick_sort(left, recursive_counter)
    right_sorted, recursive_counter = quick_sort(right, recursive_counter)

    return left_sorted + middle + right_sorted, recursive_counter


def bubble_sort_names():  #This function stores a predefined list of student names, displays the original list, and then applies the bubble sort algorithm to sort the names alphabetically. It prints the sorted list after the sorting process is finished.
    students = ["Kado", "Bobchu", "Zamu", "Nado", "Lemo", "Tashi", "Pema", "Deki",
                "Sonam", "Chimi", "Karma", "Yeshi", "Ugyen", "Tshering", "Wangmo"]

    print("\nOriginal student list:", students)
    print("\nPerforming Bubble Sort...")
    sorted_students = bubble_sort(students.copy())
    print("Sorted student list:", sorted_students)


def insertion_sort_scores():  #This function begins with a list of test scores, displays them, and then sorts the list using insertion sort. After sorting, it prints the ordered scores and then shows the top five highest scores by taking the last five elements from the sorted list in reverse order.
    scores = [78, 45, 92, 67, 88, 54, 73, 82, 91, 59, 76, 85, 48, 93, 71, 89, 57, 80, 69, 62]

    print("\nOriginal test scores:", scores)
    print("\nPerforming Insertion Sort...")
    sorted_scores = insertion_sort(scores.copy())
    print("Sorted test scores:", sorted_scores)

    print("\nTop 5 Scores:")
    for i, score in enumerate(sorted_scores[-1:-6:-1], 1):
        print(f"{i}. {score}")


def quick_sort_prices():  #This function starts with a list of book prices, displays the original list, and then sorts it using quick sort, while keeping track of how many recursive calls occur. After sorting, it prints the sorted prices and the total number of recursive calls made during the process.
    prices = [450, 230, 678, 125, 890, 399, 512, 640, 299, 720, 155, 845, 310, 560, 450]

    print("\nOriginal book prices:", prices)
    print("\nPerforming Quick Sort...")
    recursive_counter = [0]
    sorted_prices, recursive_counter = quick_sort(prices.copy(), recursive_counter)
    print("Sorted book prices:", sorted_prices)
    print("Number of recursive calls:", recursive_counter[0])


def main():
        while True:      #This function provides a menu-driven interface for users to select and execute different sorting algorithms (Bubble Sort, Insertion Sort, Quick Sort). It repeatedly displays the menu until the user chooses to exit, allowing multiple sorting operations in one session.
            print("\n=== Sorting Algorithms Menu ===")
            print("1. Bubble Sort - Sort Student Names")
            print("2. Insertion Sort - Sort Test Scores")
            print("3. Quick Sort - Sort Book Prices")
            print("4. Exit program")

            choice = input("\nEnter your choice (1-4): ")

            if choice == '1':
                bubble_sort_names()
            elif choice == '2':
                insertion_sort_scores()
            elif choice == '3':
                quick_sort_prices()
            elif choice == '4':
                print("\nThank you for using the sorting program!")
                break
            else:
                print("\nInvalid choice! Please enter a number from 1 to 4.")

            again = input("\nWould you like to perform another sort? (y/n): ").lower()
            if again != 'y':
                print("\nThank you for using the sorting program!")
                break


if __name__ == "__main__":
    main()
