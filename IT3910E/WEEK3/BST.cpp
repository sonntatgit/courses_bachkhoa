#include <iostream>
using namespace std;

struct node {
    int data;
    node* parent;
    node* left;
    node* right;
    node(int new_data) {
        data = new_data;
        parent = nullptr;
        left = nullptr;
        right = nullptr;
    }
};

node* insert(node* head, int k) {
    node* newNode = new node(k);
    if (!head) return newNode;
    else {
        node* curr1 = head;
        node* curr2 = head;
        while (curr2 != nullptr) {
            curr1 = curr2;
            if (curr2->data > k) {
                curr2 = curr2->left;
            } else if (curr2->data == k) return head;
            else {
                curr2 = curr2->right;
            }
        }
        if (curr1->data > k) curr1->left = newNode;
        else curr1->right = newNode;
        return head;
    }
}

void printPreorder(node* head) {
    if (head == nullptr) return;
    cout << head->data << " ";
    printPreorder(head->left);
    printPreorder(head->right);
}

int main() {
    node* head = nullptr;
    int k;
    string cmd;
    while ((cin >> cmd) && (cmd != "#")) {
        if (cmd == "insert") {
            cin >> k;
            head = insert(head, k);
        }
    }
    printPreorder(head);
}
