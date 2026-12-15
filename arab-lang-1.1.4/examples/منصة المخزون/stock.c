#include <stdio.h>
#include <stdlib.h>
int main(int argc,char **argv){char *end; if(argc!=2)return 2; long n=strtol(argv[1],&end,10); if(!argv[1][0]||*end||n<0||n>100000)return 2; printf("%ld\n",n<5?5-n:0);return 0;}
