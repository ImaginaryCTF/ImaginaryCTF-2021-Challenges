#include <stdio.h>

int main() {
    char bee[4096] = "     %           %\n         %           %\n            %           %\n               %          %\n                 %          %\n                   %          %                   :::\n                    %          %                ::::::\n                 %%%%%%  %%%%%%%%%            ::::::::\n              %%%%%ZZZZ%%%%%%   %%%ZZZZ     ::::::::::         ::::::\n             %%%ZZZZZ%%%%%%%%%%%%%%ZZZZZZ  :::::::::::    :::::::::::::::::\n             ZZZ%ZZZ%%%%%%%%%%%%%%%ZZZZZZZ::::::::::***:::::::::::::::::::::\n          ZZZ%ZZZZZZ%%%%%%%%%%%%%%ZZZZZZZZZ::::::***:::::::::::::::::::::::\n        ZZZ%ZZZZZZZZZZ%%%%%%%%%%ZZZZZZ%ZZZZ:::***:::::::::::::::::::::::\n       ZZ%ZZZZZZZZZZZZZZZZZZZZZZZ%%%%% %ZZZ:**::::::::::::::::::::::\n      ZZ%ZZZZZZZZZZZZZZZZZZZ%%%%% | | %ZZZ *:::::::::::::::::::\n      Z%ZZZZZZZZZZZZZZZ%%%%%%%%%%%%%%%ZZZ::::::::::::::::::::::::::\n       ZZZZZZZZZZZ%%%%%ZZZZZZZZZZZZZZZZZ%%%%:::ZZZZ:::::::::::::::::\n         ZZZZ%%%%%ZZZZZZZZZZZZZZZZZZ%%%%%ZZZ%%ZZZ%ZZ%%*:::::::::::\n            ZZZZZZZZZZZZZZZZZZ%%%%%%%%%ZZZZZZZZZZ%ZZ%:::*:::::::\n            *:::%%%%%%%%%%%%%%%%%%%%%%%ZZZZZZZZZZ%%%*::::*::::\n          *:::::::%%%%%%%%%%%%%%%%%%%%%%%ZZZZZ%%      *:::Z\n         **:ZZZZ:::%%%%%%%%%%%%%%%%%%%%%%%%%%%ZZ      ZZZZZ\n        *:ZZZZZZZ       %%%%%%%%%%%%%%%%%%%%%ZZZZ    ZZZZZZZ\n       *::::ZZZZZZ         %%%%%%%%%%%%%%%ZZZZZZZ      ZZZ\n        *::ZZZZZZ           Z%%%%%%%%%%%ZZZZZZZ%%\n          ZZZZ              ZZZZZZZZZZZZZZZZ%%%%%\n                           %%%ZZZZZZZZZZZ%%%%%%%%\n                          Z%%%%%%%%%%%%%%%%%%%%%\n                          ZZ%%%%%%%%%%%%%%%%%%%\n                          %ZZZZZZZZZZZZZZZZZZZ\n                          %%ZZZZZZZZZZZZZZZZZ\n                           %%%%%%%%%%%%%%%%\n                            %%%%%%%%%%%%%\n                             %%%%%%%%%\n                              ZZZZ\n                              ZZZ\n                             ZZ\n                            Z\n";
    char inp[256];
    char password[256] = "jdug|tus2oht`5s4ou`i2ee4o`28c32b7:~";
    puts(bee);
    puts("Welcome to the beehive.");
    puts("Enter the password, or you'll get stung!");
    scanf("%50s", inp);
    for (int i; i<35; i++) {
        if (!(inp[i] == password[i]-1)) {
            puts("I'm disappointed. *stings you*");
            return -1;
        }
    }
    puts("Congrats! The password is the flag.");
}
