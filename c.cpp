#include <bits/stdc++.h>
using namespace std;
int n, a[3030], s = 1, cnt;
int main(){
    cin >> n;
    for(int i = 1; i <= n; i++) cin >> a[i];
    for(int i = 1; i <= n; i++){
        int dem = 0, cntnum = 1;
        bool bo = 0;
        cnt += a[i];
        for(int j = i + 1; j <= n; j++){
            dem += a[j];
            if(dem == cnt){
                if(j == n) bo = 1;
                dem = 0;
                cntnum++;
            }
        }
        // cout << cntnum << ' ';
        if(bo) s = max(s, cntnum);
    }
    cout << s;
}   