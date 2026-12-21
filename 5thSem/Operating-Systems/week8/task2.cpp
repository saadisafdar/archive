#include <stdio.h>
#include <pthread.h>

int flag[2] = {0, 0};
int turn;
int counter = 0;

void* process(void* arg) {
    int id = *(int*)arg;
    int other = 1 - id;

    for (int i = 0; i < 5; i++) {

        flag[id] = 1;
        turn = other;
        while (flag[other] && turn == other); 

        pthread_mutex_t print_lock; pthread_mutex_init(&print_lock, NULL);
        pthread_mutex_lock(&print_lock);
        printf("Process %d is in Critical Section\n", id);
        counter++;
        pthread_mutex_unlock(&print_lock);

        pthread_mutex_destroy(&print_lock);

        flag[id] = 0;

        printf("Process %d is in Remainder Section\n", id);
    }
    return NULL;
}

int main() {
    pthread_t t1, t2;
    int id1 = 0, id2 = 1;

    pthread_create(&t1, NULL, process, &id1);
    pthread_create(&t2, NULL, process, &id2);

    pthread_join(t1, NULL);
    pthread_join(t2, NULL);

    printf("Final Counter: %d\n", counter);
    return 0;
}
