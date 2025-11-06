void main() {
  // -------- IF-ELSE --------
  int number = -5;
  checkNumber(number);

  int age = 20;
  checkVotingEligibility(age);

  // -------- SWITCH CASE --------
  int dayNumber = 3;
  printDayOfWeek(dayNumber);

  // -------- LOOPS --------
  print("\nFor Loop (1 to 10):");
  forLoopExample();

  print("\nWhile Loop (10 to 1):");
  whileLoopExample();

  print("\nDo-While Loop (1 to 5):");
  doWhileLoopExample();
}

// Function to check if number is positive, negative, or zero
void checkNumber(int num) {
  if (num > 0) {
    print("The number is positive.");
  } else if (num < 0) {
    print("The number is negative.");
  } else {
    print("The number is zero.");
  }
}

// Function to verify voting eligibility
void checkVotingEligibility(int age) {
  if (age >= 18) {
    print("You are eligible to vote.");
  } else {
    print("You are not eligible to vote yet.");
  }
}

// Function to print day of the week using switch case
void printDayOfWeek(int day) {
  switch (day) {
    case 1:
      print("Monday");
      break;
    case 2:
      print("Tuesday");
      break;
    case 3:
      print("Wednesday");
      break;
    case 4:
      print("Thursday");
      break;
    case 5:
      print("Friday");
      break;
    case 6:
      print("Saturday");
      break;
    case 7:
      print("Sunday");
      break;
    default:
      print("Invalid day number! Please enter a value between 1 and 7.");
  }
}

// For loop: print 1 to 10
void forLoopExample() {
  for (int i = 1; i <= 10; i++) {
    print(i);
  }
}

// While loop: print 10 to 1
void whileLoopExample() {
  int i = 10;
  while (i >= 1) {
    print(i);
    i--;
  }
}

// Do-While loop: print 1 to 5
void doWhileLoopExample() {
  int i = 1;
  do {
    print(i);
    i++;
  } while (i <= 5);
}
