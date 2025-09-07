#include <iostream>

int main() 
{
	std::string flag = "";
	
	std::string message = "//Dear Mr.Boss Man This new encryption is too good. Its written in C++ PLUS its 20+ lines long. Btw, ur flag is safely encoded with this new encryption: M3`F;3KKg?Tg:*********I Also I EVEN remembered to take out the flag! Am I genius or what...";

	std::cout << "Minion 101's super good encryption\n";
	std::cout << "What would you like to encrypt?\n";
	std::cin >> flag;
	std::string checkflag = ""; 
	for(char& c : flag) {
		c = c-9;
		c = c^2;
		c = (c*3)%64;
		c = c+40;
		c = c^3;
		checkflag += c;
	}
	if(checkflag == "M3`F;3KKg?Tg:*********I") {
		std::cout << "Welcome Boss. You are Mr.Boss Man right?...\n";
	} else{
		std::cout << "Imagine not having a correct flag...\n";
	}
}
