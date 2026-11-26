#include <iostream>
using namespace std;

struct stack {
    int data;
    stack *next;
    
    stack(int new_data) {
        data = new_data;
        next = nullptr;
    }
};


stack* push (stack* head, int k) {
    if (!head) return new stack(k);
    else {
        stack* curr = new stack(k);
        curr->next = head;
        head = curr;
    }
    return head;
}

stack* pop(stack* head, int a[], int n) {
    if (!head) return nullptr;
    a[n] = head->data;
    return head->next;
}

void printPop(int a[], int n) {
    for (int i = 0; i < n; i++) {
        if (a[i] == 0) cout << "NULL" << endl;
        else cout << a[i] << endl;
    }
}

int main() {
    stack* head = nullptr;
    int k, n = 0, a[10000];
    string cmd;
    while ((cin >> cmd) && (cmd != "#")) {
        if (cmd == "PUSH") {
            cin >> k;
            head = push(head, k);
        } else if (cmd == "POP") {
            head = pop(head, a, n);
            n++;
        }
    }
    printPop(a, n);
}
