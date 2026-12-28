#include<iostream>
#include<thread>
#include<mutex>
using namespace std;

mutex lockA, lockB;

void accessResources(int id)  {
	 lock_guard<mutex> first(lockA);
	 cout<<"Thread "<<id<<" acquired Lock A"<<endl;

	 lock_guard<mutex> second(lockB);
	 cout<<"Thread "<<id<<" acquired Lock B"<<endl;

	cout<<"Thread "<<id<<" is using both resources"<<endl;
}

int main() {
	thread t1(accessResources, 1);
	thread t2(accessResources, 2);

	t1.join();
	t2.join();

	cout<<"Program completed without deadlock."<<endl;

	return 0;
}
