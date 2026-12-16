#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

vector<int> a, dp, jalur;
vector<vector<int>> prv;  // semua pendahulu yang sah untuk tiap indeks
int nomor = 0;

void telusuri(int i) {
    jalur.push_back(a[i]);
    if (dp[i] == 1) {
        cout << ++nomor << ":";
        for (auto it = jalur.rbegin(); it != jalur.rend(); ++it) cout << " " << *it;
        cout << "\n";
    } else {
        for (int j : prv[i]) telusuri(j);
    }
    jalur.pop_back();
}

int main() {
    int n;
    if (!(cin >> n) || n <= 0) {
        cout << 0 << endl;
        return 0;
    }
    a.resize(n);
    for (int &x : a) cin >> x;
    dp.assign(n, 1);
    prv.assign(n, {});

    for (int i = 1; i < n; i++) {
        for (int j = 0; j < i; j++) {
            if (a[j] >= a[i]) continue;
            if (dp[j] + 1 > dp[i]) {
                dp[i] = dp[j] + 1;
                prv[i] = {j};          // lebih panjang: ganti daftar
            } else if (dp[j] + 1 == dp[i]) {
                prv[i].push_back(j);   // sama panjang: tambahkan
            }
        }
    }

    int maks = *max_element(dp.begin(), dp.end());
    cout << "Panjang: " << maks << "\n";
    for (int i = 0; i < n; i++)
        if (dp[i] == maks) telusuri(i);
    return 0;
}