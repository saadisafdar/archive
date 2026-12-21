#include <stdio.h>
#include <pthread.h>

int shared_value = 0;
int read_count = 0;

pthread_mutex_t mutex = PTHREAD_MUTEX_INITIALIZER;
pthread_mutex_t rw_mutex = PTHREAD_MUTEX_INITIALIZER;

void* reader(void* arg) {
    long id = (long)arg;
    for (int i = 0; i < 5; i++) {
        pthread_mutex_lock(&mutex);
        read_count++;
        if (read_count == 1) {
            pthread_mutex_lock(&rw_mutex);
        }
        pthread_mutex_unlock(&mutex);

        printf("Reader %ld read: %d\n", id, shared_value);

        pthread_mutex_lock(&mutex);
        read_count--;
        if (read_count == 0) {
            pthread_mutex_unlock(&rw_mutex);
        }
        pthread_mutex_unlock(&mutex);
    }
    return NULL;
}

void* writer(void* arg) {
    for (int i = 0; i < 5; i++) {
        pthread_mutex_lock(&rw_mutex);
        shared_value++;
        printf("Writer updated: %d\n", shared_value);
        pthread_mutex_unlock(&rw_mutex);
    }
    return NULL;
}

int main() {
    pthread_t r1, r2, w;

    pthread_create(&r1, NULL, reader, (void*)1);
    pthread_create(&r2, NULL, reader, (void*)2);
    pthread_create(&w, NULL, writer, NULL);

    pthread_join(r1, NULL);
    pthread_join(r2, NULL);
    pthread_join(w, NULL);

    printf("Final Value: %d\n", shared_value);
    return 0;
}
