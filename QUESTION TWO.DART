void main() {
  // Example values
  String numberString = "42";
  int numberInt = 25;

  // Convert String → int
  int convertedInt = stringToInt(numberString);
  print("String to int: $convertedInt");

  // Convert String → double
  double convertedDouble = stringToDouble(numberString);
  print("String to double: $convertedDouble");

  // Convert int → String
  String convertedString = intToString(numberInt);
  print("Int to String: $convertedString");

  // Convert int → double
  double convertedToDouble = intToDouble(numberInt);
  print("Int to double: $convertedToDouble");
}

// Function: Convert String → int
int stringToInt(String value) {
  return int.parse(value);
}

// Function: Convert String → double
double stringToDouble(String value) {
  return double.parse(value);
}

// Function: Convert int → String
String intToString(int value) {
  return value.toString();
}

// Function: Convert int → double
double intToDouble(int value) {
  return value.toDouble();
}
