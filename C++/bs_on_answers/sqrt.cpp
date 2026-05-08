#include <bits/stdc++.h>

using namespace std;

int main() {
    int n=81;
    int l=1, h=n;

    while(l<=h){
        int mid=(l+h)/2;
        int val=mid*mid;

        if(val<=n){
            l=mid+1;
        } else {
            h=mid-1;
        }
    }
    cout<<h;

    return 0;
}