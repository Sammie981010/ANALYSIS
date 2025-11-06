void main() {
  // List of integers
  List<int> numbers = [3, 12, 45, 8, 150, 99, 7, 200];

  print("Iterating through the list:\n");

  // Loop through each number in the list
  for (int num in numbers) {
    print("Number: $num");

    // Check if number is even or odd
    if (num % 2 == 0) {
      print(" - It is even");
    } else {
      print(" - It is odd");
    }

    // Categorize number using switch-like logic
    switch (num) {
      case >= 1 && <= 10:
        print(" - Category: Small (1–10)");
        break;
      case >= 11 && <= 100:
        print(" - Category: Medium (11–100)");
        break;
      default:
        print(" - Category: Large (101+)");
    }

    print(""); // Blank line for readability
  }
}
