#include <iostream>
#include <thread>
#include <mutex>
using namespace std;
mutex lockA, lockB;
void threadOne() {
    lockA.lock();
    cout << "Thread 1 acquired Lock A" << endl;
    if (lockB.try_lock()) {
        cout << "Thread 1 acquired Lock B" << endl;
        lockB.unlock();
    }
    else {
        cout << "Thread 1 is waiting for Lock B" << endl;
    }
    lockA.unlock();
}
void threadTwo() {
    lockB.lock();
    cout << "Thread 2 acquired Lock B" << endl;
    if (lockA.try_lock()) {
        cout << "Thread 2 acquired Lock A" << endl;
        lockA.unlock();
    }
    else {
        cout << "Thread 2 is waiting for Lock A" << endl;
    }
    lockB.unlock();
}
int main() {
    thread t1(threadOne);
    thread t2(threadTwo);
    t1.join();
    t2.join();
    cout << "Both threads have finished." << endl;
    return 0;
}
