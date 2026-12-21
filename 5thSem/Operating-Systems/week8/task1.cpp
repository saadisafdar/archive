#include <stdio.h>
#include <pthread.h>
int counter = 0;
pthread_mutex_t lock;

void* increment(void* arg) {
    for (int i = 0; i < 50000; i++) {
        // Task 1.3: Run without mutex by commenting these two lines
        pthread_mutex_lock(&lock); 
        counter++;
        pthread_mutex_unlock(&lock);
    }
    return NULL;
}

int main() {
    pthread_t t1, t2;
    
    // Task 1.4: Initialize mutex
    pthread_mutex_init(&lock, NULL);

    pthread_create(&t1, NULL, increment, NULL);
    pthread_create(&t2, NULL, increment, NULL);

    pthread_join(t1, NULL);
    pthread_join(t2, NULL);

    printf("Final Counter: %d\n", counter);

    pthread_mutex_destroy(&lock);
    return 0;
}
