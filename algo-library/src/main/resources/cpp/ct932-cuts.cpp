class Solution {
public:
    int minHeightShelves(const vector<vector<int>>& books, int shelfWidth) { // @5
        int n = int(books.size()); // @6
        int inf = 1000000000; // @7
        int best = inf; // @8
        int limit = 1 << (n - 1); // @9
        for (int cuts = 0; cuts < limit; ++cuts) { // @10
            int width = 0; // @11
            int height = 0; // @12
            int sum = 0; // @13
            bool ok = true; // @14
            for (int i = 0; i < n; ++i) { // @15
                width += books[i][0]; // @16
                if (width > shelfWidth) { // @17
                    ok = false; // @18
                    break; // @19
                }
                height = max(height, books[i][1]); // @21
                if (i == n - 1 || (cuts & (1 << i)) != 0) { // @22
                    sum += height; // @23
                    width = 0; // @24
                    height = 0; // @25
                }
            }
            if (ok) { // @28
                best = min(best, sum); // @29
            }
        }
        return best; // @32
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,12);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,1,1000);
int k=in.range(in.num(),1,1000);
for(const auto& row:a) in.check(row[0]<=k,"单本书过厚。");
return s.minHeightShelves(a, k);
