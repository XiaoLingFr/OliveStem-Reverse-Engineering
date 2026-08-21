#include <strings.h>
#include <stdio.h>
#include <stdlib.h>

int main(void){
    char *a;
    a = malloc(256);

    scanf("%s",a);

    if(strcmp("Secret Password", a) == 0){
        puts("Valid Password");
    }
    else{
        puts("Invalid Password");
    }

    return 0;
}