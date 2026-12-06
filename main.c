
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_TASKS 100

typedef struct {
    int id;
    char title[100];
    char topic[50];
    char difficulty[30];
    char description[500];
    char input[200];
    char output[200];
} Task;

Task tasks[MAX_TASKS];
int taskCount = 0;

void addTask(int id, char title[], char topic[],
             char difficulty[], char description[],
             char input[], char output[]) {

    if (taskCount >= MAX_TASKS)
        return;

    tasks[taskCount].id = id;

    strcpy(tasks[taskCount].title, title);
    strcpy(tasks[taskCount].topic, topic);
    strcpy(tasks[taskCount].difficulty, difficulty);
    strcpy(tasks[taskCount].description, description);
    strcpy(tasks[taskCount].input, input);
    strcpy(tasks[taskCount].output, output);

    taskCount++;
}

void loadTasks() {

    addTask(1, "Find Largest Element",
            "Arrays", "Beginner",
            "Find the largest number in an array.",
            "5 10 20 5 40 30", "40");

    addTask(2, "Reverse an Array",
            "Arrays", "Beginner",
            "Reverse the given array.",
            "5 1 2 3 4 5", "5 4 3 2 1");

    addTask(3, "Find Second Largest",
            "Arrays", "Intermediate",
            "Find the second largest distinct element.",
            "5 10 20 30 40 50", "40");

    addTask(4, "Check Palindrome",
            "Strings", "Beginner",
            "Check whether a string is a palindrome.",
            "madam", "Palindrome");

    addTask(5, "Count Vowels",
            "Strings", "Beginner",
            "Count the vowels in a given string.",
            "education", "5");

    addTask(6, "Factorial",
            "Loops", "Beginner",
            "Calculate the factorial of a number.",
            "5", "120");

    addTask(7, "Prime Number",
            "Loops", "Intermediate",
            "Check whether a number is prime.",
            "17", "Prime");

    addTask(8, "Fibonacci Series",
            "Loops", "Intermediate",
            "Generate the Fibonacci series.",
            "7", "0 1 1 2 3 5 8");
}

void displayTasks() {

    printf("\n========== CODE TASK FACTORY ==========\n");

    for (int i = 0; i < taskCount; i++) {

        printf("\nID: %d", tasks[i].id);
        printf("\nTitle: %s", tasks[i].title);
        printf("\nTopic: %s", tasks[i].topic);
        printf("\nDifficulty: %s\n", tasks[i].difficulty);
    }
}

void searchTasks() {

    char topic[50];

    printf("\nEnter topic (Arrays, Strings, Loops): ");
    scanf("%49s", topic);

    int found = 0;

    for (int i = 0; i < taskCount; i++) {

        if (strcmp(tasks[i].topic, topic) == 0) {

            printf("\nID: %d", tasks[i].id);
            printf("\nTitle: %s", tasks[i].title);
            printf("\nDifficulty: %s", tasks[i].difficulty);
            printf("\nDescription: %s", tasks[i].description);
            printf("\nSample Input: %s", tasks[i].input);
            printf("\nExpected Output: %s\n", tasks[i].output);

            found = 1;
        }
    }

    if (!found)
        printf("\nNo tasks found for this topic.\n");
}

void selectTask() {

    int id;

    printf("\nEnter Task ID: ");
    scanf("%d", &id);

    for (int i = 0; i < taskCount; i++) {

        if (tasks[i].id == id) {

            printf("\n========== SELECTED TASK ==========\n");
            printf("Title: %s\n", tasks[i].title);
            printf("Topic: %s\n", tasks[i].topic);
            printf("Difficulty: %s\n", tasks[i].difficulty);
            printf("Description: %s\n", tasks[i].description);
            printf("Sample Input: %s\n", tasks[i].input);
            printf("Expected Output: %s\n", tasks[i].output);

            return;
        }
    }

    printf("\nInvalid Task ID.\n");
}

int main() {

    loadTasks();

    int choice;

    do {

        printf("\n\n========== CODE TASK FACTORY ==========\n");
        printf("1. Display All Tasks\n");
        printf("2. Search Tasks by Topic\n");
        printf("3. Select a Task\n");
        printf("4. Exit\n");

        printf("\nEnter your choice: ");
        scanf("%d", &choice);

        switch (choice) {

            case 1:
                displayTasks();
                break;

            case 2:
                searchTasks();
                break;

            case 3:
                selectTask();
                break;

            case 4:
                printf("\nThank you for using Code Task Factory!\n");
                break;

            default:
                printf("\nInvalid choice!\n");
        }

    } while (choice != 4);

    return 0;
}
