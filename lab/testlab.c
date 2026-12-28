#include <assert.h>
#include <stdio.h>
unsigned target,current,result,calls;
unsigned long long clocktest,deadline,rendered;
double init(double);
unsigned long long loglevel=1234; unsigned long long startaudio(void); void runframe(void);
unsigned long long until; unsigned saved,maplabel,pauselabel,menulabel,photo; void report(void*); int main(){
 int fps[]={10,12,15,20,30,40,60,120};
 for(int i=0;i<8;i++){
  int f=fps[i]; rendered=calls=deadline=result=target=0;
  init(f);runframe();assert(target==0&&deadline==0);
  assert(init(30+f/1024.0)==f);assert(target==f); for(int j=0;j<2000;j++){clocktest=j*1000000LL;runframe();} assert(!calls&&!deadline);assert(startaudio()==1234);
  clocktest=2000000000;runframe();assert(deadline==2150000000&&result==30&&calls==1);
  startaudio();clocktest=deadline-1;runframe();assert(calls==1);
  clocktest++;runframe();runframe();assert(calls==2&&current==f&&result==f);

  unsigned *states[]={&maplabel,&menulabel,&pauselabel};
  for(int j=0;j<3;j++){
   report(states[j]);runframe();assert(current==((!j&&f<30)?30:f));
   report(&photo);runframe();assert(current==f);
   report(states[j]);runframe();clocktest+=5000001;runframe();assert(current==f);
   report(NULL);runframe();assert(current==f);
  }
  printf("OK 30 -> %d\n",f);
 }
}
