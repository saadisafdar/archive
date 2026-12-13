#include <iostream>
#include <pthread.h>
using namespace std;

int marks[12] = {45, 78, 92, 36, 67, 81, 54, 99, 23, 70, 88, 61};

int sum1 = 0, sum2 = 0, sum3 = 0;
int high1 = 0, high2 = 0, high3 = 0;
int pass1 = 0, pass2 = 0, pass3 = 0;

void* part1(void* arg) {
    high1 = marks[0];
    for (int i = 0; i < 4; i++) {
        sum1 += marks[i];
        if (marks[i] > high1) {
            high1 = marks[i];
        }
        if (marks[i] >= 50) {
            pass1++;
        }
    }
    return nullptr;
}

void* part2(void* arg) {
    high2 = marks[4];
    for (int i = 4; i < 8; i++) {
        sum2 += marks[i];
        if (marks[i] > high2) {
            high2 = marks[i];
        }
        if (marks[i] >= 50) {
            pass2++;
        }
    }
    return nullptr;
}

void* part3(void* arg) {
    high3 = marks[8];
    for (int i = 8; i < 12; i++) {
        sum3 += marks[i];
        if (marks[i] > high3) {
            high3 = marks[i];
        }
        if (marks[i] >= 50) {
            pass3++;
        }
    }
    return nullptr;
}

int main() {
    pthread_t t1, t2, t3;

    pthread_create(&t1, nullptr, part1, nullptr);
    pthread_create(&t2, nullptr, part2, nullptr);
    pthread_create(&t3, nullptr, part3, nullptr);

    pthread_join(t1, nullptr);
    pthread_join(t2, nullptr);
    pthread_join(t3, nullptr);

    int total_sum = sum1 + sum2 + sum3;
    double avg = (double)total_sum / 12;

    int highest = high1;
    if (high2 > highest) highest = high2;
    if (high3 > highest) highest = high3;

    int total_pass = pass1 + pass2 + pass3;

    cout << "Thread 1 -> Sum: " << sum1 << ", Highest: " << high1 << ", Passed: " << pass1 << endl;
    cout << "Thread 2 -> Sum: " << sum2 << ", Highest: " << high2 << ", Passed: " << pass2 << endl;
    cout << "Thread 3 -> Sum: " << sum3 << ", Highest: " << high3 << ", Passed: " << pass3 << endl;

    cout << "Total Marks = " << total_sum << endl;
    cout << "Average Marks = " << avg << endl;
    cout << "Overall Highest = " << highest << endl;
    cout << "Total Passed = " << total_pass << endl;

    return 0;
}
