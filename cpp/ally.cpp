#include <bits/stdc++.h>
#define umap unordered_map
#define uset unordered_set

using namespace std;

using ll = long long;
using vll = vector<ll>;
using pll = pair<ll, ll>;

ll INF = 1e18;
ll MOD = 1e9 + 7; // 998244353

void solve() { // sol rawr
    
}

int main() {
    bool local = false;
    if (ifstream("hatdog.txt")) {
        local = (freopen("hatdog.txt", "r", stdin) != nullptr);
    }

    cin.tie(nullptr)->sync_with_stdio(false);
    auto start = chrono::steady_clock::now();

    int t = 1;
    cin >> t; // comment out if necessary
    while (t--) {
        solve();
    }

    if (local) {
        auto end = chrono::steady_clock::now();
        cout << fixed << setprecision(6)
             << chrono::duration<double>(end - start).count() << "s\n";
    }

    return 0;
}

// Give up on your dreams and die. 
//                - Levi Ackerman