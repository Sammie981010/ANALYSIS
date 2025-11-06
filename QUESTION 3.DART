void main() {
  // Example call to the function
  convertAndDisplay("42");
}

// Function: convertAndDisplay
void convertAndDisplay(String number) {
  // Convert the String to int
  int intValue = int.parse(number);

  // Convert the String to double
  double doubleValue = double.parse(number);

  // Print both values
  print("Converted to int: $intValue");
  print("Converted to double: $doubleValue");
}
