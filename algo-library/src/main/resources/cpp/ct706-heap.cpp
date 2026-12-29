class Solution {
public:
    int nthSuperUglyNumber(int n, const vector<int>& primes) { // @5
        int m = int(primes.size()); // @6
        priority_queue<int, vector<int>, greater<int>> heap; // @7
        unordered_set<int> seen; // @8
        heap.push(1); // @9
        seen.insert(1); // @10
        for (int rank = 1; rank <= n; ++rank) { // @11
            if (heap.empty()) { // @12
                return -1; // @13
            }
            int x = heap.top(); heap.pop(); // @15
            if (rank == n) { // @16
                return x; // @17
            }
            for (int i = 0; i < m; ++i) { // @19
                long long product = static_cast<long long>(x) * primes[i]; // @20
                if (product <= 2147483647) { // @21
                    int v = int(product); // @22
                    if (!seen.count(v)) { // @23
                        seen.insert(v); // @24
                        heap.push(v); // @25
                    }
                }
            }
        }
        return -1; // @30
    }
};
%%
int n=in.range(in.num(),1,40);
auto a=in.ints();
in.range(int(a.size()),1,10);
int last=1;
for(int x:a){
    in.range(x,last+1,97);
    for(int p=2;p*p<=x;++p) in.check(x%p!=0,"需要质数。");
    last=x;
}
int v=s.nthSuperUglyNumber(n,a);
in.check(v>0,"答案超出 32 位整数范围。");
return v;
