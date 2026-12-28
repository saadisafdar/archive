#include <iostream>
#include <thread>
#include <mutex>
#include <chrono>
using namespace std;

mutex mutexA;
mutex mutexB;

void thread1() {
    lock_guard<mutex> lockA(mutexA);
    cout << "Thread 1 acquired Lock A" << endl;
    this_thread::sleep_for(chrono::milliseconds(100));

    lock_guard<mutex> lockB(mutexB);
    cout << "Thread 1 acquired Lock B" << endl;
}

void thread2() {
    lock_guard<mutex> lockA(mutexA);
    cout << "Thread 2 acquired Lock A" << endl;
    this_thread::sleep_for(chrono::milliseconds(100));

    lock_guard<mutex> lockB(mutexB);
    cout << "Thread 2 acquired Lock B" << endl;
}

int main() {
    thread t1(thread1);
    thread t2(thread2);

    t1.join();
    t2.join();

    cout << "Program finished without deadlock" << endl;
    return 0;
}
