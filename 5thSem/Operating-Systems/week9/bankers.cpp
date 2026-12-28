#include <iostream>
#include <vector>
using namespace std;
int main() {
    const int n = 5;
    const int m = 3;

    int available[m] = {3, 3, 2};
    int allocation[n][m] = {
        {0, 1, 0},
        {2, 0, 0},
        {3, 0, 2},
        {2, 1, 1},
        {0, 0, 2}
    };
    int maximum[n][m] = {
        {7, 5, 3},
        {3, 2, 2},
        {9, 0, 2},
        {2, 2, 2},
        {4, 3, 3}
    };

    int need[n][m];
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            need[i][j] = maximum[i][j] - allocation[i][j];

    int work[m];
    for (int j = 0; j < m; j++)
        work[j] = available[j];
    bool finish[n] = {false};
    vector<int> safeSequence;
    int completed = 0;
    while (completed < n) {
        bool found = false;
        for (int i = 0; i < n; i++) {
            if (finish[i]) continue;
            bool canFinish = true;
            for (int j = 0; j < m; j++) {
                if (need[i][j] > work[j]) {
                    canFinish = false;
                    break;
                }
            }
            if (canFinish) {
                for (int j = 0; j < m; j++)
                    work[j] += allocation[i][j];
                finish[i] = true;
                safeSequence.push_back(i);
                completed++;
                found = true;
            }
        }
        if (!found) break;
    }
    if (completed == n) {
        cout << "System is in a SAFE state.\nSafe sequence: ";
        for (int i = 0; i < n; i++) {
            cout << "P" << safeSequence[i];
            if (i != n - 1) cout << " -> ";
        }
        cout << endl;
    } else {
        cout << "System is in an UNSAFE state.\n";
    }
    return 0;
}
