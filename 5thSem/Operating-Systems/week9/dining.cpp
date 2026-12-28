#include <iostream>
#include <thread>
#include <mutex>
#include <array>
#include <algorithm>
#include <chrono>
using namespace std;
const int N = 5;
array<mutex, N> forks;
mutex ioMutex;
void philosopher(int id) {
    int left = id;
    int right = (id + 1) % N;
    int first = min(left, right);
    int second = max(left, right);
    for (int i = 0; i < 2; i++) {
        {
            lock_guard<mutex> out(ioMutex);
            cout << "Philosopher " << id << " is thinking" << endl;
        }
        this_thread::sleep_for(chrono::milliseconds(50));
        lock_guard<mutex> lock1(forks[first]);
        lock_guard<mutex> lock2(forks[second]);
        {
            lock_guard<mutex> out(ioMutex);
            cout << "Philosopher " << id << " is eating" << endl;
        }
        this_thread::sleep_for(chrono::milliseconds(50));
    }
    lock_guard<mutex> out(ioMutex);
    cout << "Philosopher " << id << " finished" << endl;
}
int main() {
    array<thread, N> philosophers;
    for (int i = 0; i < N; i++) {
        philosophers[i] = thread(philosopher, i);
    }
    for (int i = 0; i < N; i++) {
        philosophers[i].join();
    }
    cout << "All philosophers finished" << endl;
    return 0;
}
