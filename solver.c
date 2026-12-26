
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){int X=argc>1?atoi(argv[1]):100000000;
unsigned char*cnt=malloc(X+1);
int ns[]={10,100,1000,10000,100000};
printf("n,X,count_ge1,ratio_ge1,count_exactly1,ratio_exactly1\n");
for(int t=0;t<5;t++){int n=ns[t];memset(cnt,0,X+1);
for(int d=n+1;d<2*n;d++)for(int m=d;m<=X;m+=d)if(cnt[m]<2)cnt[m]++;
long long c1=0,cge=0;for(int m=1;m<=X;m++){if(cnt[m]==1)c1++;if(cnt[m]>=1)cge++;}
printf("%d,%d,%lld,%.8f,%lld,%.8f\n",n,X,cge,(double)cge/X,c1,(double)c1/X);}
return 0;}
