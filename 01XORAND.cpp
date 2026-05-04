#include <iostream>
using namespace std;

int main() {
  string str = "Hello World";

  cout << "Original String: " << str << endl;

  cout << "After AND with 127:\n";
  for (char c : str) {
    cout << char(c & 127);
  }

  cout << "\nAfter XOR with 127:\n";
  for (char c : str) {
    cout << char(c ^ 127);
  }

  return 0;
}
