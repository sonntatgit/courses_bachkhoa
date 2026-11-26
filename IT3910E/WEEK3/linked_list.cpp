#include <iostream>
using namespace std;

struct node {
    int data;
    node* next;

    node(int value){
        data = value;
        next = nullptr;
    }
};

bool exist(node* head, int v) {
    node* tmp = head;
    while (tmp != nullptr) {
        if (tmp->data == v) return true;
        tmp = tmp->next;
    }
    return false;
}

node* addfirst(node* head, int k) {
    if (exist(head, k)) return head;
    node* newnode = new node(k);
    newnode->next = head;
    head = newnode;
    return head;
}

node* addlast(node* head, int k) {
    if (exist(head, k)) return head;
    node* newnode = new node(k);
    if (head == nullptr) {
        head = newnode;
        return head;
    }
    node* curr = head;
    while (curr->next != nullptr) {
        curr = curr->next;
    }
    curr->next = newnode;
    return head;
}

node* addafter(node* head, int u, int v) {
    if (exist(head, u) || !exist(head, v)) return head;
    node* newnode = new node(u);
    node* curr = head;
    if (head == nullptr) return nullptr;
    while ((curr != nullptr) && (curr->data != v)) {
        curr = curr->next;
    }
    if (curr != nullptr) {
    newnode->next = curr->next;
    curr->next = newnode;
    }
    return head;
}

node* addbefore(node* head, int u, int v) {
    if (exist(head, u) || !exist(head, v)) return head;
    node* newnode = new node(u);
    node* curr = head;
    if (head == nullptr) return nullptr;
    if (head -> data == v) {
        newnode -> next = head;
        head = newnode;
        return head;
    }
    while ((curr != nullptr) && (curr->next->data != v)) {
        curr = curr->next;
    }
    if (curr != nullptr) {
    newnode->next = curr->next;
    curr->next = newnode;
    }
    return head;
}

node* remove(node* head, int k) {
    if (!exist(head, k)) return head;
    if (head == nullptr) return nullptr;
    if (head -> data == k) {
        node* tmp = head;
        head = head -> next;
        delete tmp;
        return head;
    }

    node* curr = head;
    while ((curr->next != nullptr) && (curr->next->data != k)){
        curr = curr->next;
    }

    if (curr->next != nullptr) {
        node* tmp = curr->next;
        curr->next = tmp ->next;
        delete tmp;
    }
    return head;
}

node* reverse(node* head) {
    node* prev = nullptr;
    node* curr = head;
    node* next = nullptr;

    while (curr != nullptr) {
        next = curr->next;   
        curr->next = prev;   
        prev = curr;         
        curr = next;         
    }

    head = prev; 
    return head;
}

void printout(node* head) {
    node* curr = head;
    while (curr != nullptr) {
        cout<<curr->data<<" ";
        curr = curr->next;
    }
}

int main() {
    int n, a[1000], k, u, v;
    cin >> n;
    node* head = nullptr;
    for (int i = 1; i <= n; i++) {
        cin>>a[i];
        head = addlast(head, a[i]);
    }
    
    string cmd;
    while ((cin >> cmd) && (cmd != "#")) {
        if (cmd == "addfirst") {
            cin >> k;
            head = addfirst(head, k);
        } else if (cmd == "addlast") {
            cin >> k;
            head = addlast(head, k);
        } else if (cmd == "addafter") {
            cin >> u >> v;
            head = addafter(head, u, v);
        } else if (cmd == "addbefore") {
            cin >> u >> v;
            head = addbefore(head, u, v);
        } else if (cmd == "remove") {
            cin >> k;
            head =remove(head, k);
        } else if (cmd == "reverse") {
            head = reverse(head);
        }
    }
    printout(head);
}
