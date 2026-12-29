class Solution {
public:
    int nthSuperUglyNumber(int n, const vector<int>& primes) { // @5
        int m = int(primes.size()); // @6
        vector<int> seq(n); // @7
        seq[0] = 1; // @8
        vector<int> idx(m); // @9
        vector<long long> values(m); // @10
        for (int i = 1; i < n; ++i) { // @11
            long long next = 2147483648LL; // @12
            for (int j = 0; j < m; ++j) { // @13
                values[j] = static_cast<long long>(primes[j]) * seq[idx[j]]; // @14
                next = min(next, values[j]); // @15
            }
            if (next > 2147483647) { // @17
                return -1; // @18
            }
            seq[i] = int(next); // @20
            for (int j = 0; j < m; ++j) { // @21
                if (values[j] == next) { // @22
                    ++idx[j]; // @23
                }
            }
        }
        return seq[n - 1]; // @27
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
