#include <iostream>
#include <pthread.h>
using namespace std;
volatile int flag[2] = {0, 0};
volatile int turn;

void* process(void* arg)
{
	int id = *(int*)arg;
	int other = 1 - id;

	for(int i=0; i<3; i++)
	{
	flag[id] = 1;
	turn = other;

	while(flag[other] && turn == other)
	{
	}

	cout<<"Process "<<id<<" is in critical section"<<endl;
	flag[id]=0;
	cout<<"Process "<<id<<" is in remainder section"<<endl;
	}
	return NULL;
}

int main()
{
	pthread_t t1, t2;
	int id1=0, id2=1;
	pthread_create(&t1, NULL, process, &id1);
	pthread_create(&t2, NULL, process, &id2);

	pthread_join(t1, NULL);
	pthread_join(t2, NULL);
	return 0;
}
