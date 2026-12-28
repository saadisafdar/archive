#include <iostream>
#include <thread>
#include <mutex>
#include <chrono>
using namespace std;

mutex mutexA;
mutex mutexB;

void thread1() {
    mutexA.lock();
    cout << "Thread 1 acquired Lock A" << endl;
    this_thread::sleep_for(chrono::milliseconds(100));

    mutexB.lock();
    cout << "Thread 1 acquired Lock B" << endl;

    mutexB.unlock();
    mutexA.unlock();
}

void thread2() {
    mutexB.lock();
    cout << "Thread 2 acquired Lock B" << endl;
    this_thread::sleep_for(chrono::milliseconds(100));

    mutexA.lock();
    cout << "Thread 2 acquired Lock A" << endl;

    mutexA.unlock();
    mutexB.unlock();
}

int main() {
    thread t1(thread1);
    thread t2(thread2);

    t1.join();
    t2.join();

    cout << "Program finished" << endl;
    return 0;
}
