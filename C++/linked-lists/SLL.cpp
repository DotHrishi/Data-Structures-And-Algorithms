#include <bits/stdc++.h>

using namespace std;

struct Node{
    int data;
    Node* next;

    Node(int data1, Node* next1){
        data = data1;
        next = next1;
    }

    Node(int data1){
        data=data1;
        next=nullptr;
    }
};

Node* convertArr2LL(vector<int> arr){
    Node* head=new Node(arr[0]);
    Node* movr=head;
    for(int i=1;i<arr.size();i++){
        Node* temp= new Node(arr[i]);
        movr->next=temp;
        movr=temp;
    }
    return head;
}

int lengthOfLL(Node* head){
    int cnt=0;
    Node* temp=head;
    while(temp){
        // cout<<temp->data<<" ";
        temp=temp->next;
        cnt++;
    }
    return cnt;
}

Node* removeHead(Node* head){
    if(head==NULL) return head;
    Node* temp=head;
    head=head->next;
    delete temp;
    return head;
}

Node* removeEL(Node* head, int el){
    if(head==NULL) return head;
    if(head->data==el){
        Node* temp=head;
        head=head->next;
        free(temp);
        return head;
    }

    Node* temp=head;
    Node* prev=NULL;
    while(temp!=NULL){
        if(temp->data==el){
            prev->next=prev->next->next;
            free(temp);
            break;
        }
        prev=temp;
        temp=temp->next;
    }
    return head;
}

int search(Node* head, int val){
    Node* temp=head;
    while(temp){
        if(temp->data==val){
            return 1;
        }
        temp=temp->next;
    }
    return 0;
}

Node* insertHead(Node* head, int val){
    return new Node(val, head);
}

Node* removeTail(Node* head){
    if(head==NULL || head->next==NULL) return NULL;

    Node* temp=head;
    while(temp->next->next != NULL){
        temp=temp->next;
    }
    delete temp->next;
    temp->next=nullptr;
    return head;
}

void print(Node* head){
    Node* temp=head;
    while(temp!=NULL){
        cout<<temp->data<<" ";
        temp=temp->next;
    }
}

Node* insertTail(Node* head, int val){
    if(head==NULL){
        return new Node(val);
    }

    Node* temp=head;
    while(temp->next!=NULL){
        temp=temp->next;
    }
    Node* newNode=new Node(val);
    temp->next=newNode;
    return head;
}

Node* insertPosition(Node* head, int el, int k){
    if(head==NULL){
        if(k==1){
            return new Node(el);
        } else {
            return head;
        }
    }

    if(k==1){
        return new Node(el, head);
    }

    int cnt=0;
    Node* temp=head;
    while(temp!=NULL){
        cnt++;
        if(cnt==k-1){
            Node* x=new Node(el,temp->next);
            temp->next=x;
            break;
        }
        temp=temp->next;
    }
    return head;
}

Node* insertBeforeVal(Node* head, int el, int val){
    if(head==NULL){
        return NULL;
    }

    if(head->data==val){
        return new Node(el,head);
    }

    Node* temp=head;
    while(temp->next!=NULL){
        if(temp->next->data==val){
            Node* x=new Node(el,temp->next);
            temp->next=x;
            break;
        }
        temp=temp->next;
    }
    return head;
}

int main() {
    vector<int> arr={2,5,8,7};

    Node* head=convertArr2LL(arr);
    head=insertHead(head,1);
    head=insertTail(head,9);
    head=insertPosition(head, 100, 40);
    head=insertBeforeVal(head, 20, 2);
    cout<<search(head,2)<<endl;
    print(head);

    return 0;
}